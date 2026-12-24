# -*- coding: utf-8 -*-
"""
Authentication & user store for BC Tech Support.
Stores users safely in users.json with hashed passwords (werkzeug.security).
Seeds default demo accounts automatically on first run.
"""

from __future__ import annotations

import hashlib
import json
import re
import secrets
import threading
from datetime import datetime
from pathlib import Path

from werkzeug.security import check_password_hash, generate_password_hash

BASE_DIR = Path(__file__).parent
USERS_PATH = BASE_DIR / "users.json"
SECRET_KEY_PATH = BASE_DIR / ".secret_key"
SUPPORT_TEAM_PATH = BASE_DIR / "support_team.json"
_users_lock = threading.Lock()
VALID_LANGS = {"en", "ta", "te", "hi"}


def _normalize_aadhaar(val: str) -> str:
    return re.sub(r"\D", "", str(val or ""))


def _hash_aadhaar(val: str) -> str:
    digits = _normalize_aadhaar(val)
    return hashlib.sha256(f"bc-aadhaar::{digits}".encode("utf-8")).hexdigest()


def _normalize_dob(val: str) -> str:
    s = str(val or "").strip()
    # Accept YYYY-MM-DD (HTML date input) or DD-MM-YYYY / DD/MM/YYYY
    m = re.fullmatch(r"(\d{2})[-/](\d{2})[-/](\d{4})", s)
    if m:
        return f"{m.group(3)}-{m.group(2)}-{m.group(1)}"
    return s


def get_assigned_employee(user: dict | None) -> dict:
    """Look up the assigned support employee for a BC user by district (with safe fallback)."""
    fallback = {
        "name": "Support Team Officer (Update Name)",
        "role": "BC Technical Support Executive",
        "phone": "919000000000",
        "display_phone": "+91 90000 00000",
    }
    if not SUPPORT_TEAM_PATH.exists():
        return fallback
    try:
        cfg = json.loads(SUPPORT_TEAM_PATH.read_text(encoding="utf-8"))
        default_emp = cfg.get("default") or fallback
        district = ((user or {}).get("district") or "").strip().lower()
        by_dist = cfg.get("by_district") or {}
        emp = by_dist.get(district) or default_emp
        clean_phone = re.sub(r"\D", "", str(emp.get("phone") or "")) or "919000000000"
        return {
            "name": emp.get("name") or fallback["name"],
            "role": emp.get("role") or fallback["role"],
            "phone": clean_phone,
            "display_phone": emp.get("display_phone") or f"+{clean_phone}",
        }
    except Exception:
        return fallback


def get_or_create_secret_key() -> str:
    if SECRET_KEY_PATH.exists():
        key = SECRET_KEY_PATH.read_text(encoding="utf-8").strip()
        if len(key) >= 32:
            return key
    key = secrets.token_hex(32)
    SECRET_KEY_PATH.write_text(key, encoding="utf-8")
    return key


def _default_users() -> dict:
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return {
        "12345": {
            "user_id": "12345",
            "name": "Demo BC Agent",
            "bc_name": "Demo BC Agent",
            "bc_number": "12345",
            "bank_name": "Canara Bank",
            "branch_name": "Main Link Branch",
            "branch_code": "001234",
            "village_name": "Sample Village",
            "district": "Salem",
            "mobile": "",
            "role": "BC Agent",
            "lang": "en",
            "dob": "1995-05-15",
            "aadhaar_hash": _hash_aadhaar("123456789012"),
            "password_hash": generate_password_hash("54321"),
            "created_at": now,
        },
        "admin": {
            "user_id": "admin",
            "name": "Support Admin",
            "bc_name": "Support Admin",
            "bc_number": "ADMIN-01",
            "bank_name": "Canara Bank",
            "branch_name": "Circle Support Branch",
            "branch_code": "000001",
            "village_name": "Head Office",
            "district": "Chennai",
            "mobile": "",
            "role": "Support Admin",
            "lang": "en",
            "dob": "1990-01-01",
            "aadhaar_hash": _hash_aadhaar("999988887777"),
            "password_hash": generate_password_hash("admin123"),
            "created_at": now,
        },
    }


def _load_users() -> dict:
    if not USERS_PATH.exists():
        defaults = _default_users()
        USERS_PATH.write_text(json.dumps(defaults, indent=2, ensure_ascii=False), encoding="utf-8")
        return defaults
    try:
        data = json.loads(USERS_PATH.read_text(encoding="utf-8"))
        if not isinstance(data, dict) or not data:
            defaults = _default_users()
            USERS_PATH.write_text(json.dumps(defaults, indent=2, ensure_ascii=False), encoding="utf-8")
            return defaults
        return data
    except Exception:
        defaults = _default_users()
        USERS_PATH.write_text(json.dumps(defaults, indent=2, ensure_ascii=False), encoding="utf-8")
        return defaults


def _save_users(users: dict) -> None:
    USERS_PATH.write_text(json.dumps(users, indent=2, ensure_ascii=False), encoding="utf-8")


def _public_user(rec: dict) -> dict:
    uid = rec["user_id"]
    name = rec["name"]
    return {
        "user_id": uid,
        "name": name,
        "bc_name": rec.get("bc_name") or name,
        "bc_number": rec.get("bc_number") or uid.upper(),
        "bank_name": rec.get("bank_name") or "Canara Bank",
        "branch_name": rec.get("branch_name") or "Main Link Branch",
        "branch_code": rec.get("branch_code") or "001234",
        "village_name": rec.get("village_name") or "Sample Village",
        "district": rec.get("district") or "Salem",
        "mobile": rec.get("mobile", ""),
        "role": rec.get("role", "BC Agent"),
        "lang": rec.get("lang", "en") if rec.get("lang") in VALID_LANGS else "en",
    }


def ensure_users_seeded() -> None:
    with _users_lock:
        _load_users()


def authenticate_user(user_id: str, password: str) -> dict | None:
    uid = (user_id or "").strip().lower()
    pw = password or ""
    if not uid or not pw:
        return None
    with _users_lock:
        users = _load_users()
        rec = users.get(uid)
        if not rec:
            return None
        if not check_password_hash(rec.get("password_hash", ""), pw):
            return None
        return _public_user(rec)


def register_user(
    name: str,
    user_id: str,
    password: str,
    mobile: str = "",
    lang: str = "en",
) -> tuple[dict | None, str | None]:
    clean_name = (name or "").strip()
    clean_uid = (user_id or "").strip().lower()
    clean_mobile = re.sub(r"[^0-9+]", "", (mobile or "").strip())
    clean_lang = (lang or "en").strip().lower()
    if clean_lang not in VALID_LANGS:
        clean_lang = "en"

    if len(clean_name) < 2:
        return None, "Please enter your full name (at least 2 characters)."
    if not re.fullmatch(r"[a-z0-9._-]{3,32}", clean_uid):
        return None, "User ID / Agent Code must be 3–32 characters (letters, numbers, ., _, -)."
    if not password or len(password) < 4:
        return None, "Password must be at least 4 characters long."
    if clean_mobile and len(re.sub(r"\D", "", clean_mobile)) < 10:
        return None, "Please enter a valid 10-digit mobile number (or leave it blank)."

    with _users_lock:
        users = _load_users()
        if clean_uid in users:
            return None, f"User ID '{user_id}' is already registered. Please sign in instead."

        rec = {
            "user_id": clean_uid,
            "name": clean_name,
            "mobile": clean_mobile,
            "role": "BC Agent",
            "lang": clean_lang,
            "password_hash": generate_password_hash(password),
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        }
        users[clean_uid] = rec
        _save_users(users)
        return _public_user(rec), None


def user_exists(user_id: str) -> bool:
    uid = (user_id or "").strip().lower()
    if not uid:
        return False
    with _users_lock:
        users = _load_users()
        return uid in users


def verify_forgot_identity(user_id: str, aadhaar: str) -> tuple[bool, str | None]:
    """Strictly verify BC TID and 12-digit Aadhaar Number against users DB."""
    uid = (user_id or "").strip().lower()
    aad_digits = _normalize_aadhaar(aadhaar)

    if not uid:
        return False, "Please enter your BC TID."
    if len(aad_digits) != 12:
        return False, "Please enter a valid 12-digit Aadhaar number."

    with _users_lock:
        users = _load_users()
        rec = users.get(uid)
        if not rec:
            return False, "Verification failed: BC TID or Aadhaar number does not match our records."

        stored_hash = rec.get("aadhaar_hash") or ""
        if not stored_hash:
            return False, "Aadhaar number not registered for this BC TID. Please contact support."

        if not secrets.compare_digest(stored_hash, _hash_aadhaar(aad_digits)):
            return False, "Verification failed: BC TID or Aadhaar number does not match our records."

        return True, None


def reset_user_password(
    user_id: str,
    new_password: str,
    aadhaar: str = "",
) -> tuple[bool, str | None]:
    """Re-verify TID + Aadhaar before updating the password hash."""
    ok, err = verify_forgot_identity(user_id, aadhaar)
    if not ok:
        return False, err

    uid = (user_id or "").strip().lower()
    pw = new_password or ""
    if len(pw) < 6:
        return False, "New password must be at least 6 characters long."

    with _users_lock:
        users = _load_users()
        rec = users.get(uid)
        if not rec:
            return False, "BC TID not found."
        rec["password_hash"] = generate_password_hash(pw)
        rec["password_updated_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        users[uid] = rec
        _save_users(users)
        return True, None
