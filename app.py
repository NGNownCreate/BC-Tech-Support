# -*- coding: utf-8 -*-
"""
BC Tech Support — Flask Backend
Supports Text, Screenshot (Windows OCR), and Voice Note (Whisper STT) input
against all 38 built-in Canara Bank Fixed Point BC error codes,
returning multilingual solutions + real MP3 voice notes (English, Tamil, Telugu, Hindi).
"""

from __future__ import annotations

import json
import socket
import threading
import uuid
from datetime import datetime, timedelta
from functools import wraps
from pathlib import Path
from urllib.parse import quote

from flask import Flask, jsonify, redirect, render_template, request, send_from_directory, session, url_for
from werkzeug.utils import secure_filename

from auth import (
    authenticate_user,
    ensure_users_seeded,
    get_assigned_employee,
    get_or_create_secret_key,
    register_user,
    reset_user_password,
    user_exists,
    verify_forgot_identity,
)
from knowledge_base import CATEGORIES, ERRORS, ESCALATION_MESSAGES, VERIFY_MESSAGES
from matcher import match_error, serialize_error
from ocr_helper import extract_text_from_image
from voice_helper import (
    AUDIO_CACHE_DIR,
    VOICE_MAP,
    clean_for_speech,
    synthesize_voice_note,
    transcribe_voice_input,
)
from whatsapp_bot import (
    build_reply_for_query,
    get_safe_status as get_whatsapp_status,
    get_whatsapp_config,
    handle_webhook_payload,
)

BASE_DIR = Path(__file__).parent
UPLOAD_DIR = BASE_DIR / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)
ESCALATION_LOG_PATH = BASE_DIR / "escalations.json"
_esc_lock = threading.Lock()

ALLOWED_IMAGE_EXT = {".png", ".jpg", ".jpeg", ".webp", ".bmp", ".gif"}
ALLOWED_AUDIO_EXT = {".mp3", ".wav", ".m4a", ".ogg", ".webm", ".opus", ".aac"}
VALID_LANGS = {"en", "ta", "te", "hi"}

app = Flask(__name__)
app.secret_key = get_or_create_secret_key()
app.permanent_session_lifetime = timedelta(days=7)
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
app.config["MAX_CONTENT_LENGTH"] = 25 * 1024 * 1024  # 25 MB max upload
ensure_users_seeded()


def login_required_api(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if not session.get("user"):
            return jsonify({"error": "Authentication required", "login_url": "/login"}), 401
        return fn(*args, **kwargs)
    return wrapper


def _safe_lang(val: str | None) -> str:
    v = (val or "en").strip().lower()
    return v if v in VALID_LANGS else "en"


def _safe_gender(val: str | None) -> str:
    # Female voice tone only across the entire app
    return "female"


def _log_escalation(query: str, mode: str, lang: str, reported_by: dict | None = None) -> dict:
    """Persist unidentified errors locally and return an escalation ticket."""
    with _esc_lock:
        records = []
        if ESCALATION_LOG_PATH.exists():
            try:
                records = json.loads(ESCALATION_LOG_PATH.read_text(encoding="utf-8"))
            except Exception:
                records = []
        ticket_id = f"ESC-{len(records) + 1:04d}"
        record = {
            "ticket_id": ticket_id,
            "query": (query or "").strip(),
            "input_mode": mode,
            "language": lang,
            "status": "Escalated to Team",
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        }
        if reported_by:
            record["reported_by"] = {
                "user_id": reported_by.get("user_id"),
                "name": reported_by.get("name"),
            }
        records.append(record)
        ESCALATION_LOG_PATH.write_text(
            json.dumps(records, indent=2, ensure_ascii=False),
            encoding="utf-8",
        )
        return record


def _safe_attempt(val) -> int:
    try:
        n = int(val)
        return max(1, n)
    except Exception:
        return 1


def _attach_unidentified(
    result: dict,
    lang: str,
    gender: str,
    mode: str,
    query_text: str,
    attempt: int = 1,
) -> dict:
    """
    Two-step unidentified error flow:
      - Attempt 1: ask user to verify and try once again (no ticket yet) + voice note.
      - Attempt >= 2: escalate to support team, log ticket, + escalation voice note.
    """
    if attempt < 2:
        msg = VERIFY_MESSAGES[lang]
        result["escalated"] = False
        result["needs_retry"] = True
        result["attempt"] = attempt
        result["ticket_id"] = None
        result["escalation_message"] = msg
        result["message"] = msg
    else:
        msg = ESCALATION_MESSAGES[lang]
        current_user = session.get("user") if session else None
        employee = get_assigned_employee(current_user)
        result["escalated"] = True
        result["needs_retry"] = False
        result["attempt"] = attempt
        result["ticket_id"] = None
        result["token_raised"] = False
        result["assigned_employee"] = employee
        result["escalation_message"] = msg
        result["escalation_messages"] = ESCALATION_MESSAGES
        result["message"] = msg

    try:
        audio = synthesize_voice_note(msg, lang=lang, gender=gender)
        result["audio"] = audio
        result["speech_text"] = msg
    except Exception as exc:
        result["audio"] = None
        result["audio_error"] = str(exc)
    return result


def _attach_voice_note(match_data: dict, lang: str, gender: str) -> dict:
    """Attach generated MP3 voice note metadata to a match response."""
    if not match_data.get("found") or not match_data.get("match"):
        return match_data
    m = match_data["match"]
    speech_text = clean_for_speech(m["title"], m["display_code"], m["solution"], lang)
    try:
        audio = synthesize_voice_note(speech_text, lang=lang, gender=gender)
        match_data["audio"] = audio
        match_data["speech_text"] = speech_text
    except Exception as exc:
        match_data["audio"] = None
        match_data["audio_error"] = str(exc)
    return match_data


def _get_local_ip() -> str:
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("8.8.8.8", 80))
            return s.getsockname()[0]
    except Exception:
        return "127.0.0.1"


@app.route("/login")
def login_page():
    if session.get("user"):
        return redirect(url_for("profile_page"))
    return render_template("login.html", total_errors=len(ERRORS))


@app.route("/forgot-password")
def forgot_password_page():
    return render_template("forgot_password.html")


@app.route("/api/auth/forgot-check", methods=["POST"])
def api_forgot_check():
    data = request.get_json(silent=True) or {}
    user_id = (data.get("user_id") or "").strip()
    aadhaar = (data.get("aadhaar") or "").strip()

    ok, err = verify_forgot_identity(user_id, aadhaar)
    if not ok:
        return jsonify({"ok": False, "error": err or "Verification failed."}), 401
    return jsonify({"ok": True, "user_id": user_id})


@app.route("/api/auth/reset-password", methods=["POST"])
def api_reset_password():
    data = request.get_json(silent=True) or {}
    user_id = (data.get("user_id") or "").strip()
    aadhaar = (data.get("aadhaar") or "").strip()
    new_password = data.get("new_password") or ""
    confirm_password = data.get("confirm_password") or ""

    if new_password != confirm_password:
        return jsonify({"ok": False, "error": "Passwords do not match."}), 400

    ok, err = reset_user_password(user_id, new_password, aadhaar=aadhaar)
    if not ok:
        return jsonify({"ok": False, "error": err or "Could not reset password."}), 401
    return jsonify({"ok": True, "message": "Password reset successfully. You can now log in."})


@app.route("/profile")
def profile_page():
    user = session.get("user")
    if not user:
        return redirect(url_for("login_page"))
    return render_template("profile.html", user=user)


@app.route("/api/auth/login", methods=["POST"])
def api_login():
    data = request.get_json(silent=True) or {}
    user_id = (data.get("user_id") or "").strip()
    password = data.get("password") or ""
    remember = bool(data.get("remember", True))

    user = authenticate_user(user_id, password)
    if not user:
        return jsonify({"ok": False, "error": "Invalid BC TID or password."}), 401

    session.permanent = remember
    session["user"] = user
    return jsonify({"ok": True, "user": user, "redirect": "/profile"})


@app.route("/api/auth/register", methods=["POST"])
def api_register():
    data = request.get_json(silent=True) or {}
    user, err = register_user(
        name=data.get("name", ""),
        user_id=data.get("user_id", ""),
        password=data.get("password", ""),
        mobile=data.get("mobile", ""),
        lang=data.get("lang", "en"),
    )
    if err or not user:
        return jsonify({"ok": False, "error": err or "Registration failed."}), 400

    session.permanent = True
    session["user"] = user
    return jsonify({"ok": True, "user": user, "redirect": "/profile"}), 201


@app.route("/api/auth/logout", methods=["POST"])
def api_logout():
    session.pop("user", None)
    return jsonify({"ok": True, "redirect": "/login"})


@app.route("/api/auth/me")
def api_me():
    user = session.get("user")
    if not user:
        return jsonify({"authenticated": False, "user": None}), 401
    return jsonify({"authenticated": True, "user": user})


@app.route("/")
def index():
    user = session.get("user")
    if not user:
        return redirect(url_for("login_page"))
    return render_template(
        "index.html",
        total_errors=len(ERRORS),
        local_ip=_get_local_ip(),
        voices=VOICE_MAP,
        user=user,
    )


@app.route("/api/health")
def health():
    return jsonify({
        "app": "BC Tech Support",
        "status": "ok",
        "total_errors": len(ERRORS),
        "languages": ["en", "ta", "te", "hi"],
    })


@app.route("/api/errors")
@login_required_api
def list_errors():
    lang = _safe_lang(request.args.get("lang"))
    category = (request.args.get("category") or "all").strip().lower()
    q = (request.args.get("q") or "").strip().lower()

    items = []
    for entry in ERRORS:
        if category != "all" and entry["category"] != category:
            continue
        if q:
            hay = f"{entry['id']} {entry['display_code']} {entry['title']} {entry['error_en']} {entry['solution']['en']} {entry['solution'][lang]}".lower()
            if q not in hay:
                continue
        items.append(serialize_error(entry, lang))

    return jsonify({
        "total": len(items),
        "categories": {k: v[lang] for k, v in CATEGORIES.items()},
        "errors": items,
    })


@app.route("/api/error/<int:error_id>")
@login_required_api
def get_error_by_id(error_id: int):
    lang = _safe_lang(request.args.get("lang"))
    gender = _safe_gender(request.args.get("gender"))
    with_audio = request.args.get("audio", "1") != "0"

    entry = next((e for e in ERRORS if e["id"] == error_id), None)
    if not entry:
        return jsonify({"found": False, "error": "Error ID not found"}), 404

    payload = {
        "found": True,
        "query": entry["display_code"],
        "match": serialize_error(entry, lang, 100.0),
        "alternatives": [],
    }
    if with_audio:
        payload = _attach_voice_note(payload, lang, gender)
    return jsonify(payload)


@app.route("/api/match", methods=["POST"])
@login_required_api
def api_match():
    data = request.get_json(silent=True) or {}
    query = (data.get("query") or "").strip()
    lang = _safe_lang(data.get("lang"))
    gender = _safe_gender(data.get("gender"))
    attempt = _safe_attempt(data.get("attempt", 1))
    with_audio = bool(data.get("include_audio", True))

    if not query:
        return jsonify({"error": "Please enter an error code or description."}), 400

    result = match_error(query, lang=lang)
    if with_audio:
        if result.get("found"):
            result = _attach_voice_note(result, lang, gender)
        else:
            result = _attach_unidentified(result, lang, gender, mode="text", query_text=query, attempt=attempt)
    return jsonify(result)


@app.route("/api/screenshot", methods=["POST"])
@login_required_api
def api_screenshot():
    lang = _safe_lang(request.form.get("lang"))
    gender = _safe_gender(request.form.get("gender"))
    attempt = _safe_attempt(request.form.get("attempt", 1))
    file = request.files.get("image")

    if not file or not file.filename:
        return jsonify({"error": "Please upload a screenshot image."}), 400

    ext = Path(secure_filename(file.filename)).suffix.lower() or ".png"
    if ext not in ALLOWED_IMAGE_EXT:
        return jsonify({"error": f"Unsupported image format ({ext}). Use PNG, JPG, WEBP, or BMP."}), 400

    temp_path = UPLOAD_DIR / f"shot_{uuid.uuid4().hex}{ext}"
    file.save(temp_path)
    try:
        extracted = extract_text_from_image(temp_path)
    except Exception as exc:
        return jsonify({"error": f"Could not read screenshot: {exc}"}), 500
    finally:
        temp_path.unlink(missing_ok=True)

    if not extracted:
        result = {
            "found": False,
            "query": "(Unreadable screenshot)",
            "extracted_text": "",
            "match": None,
            "alternatives": [],
        }
        result = _attach_unidentified(
            result, lang, gender, mode="screenshot", query_text="(Unreadable screenshot)", attempt=attempt
        )
        return jsonify(result)

    result = match_error(extracted, lang=lang)
    result["extracted_text"] = extracted
    if result.get("found"):
        result = _attach_voice_note(result, lang, gender)
    else:
        result = _attach_unidentified(
            result, lang, gender, mode="screenshot", query_text=extracted, attempt=attempt
        )
    return jsonify(result)


@app.route("/api/voice-input", methods=["POST"])
@login_required_api
def api_voice_input():
    lang = _safe_lang(request.form.get("lang"))
    input_lang = (request.form.get("input_lang") or "auto").strip().lower()
    gender = _safe_gender(request.form.get("gender"))
    attempt = _safe_attempt(request.form.get("attempt", 1))
    file = request.files.get("audio")

    if not file or not file.filename:
        return jsonify({"error": "Please record or upload a voice note."}), 400

    ext = Path(secure_filename(file.filename)).suffix.lower() or ".webm"
    if ext not in ALLOWED_AUDIO_EXT:
        return jsonify({"error": f"Unsupported audio format ({ext}). Use MP3, WAV, M4A, OGG, or WEBM."}), 400

    temp_path = UPLOAD_DIR / f"voice_{uuid.uuid4().hex}{ext}"
    file.save(temp_path)
    try:
        transcript = transcribe_voice_input(temp_path, lang=input_lang)
    except Exception as exc:
        return jsonify({"error": f"Could not transcribe voice note: {exc}"}), 500
    finally:
        temp_path.unlink(missing_ok=True)

    if not transcript:
        result = {
            "found": False,
            "query": "(Unclear voice note)",
            "transcript": "",
            "match": None,
            "alternatives": [],
        }
        result = _attach_unidentified(
            result, lang, gender, mode="voice", query_text="(Unclear voice note)", attempt=attempt
        )
        return jsonify(result)

    result = match_error(transcript, lang=lang)
    result["transcript"] = transcript
    if result.get("found"):
        result = _attach_voice_note(result, lang, gender)
    else:
        result = _attach_unidentified(
            result, lang, gender, mode="voice", query_text=transcript, attempt=attempt
        )
    return jsonify(result)


@app.route("/api/escalation-tts", methods=["POST"])
@login_required_api
def api_escalation_tts():
    """Regenerate the verify-retry or escalation voice note when language/gender changes."""
    data = request.get_json(silent=True) or {}
    lang = _safe_lang(data.get("lang"))
    gender = _safe_gender(data.get("gender"))
    kind = (data.get("kind") or "escalate").strip().lower()
    msg = VERIFY_MESSAGES[lang] if kind == "verify" else ESCALATION_MESSAGES[lang]
    try:
        audio = synthesize_voice_note(msg, lang=lang, gender=gender)
        return jsonify({"ok": True, "kind": kind, "message": msg, "audio": audio})
    except Exception as exc:
        return jsonify({"ok": False, "kind": kind, "message": msg, "error": str(exc)}), 500


@app.route("/api/raise-token", methods=["POST"])
@login_required_api
def api_raise_token():
    """Raise a support token and return a pre-filled WhatsApp link to the assigned employee."""
    data = request.get_json(silent=True) or {}
    error_query = (data.get("query") or "Unidentified error").strip()
    mode = (data.get("mode") or "text").strip()
    lang = _safe_lang(data.get("lang"))
    user = session.get("user") or {}
    employee = get_assigned_employee(user)

    # Create persistent Token ID (TKN-0001, ...)
    with _esc_lock:
        records = []
        if ESCALATION_LOG_PATH.exists():
            try:
                records = json.loads(ESCALATION_LOG_PATH.read_text(encoding="utf-8"))
            except Exception:
                records = []
        token_id = f"TKN-{len(records) + 1:04d}"
        now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        record = {
            "ticket_id": token_id,
            "query": error_query,
            "input_mode": mode,
            "language": lang,
            "status": "Token Raised",
            "created_at": now_str,
            "reported_by": {
                "user_id": user.get("user_id"),
                "bc_name": user.get("bc_name") or user.get("name"),
                "bc_number": user.get("bc_number") or user.get("user_id"),
                "bank_name": user.get("bank_name"),
                "branch_name": user.get("branch_name"),
                "branch_code": user.get("branch_code"),
                "village_name": user.get("village_name"),
                "district": user.get("district"),
            },
            "assigned_employee": employee,
        }
        records.append(record)
        ESCALATION_LOG_PATH.write_text(
            json.dumps(records, indent=2, ensure_ascii=False),
            encoding="utf-8",
        )

    wa_text = (
        f"Hello {employee['name']},\n"
        f"I am facing an unidentified error in BC Tech Support.\n\n"
        f"Token ID: {token_id}\n"
        f"Error: {error_query}\n"
        f"BC Name: {user.get('bc_name') or user.get('name', '-')}\n"
        f"BC Number: {user.get('bc_number') or user.get('user_id', '-')}\n"
        f"Bank: {user.get('bank_name', 'Canara Bank')}\n"
        f"Branch: {user.get('branch_name', '-')} ({user.get('branch_code', '-')})\n"
        f"Village: {user.get('village_name', '-')}\n"
        f"District: {user.get('district', '-')}\n"
        f"Time: {now_str}\n\n"
        f"Please help resolve this error."
    )
    wa_url = f"https://wa.me/{employee['phone']}?text={quote(wa_text)}"

    return jsonify({
        "ok": True,
        "token_id": token_id,
        "employee": employee,
        "whatsapp_message": wa_text,
        "whatsapp_url": wa_url,
    })


@app.route("/api/escalations")
@login_required_api
def list_escalations():
    """Return logged unidentified errors escalated to the team."""
    if not ESCALATION_LOG_PATH.exists():
        return jsonify({"total": 0, "escalations": []})
    try:
        records = json.loads(ESCALATION_LOG_PATH.read_text(encoding="utf-8"))
    except Exception:
        records = []
    return jsonify({"total": len(records), "escalations": list(reversed(records))})


# ------------------------------------------------------------------
# Meta WhatsApp Cloud API Webhook Routes
# ------------------------------------------------------------------
@app.route("/webhook", methods=["GET"])
def whatsapp_verify_webhook():
    mode = request.args.get("hub.mode")
    token = request.args.get("hub.verify_token")
    challenge = request.args.get("hub.challenge")
    cfg = get_whatsapp_config()
    verify_token = cfg["verify_token"]

    matched = bool(token and verify_token and token == verify_token)
    print(f"[WA] Webhook verify: mode={mode} matched={matched} has_challenge={bool(challenge)}")

    if mode == "subscribe" and matched and challenge:
        return challenge, 200
    return "Verification failed", 403


@app.route("/webhook", methods=["POST"])
def whatsapp_receive_webhook():
    data = request.get_json(silent=True) or {}
    if data.get("object") == "whatsapp_business_account":
        queued = handle_webhook_payload(data, _log_escalation)
        return jsonify({"status": "received", "queued": queued}), 200
    return jsonify({"status": "ignored"}), 200


@app.route("/api/whatsapp/status")
def whatsapp_status():
    return jsonify(get_whatsapp_status())


@app.route("/api/whatsapp/test-simulate", methods=["POST"])
@login_required_api
def whatsapp_test_simulate():
    """Simulate a WhatsApp message locally without calling Meta's API."""
    data = request.get_json(silent=True) or {}
    phone = (data.get("phone") or "910000000000").strip()
    query = (data.get("query") or "").strip()
    mode = (data.get("mode") or "text").strip()
    if not query:
        return jsonify({"error": "query is required"}), 400
    reply = build_reply_for_query(phone, query, mode, _log_escalation)
    if reply.get("audio_filename"):
        reply["audio_url"] = f"/api/audio/{reply['audio_filename']}"
    return jsonify(reply)


@app.route("/api/tts", methods=["POST"])
@login_required_api
def api_tts():
    data = request.get_json(silent=True) or {}
    error_id = data.get("error_id")
    lang = _safe_lang(data.get("lang"))
    gender = _safe_gender(data.get("gender"))

    if error_id is not None:
        entry = next((e for e in ERRORS if e["id"] == int(error_id)), None)
        if not entry:
            return jsonify({"error": "Error ID not found."}), 404
        speech_text = clean_for_speech(entry["title"], entry["display_code"], entry["solution"][lang], lang)
    else:
        speech_text = (data.get("text") or "").strip()
        if not speech_text:
            return jsonify({"error": "No text provided for voice note."}), 400

    try:
        audio = synthesize_voice_note(speech_text, lang=lang, gender=gender)
        return jsonify({"ok": True, "audio": audio, "speech_text": speech_text})
    except Exception as exc:
        return jsonify({"ok": False, "error": str(exc)}), 500


@app.route("/api/audio/<path:filename>")
@login_required_api
def serve_audio(filename: str):
    safe_name = Path(filename).name
    if safe_name != filename or not (AUDIO_CACHE_DIR / safe_name).exists():
        return jsonify({"error": "Audio file not found"}), 404
    download = request.args.get("download") == "1"
    return send_from_directory(
        AUDIO_CACHE_DIR,
        safe_name,
        as_attachment=download,
        download_name=f"BC-Tech-Support-{safe_name}",
        conditional=True,
    )


if __name__ == "__main__":
    ip = _get_local_ip()
    wa = get_whatsapp_status()
    print("=" * 60)
    print("  BC Tech Support — Canara Bank Fixed Point BC Helper")
    print(f"  Built-in Knowledge Base : {len(ERRORS)} Errors & SOPs")
    print("  Languages               : English, Tamil, Telugu, Hindi")
    print("  Inputs                  : Text | Voice Note | Screenshot")
    print(f"  WhatsApp Cloud Webhook  : /webhook (configured={wa['configured']})")
    print("  Local URL               : http://127.0.0.1:5050")
    print(f"  Phone / Same Wi-Fi URL  : http://{ip}:5050")
    print("=" * 60)
    app.run(host="0.0.0.0", port=5050, debug=False)
