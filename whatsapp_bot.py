# -*- coding: utf-8 -*-
"""
Meta WhatsApp Cloud API integration for BC Tech Support.
Supports:
  - Text errors, Screenshots (Windows OCR), and Voice Notes (Whisper STT)
  - 4 Languages: English (en), Tamil (ta), Telugu (te), Hindi (hi)
  - Native WhatsApp voice note replies (MP3 converted to OGG/OPUS via ffmpeg)
  - Per-number language preference & 2-step Verify -> Escalate flow
  - Safe credential loading from .env (never prints or logs secret values)
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import threading
import uuid
from collections import deque
from datetime import datetime
from pathlib import Path
from typing import Callable

import requests

from knowledge_base import ERRORS, ESCALATION_MESSAGES, VERIFY_MESSAGES
from matcher import match_error
from ocr_helper import extract_text_from_image
from voice_helper import AUDIO_CACHE_DIR, clean_for_speech, synthesize_voice_note, transcribe_voice_input

BASE_DIR = Path(__file__).parent
UPLOAD_DIR = BASE_DIR / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)
SESSIONS_PATH = BASE_DIR / "whatsapp_sessions.json"
FALLBACK_ENV_PATH = Path(r"C:\Users\Gopi\canara-bc-ai\canara-bc-ai\.env")
GRAPH_API_VERSION = "v21.0"

_session_lock = threading.Lock()
_seen_lock = threading.Lock()
_seen_message_ids: deque[str] = deque(maxlen=500)

LANG_NAMES = {
    "en": "English",
    "ta": "தமிழ் (Tamil)",
    "te": "తెలుగు (Telugu)",
    "hi": "हिन्दी (Hindi)",
}

LANG_ALIASES = {
    "1": "en", "en": "en", "eng": "en", "english": "en", "lang_en": "en",
    "2": "ta", "ta": "ta", "tam": "ta", "tamil": "ta", "தமிழ்": "ta", "lang_ta": "ta",
    "3": "te", "te": "te", "tel": "te", "telugu": "te", "తెలుగు": "te", "lang_te": "te",
    "4": "hi", "hi": "hi", "hin": "hi", "hindi": "hi", "हिन्दी": "hi", "हिंदी": "hi", "lang_hi": "hi",
}

LANG_CONFIRM = {
    "en": "Language set to *English*.\n\nNow send your BC App *error code/text*, *screenshot*, or *voice note*.",
    "ta": "மொழி *தமிழ்* ஆக அமைக்கப்பட்டது.\n\nஇப்போது உங்கள் BC ஆப் *பிழைக் குறியீடு/செய்தி*, *screenshot*, அல்லது *voice note* அனுப்பவும்.",
    "te": "భాష *తెలుగు* గా సెట్ చేయబడింది.\n\nఇప్పుడు మీ BC యాప్ *ఎర్రర్ కోడ్/మెసేజ్*, *screenshot*, లేదా *voice note* పంపండి.",
    "hi": "भाषा *हिन्दी* सेट की गई है।\n\nअब अपना BC ऐप *एरर कोड/मैसेज*, *स्क्रीनशॉट*, या *वॉइस नोट* भेजें।",
}


def _parse_env_file(path: Path) -> dict[str, str]:
    vals: dict[str, str] = {}
    if not path.exists():
        return vals
    for raw in path.read_text(encoding="utf-8", errors="ignore").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        k = k.strip()
        v = v.strip().strip('"').strip("'")
        if k:
            vals[k] = v
    return vals


def get_whatsapp_config() -> dict:
    """Load WhatsApp Cloud API credentials from env or .env files (never exposing values)."""
    local_env = BASE_DIR / ".env"
    file_vals: dict[str, str] = {}
    source = "environment"

    if local_env.exists():
        file_vals = _parse_env_file(local_env)
        source = str(local_env)
    elif FALLBACK_ENV_PATH.exists():
        file_vals = _parse_env_file(FALLBACK_ENV_PATH)
        source = str(FALLBACK_ENV_PATH)

    def _get(key: str) -> str:
        return (os.getenv(key) or file_vals.get(key) or "").strip()

    return {
        "access_token": _get("WHATSAPP_ACCESS_TOKEN"),
        "phone_number_id": _get("WHATSAPP_PHONE_NUMBER_ID"),
        "verify_token": _get("WHATSAPP_VERIFY_TOKEN"),
        "source": source,
    }


def get_safe_status() -> dict:
    cfg = get_whatsapp_config()
    return {
        "configured": bool(cfg["access_token"] and cfg["phone_number_id"] and cfg["verify_token"]),
        "has_access_token": bool(cfg["access_token"]),
        "has_phone_number_id": bool(cfg["phone_number_id"]),
        "has_verify_token": bool(cfg["verify_token"]),
        "webhook_path": "/webhook",
        "graph_version": GRAPH_API_VERSION,
        "env_source": Path(cfg["source"]).name if cfg["source"] != "environment" else "environment",
    }


def _load_sessions() -> dict:
    if not SESSIONS_PATH.exists():
        return {}
    try:
        return json.loads(SESSIONS_PATH.read_text(encoding="utf-8"))
    except Exception:
        return {}


def _save_sessions(data: dict) -> None:
    SESSIONS_PATH.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")


def _get_user_session(phone: str) -> dict:
    with _session_lock:
        sessions = _load_sessions()
        sess = sessions.get(phone) or {"lang": "en", "gender": "female", "attempts": 0}
        return dict(sess)


def _update_user_session(phone: str, **updates) -> dict:
    with _session_lock:
        sessions = _load_sessions()
        sess = sessions.get(phone) or {"lang": "en", "gender": "female", "attempts": 0}
        sess.update(updates)
        sess["updated_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        sessions[phone] = sess
        _save_sessions(sessions)
        return dict(sess)


def _mark_message_seen(msg_id: str) -> bool:
    """Return True if msg_id is new, False if already processed (deduplication)."""
    if not msg_id:
        return True
    with _seen_lock:
        if msg_id in _seen_message_ids:
            return False
        _seen_message_ids.append(msg_id)
        return True


def _graph_url(path: str) -> str:
    return f"https://graph.facebook.com/{GRAPH_API_VERSION}/{path.lstrip('/')}"


def _convert_to_opus_ogg(audio_path: Path) -> tuple[Path, str]:
    """Convert MP3/WAV to OGG/OPUS so WhatsApp renders a native voice note waveform bubble."""
    ogg_path = audio_path.with_suffix(".ogg")
    if ogg_path.exists() and ogg_path.stat().st_size > 500:
        return ogg_path, "audio/ogg; codecs=opus"
    try:
        proc = subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-i",
                str(audio_path),
                "-c:a",
                "libopus",
                "-b:a",
                "32k",
                "-ar",
                "48000",
                "-ac",
                "1",
                str(ogg_path),
            ],
            capture_output=True,
            timeout=25,
        )
        if proc.returncode == 0 and ogg_path.exists() and ogg_path.stat().st_size > 500:
            return ogg_path, "audio/ogg; codecs=opus"
    except Exception:
        pass
    mime = "audio/mpeg" if audio_path.suffix.lower() == ".mp3" else "audio/wav"
    return audio_path, mime


def send_whatsapp_text(to: str, body: str) -> dict:
    cfg = get_whatsapp_config()
    if not cfg["access_token"] or not cfg["phone_number_id"]:
        return {"ok": False, "error": "WhatsApp credentials not configured"}

    payload = {
        "messaging_product": "whatsapp",
        "to": to,
        "type": "text",
        "text": {"body": body[:4000]},
    }
    resp = requests.post(
        _graph_url(f"{cfg['phone_number_id']}/messages"),
        headers={
            "Authorization": f"Bearer {cfg['access_token']}",
            "Content-Type": "application/json",
        },
        json=payload,
        timeout=20,
    )
    if resp.ok:
        return {"ok": True, "status": resp.status_code}
    print(f"[WA] Text send failed: HTTP {resp.status_code} — {resp.text[:250]}")
    return {"ok": False, "status": resp.status_code, "error": resp.text[:250]}


def send_whatsapp_language_menu(to: str) -> dict:
    """Send an interactive 4-language list menu (English, Tamil, Telugu, Hindi)."""
    cfg = get_whatsapp_config()
    if not cfg["access_token"] or not cfg["phone_number_id"]:
        return {"ok": False, "error": "WhatsApp credentials not configured"}

    payload = {
        "messaging_product": "whatsapp",
        "to": to,
        "type": "interactive",
        "interactive": {
            "type": "list",
            "header": {"type": "text", "text": "BC Tech Support"},
            "body": {
                "text": (
                    f"Welcome to *BC Tech Support* ({len(ERRORS)} Canara Bank BC errors & SOPs).\n\n"
                    "Choose your language below, or reply *1* English, *2* Tamil, *3* Telugu, *4* Hindi.\n\n"
                    "Then send an *error code/text*, *screenshot*, or *voice note*."
                )
            },
            "footer": {"text": "Canara Bank Fixed Point BC Helper"},
            "action": {
                "button": "Select Language",
                "sections": [
                    {
                        "title": "Available Languages",
                        "rows": [
                            {"id": "lang_en", "title": "English", "description": "Solutions & voice note in English"},
                            {"id": "lang_ta", "title": "தமிழ் (Tamil)", "description": "தமிழில் தீர்வு மற்றும் குரல் செய்தி"},
                            {"id": "lang_te", "title": "తెలుగు (Telugu)", "description": "తెలుగులో పరిష్కారం & వాయిస్ నోట్"},
                            {"id": "lang_hi", "title": "हिन्दी (Hindi)", "description": "हिन्दी में समाधान और वॉइस नोट"},
                        ],
                    }
                ],
            },
        },
    }
    resp = requests.post(
        _graph_url(f"{cfg['phone_number_id']}/messages"),
        headers={
            "Authorization": f"Bearer {cfg['access_token']}",
            "Content-Type": "application/json",
        },
        json=payload,
        timeout=20,
    )
    if resp.ok:
        return {"ok": True, "status": resp.status_code}
    # Fallback to plain text menu if interactive fails
    return send_whatsapp_text(
        to,
        "Welcome to *BC Tech Support*!\n"
        "Choose language by replying:\n"
        "1 - English\n2 - தமிழ் (Tamil)\n3 - తెలుగు (Telugu)\n4 - हिन्दी (Hindi)\n\n"
        "Then send any error code (e.g. *DB126*, *78*, *WZ*, *Out of Compliance*), *screenshot*, or *voice note*.",
    )


def send_whatsapp_voice_note(to: str, audio_filename: str) -> dict:
    """Upload cached MP3 (converted to OGG/OPUS) and send as a WhatsApp voice note."""
    cfg = get_whatsapp_config()
    if not cfg["access_token"] or not cfg["phone_number_id"]:
        return {"ok": False, "error": "WhatsApp credentials not configured"}

    src_path = AUDIO_CACHE_DIR / audio_filename
    if not src_path.exists():
        return {"ok": False, "error": "Audio file missing"}

    upload_path, mime_type = _convert_to_opus_ogg(src_path)
    headers = {"Authorization": f"Bearer {cfg['access_token']}"}

    with open(upload_path, "rb") as f:
        up_resp = requests.post(
            _graph_url(f"{cfg['phone_number_id']}/media"),
            headers=headers,
            data={"messaging_product": "whatsapp", "type": mime_type},
            files={"file": (upload_path.name, f, mime_type)},
            timeout=30,
        )
    if not up_resp.ok:
        print(f"[WA] Media upload failed: HTTP {up_resp.status_code} — {up_resp.text[:250]}")
        return {"ok": False, "status": up_resp.status_code, "error": up_resp.text[:250]}

    media_id = up_resp.json().get("id")
    if not media_id:
        return {"ok": False, "error": "No media ID returned"}

    msg_resp = requests.post(
        _graph_url(f"{cfg['phone_number_id']}/messages"),
        headers={**headers, "Content-Type": "application/json"},
        json={
            "messaging_product": "whatsapp",
            "to": to,
            "type": "audio",
            "audio": {"id": media_id},
        },
        timeout=20,
    )
    if msg_resp.ok:
        return {"ok": True, "status": msg_resp.status_code, "media_id": media_id}
    print(f"[WA] Audio send failed: HTTP {msg_resp.status_code} — {msg_resp.text[:250]}")
    return {"ok": False, "status": msg_resp.status_code, "error": msg_resp.text[:250]}


def download_whatsapp_media(media_id: str, default_ext: str) -> Path:
    """Download incoming image/audio attachment from Meta Graph API."""
    cfg = get_whatsapp_config()
    if not cfg["access_token"]:
        raise RuntimeError("WHATSAPP_ACCESS_TOKEN missing")

    headers = {"Authorization": f"Bearer {cfg['access_token']}"}
    meta_resp = requests.get(_graph_url(media_id), headers=headers, timeout=20)
    meta_resp.raise_for_status()
    meta = meta_resp.json()
    dl_url = meta.get("url")
    if not dl_url:
        raise RuntimeError("No media download URL returned by Meta")

    mime = (meta.get("mime_type") or "").lower()
    ext = default_ext
    if "png" in mime:
        ext = ".png"
    elif "jpeg" in mime or "jpg" in mime:
        ext = ".jpg"
    elif "webp" in mime:
        ext = ".webp"
    elif "ogg" in mime or "opus" in mime:
        ext = ".ogg"
    elif "mpeg" in mime or "mp3" in mime:
        ext = ".mp3"
    elif "mp4" in mime or "m4a" in mime:
        ext = ".m4a"
    elif "wav" in mime:
        ext = ".wav"

    out_path = UPLOAD_DIR / f"wa_{uuid.uuid4().hex}{ext}"
    bin_resp = requests.get(dl_url, headers=headers, timeout=30)
    bin_resp.raise_for_status()
    out_path.write_bytes(bin_resp.content)
    return out_path


def build_reply_for_query(
    phone: str,
    query: str,
    input_mode: str,
    log_escalation_fn: Callable[[str, str, str], dict],
) -> dict:
    """Core logic: match query (or handle commands) and build text + voice-note response."""
    sess = _get_user_session(phone)
    lang = sess.get("lang", "en")
    gender = "female"
    q_clean = (query or "").strip()
    q_low = q_clean.lower()

    # 1. Greeting / menu / language list
    if input_mode == "text" and q_low in ("hi", "hello", "hey", "start", "menu", "lang", "language"):
        return {"action": "menu", "lang": lang}

    # 2. Quick language selection (1/2/3/4, en/ta/te/hi, list reply IDs)
    if input_mode == "text" and q_low in LANG_ALIASES:
        new_lang = LANG_ALIASES[q_low]
        _update_user_session(phone, lang=new_lang)
        return {
            "action": "text",
            "lang": new_lang,
            "text": LANG_CONFIRM[new_lang],
            "audio_filename": None,
        }

    # 3. Help command (female voice only)
    if input_mode == "text" and q_low == "help":
        return {
            "action": "text",
            "lang": lang,
            "text": (
                "*BC Tech Support — Quick Guide*\n"
                "• Send any error code (e.g. *DB123*, *DB126*, *78*, *WZ*, *521*, *Out of Compliance*, *Re-KYC*)\n"
                "• Send a *screenshot* photo of the error\n"
                "• Send a *voice note* describing the error\n"
                "• Reply *menu* to change language (English / தமிழ் / తెలుగు / हिन्दी)"
            ),
            "audio_filename": None,
        }

    # 5. Match against all 56 built-in Canara Bank errors & SOPs
    result = match_error(q_clean, lang=lang)
    if result.get("found") and result.get("match"):
        _update_user_session(phone, attempts=0)
        m = result["match"]
        reply_text = (
            f"*{m['display_code']} — {m['title']}*\n"
            f"_(Sl No {m['id']} • {m['category_label']})_\n\n"
            f"{m['solution']}"
        )
        speech_text = clean_for_speech(m["title"], m["display_code"], m["solution"], lang)
        audio = synthesize_voice_note(speech_text, lang=lang, gender=gender)
        return {
            "action": "solution",
            "found": True,
            "lang": lang,
            "error_id": m["id"],
            "display_code": m["display_code"],
            "text": reply_text,
            "audio_filename": audio["filename"],
            "voice": audio["voice"],
        }

    # 6. Two-step unidentified error flow per WhatsApp number
    next_attempt = int(sess.get("attempts", 0)) + 1
    if next_attempt < 2:
        _update_user_session(phone, attempts=next_attempt)
        msg = VERIFY_MESSAGES[lang]
        audio = synthesize_voice_note(msg, lang=lang, gender=gender)
        return {
            "action": "verify",
            "found": False,
            "needs_retry": True,
            "escalated": False,
            "attempt": next_attempt,
            "lang": lang,
            "text": f"*Attempt 1 of 2 — Please Verify*\n{msg}",
            "audio_filename": audio["filename"],
            "voice": audio["voice"],
        }

    # Attempt 2+ -> Escalate & reset attempts
    _update_user_session(phone, attempts=0)
    ticket = log_escalation_fn(q_clean or f"(Unclear {input_mode})", f"whatsapp_{input_mode}", lang)
    msg = ESCALATION_MESSAGES[lang]
    audio = synthesize_voice_note(msg, lang=lang, gender=gender)
    return {
        "action": "escalate",
        "found": False,
        "needs_retry": False,
        "escalated": True,
        "ticket_id": ticket["ticket_id"],
        "attempt": next_attempt,
        "lang": lang,
        "text": f"*Escalated to Support Team*\nTicket ID: *{ticket['ticket_id']}*\n\n{msg}",
        "audio_filename": audio["filename"],
        "voice": audio["voice"],
    }


def _process_single_message(message: dict, log_escalation_fn: Callable[[str, str, str], dict]) -> None:
    msg_id = message.get("id", "")
    if not _mark_message_seen(msg_id):
        return

    sender = message.get("from", "")
    msg_type = message.get("type", "unknown")
    if not sender:
        return

    print(f"[WA] Processing message type={msg_type} from=...{sender[-4:]}")
    temp_file: Path | None = None

    try:
        if msg_type == "text":
            query = (message.get("text") or {}).get("body", "")
            mode = "text"
        elif msg_type == "interactive":
            inter = message.get("interactive") or {}
            if inter.get("type") == "list_reply":
                query = (inter.get("list_reply") or {}).get("id", "")
            elif inter.get("type") == "button_reply":
                query = (inter.get("button_reply") or {}).get("id", "")
            else:
                query = "menu"
            mode = "text"
        elif msg_type == "image":
            media_id = (message.get("image") or {}).get("id", "")
            temp_file = download_whatsapp_media(media_id, ".jpg")
            extracted = extract_text_from_image(temp_file)
            caption = (message.get("image") or {}).get("caption", "")
            query = f"{caption} {extracted}".strip()
            mode = "screenshot"
        elif msg_type == "audio":
            media_id = (message.get("audio") or {}).get("id", "")
            temp_file = download_whatsapp_media(media_id, ".ogg")
            sess = _get_user_session(sender)
            query = transcribe_voice_input(temp_file, lang="auto" if sess["lang"] == "en" else sess["lang"])
            mode = "voice"
        else:
            send_whatsapp_text(
                sender,
                "Please send your error as *text*, a *screenshot image*, or a *voice note*.\nReply *menu* to choose language.",
            )
            return

        reply = build_reply_for_query(sender, query, mode, log_escalation_fn)
        if reply["action"] == "menu":
            send_whatsapp_language_menu(sender)
            return

        send_whatsapp_text(sender, reply["text"])
        if reply.get("audio_filename"):
            send_whatsapp_voice_note(sender, reply["audio_filename"])

    except Exception as exc:
        print(f"[WA] Error processing message ({msg_type}): {exc}")
        try:
            send_whatsapp_text(
                sender,
                "Sorry, I had trouble processing that message. Please try sending the error code as text (e.g. *DB126*).",
            )
        except Exception:
            pass
    finally:
        if temp_file and temp_file.exists():
            temp_file.unlink(missing_ok=True)


def handle_webhook_payload(data: dict, log_escalation_fn: Callable[[str, str, str], dict]) -> int:
    """Queue incoming WhatsApp Cloud API messages onto background threads and return count."""
    if data.get("object") != "whatsapp_business_account":
        return 0
    count = 0
    for entry in data.get("entry", []):
        for change in entry.get("changes", []):
            value = change.get("value", {}) or {}
            for message in value.get("messages", []) or []:
                count += 1
                t = threading.Thread(
                    target=_process_single_message,
                    args=(message, log_escalation_fn),
                    daemon=True,
                )
                t.start()
    return count
