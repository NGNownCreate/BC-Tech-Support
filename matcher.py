# -*- coding: utf-8 -*-
"""Smart multi-signal matcher for Canara Bank BC errors (text, OCR, voice notes)."""

from __future__ import annotations

import re
from difflib import SequenceMatcher
from knowledge_base import CATEGORIES, ERRORS


def _normalize(text: str) -> str:
    if not text:
        return ""
    s = text.lower()
    # Keep letters (including Indic scripts), digits, colons, hyphens, spaces
    s = re.sub(r"[“”\"'`’()\[\]{},;!?.|_/\\]+", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def _compact(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", text.lower())


def _fix_ocr_variants(text: str) -> str:
    """Create a light OCR-tolerant variant (e.g., DBI23 -> db123, D8126 -> db126)."""
    s = text.lower()
    s = re.sub(r"\bd[b8]\s*([1il]{1}\s*2\s*[36])\b", lambda m: "db" + re.sub(r"\s+", "", m.group(1)).replace("i", "1").replace("l", "1"), s)
    s = re.sub(r"\bpe\s*([1il]0[06])\b", lambda m: "pe" + m.group(1).replace("i", "1").replace("l", "1"), s)
    s = re.sub(r"\b999\s*[:\-]\s*(248|200)\b", r"999:\1", s)
    s = re.sub(r"\bi\s*305\b", "i305", s)
    return s


def _score_entry(entry: dict, raw: str, norm: str, compact: str, ocr_fixed: str) -> float:
    score = 0.0
    combined_norm = f"{norm} {ocr_fixed}"
    tokens = set(re.findall(r"[^\s:]+", combined_norm))

    # 1. Exact code matching (highest priority, word-boundary safe)
    for code in entry["codes"]:
        c_low = code.lower()
        c_comp = _compact(code)
        if not c_comp:
            continue

        bounded_hit = bool(re.search(rf"(?<![a-z0-9]){re.escape(c_low)}(?![a-z0-9])", combined_norm))

        # Special handling for very short 2-letter/digit codes so they don't false-match normal words
        if len(c_comp) <= 2:
            if bounded_hit:
                score = max(score, 96.0 if norm == c_low else 84.0)
        else:
            # Handle compound codes like 999:248 vs 999-200 vs 999
            if c_low == "999-200":
                if bounded_hit or bool(re.search(r"(?<![a-z0-9])999[:\- ]200(?![a-z0-9])", combined_norm)):
                    score = max(score, 99.0)
            elif bounded_hit:
                if c_low == "999" and ("999:248" in combined_norm or "999-200" in combined_norm or "999:200" in combined_norm):
                    score = max(score, 40.0)
                elif c_low == "521":
                    if "geo" in combined_norm or "coordinate" in combined_norm:
                        score = max(score, 98.0 if entry["id"] == 8 else 65.0)
                    else:
                        score = max(score, 95.0 if entry["id"] == 6 else 62.0)
                else:
                    score = max(score, 96.0 if norm == c_low else 90.0)

    # Exact match for 999:200 / 999 200 and 999:248 OCR variations (bounded)
    if entry["id"] == 34 and re.search(r"(?<![a-z0-9])999[:\- ]200(?![a-z0-9])", combined_norm):
        score = max(score, 99.0)
    if entry["id"] == 10 and re.search(r"(?<![a-z0-9])999[:\- ]248(?![a-z0-9])", combined_norm):
        score = max(score, 99.0)

    # 2. Keyword & phrase matching
    # Guard against "print" substrings inside "fingerprint" in EN/TA/TE/HI
    is_fingerprint_query = any(
        fp in raw.lower()
        for fp in ("fingerprint", "finger print", "பிங்கர்பிரிண்ட்", "கைரேகை", "ఫింగర్‌ప్రింట్", "ఫింగర్ ప్రింట్", "ఫింగర్ప్రింట్", "फिंगरप्रिंट", "फिंगर प्रिंट")
    )
    print_words = {"print", "ప్రింట్", "பிரிண்ட்", "प्रिंट"}
    kw_hits = 0.0
    for kw in entry["keywords"]:
        kw_low = kw.lower()
        if is_fingerprint_query and kw_low in print_words:
            continue
        # Use word boundaries for short ASCII/numeric keywords so "999" doesn't match "XYZ999"
        if re.fullmatch(r"[a-z0-9]{1,5}", kw_low):
            hit = bool(re.search(rf"(?<![a-z0-9]){re.escape(kw_low)}(?![a-z0-9])", combined_norm))
        else:
            hit = kw_low in combined_norm or kw_low in raw.lower()
        if hit:
            kw_len = len(kw_low.split())
            if kw_len >= 3:
                kw_hits += 38.0
            elif kw_len == 2:
                kw_hits += 26.0
            elif len(kw_low) >= 4:
                kw_hits += 18.0
            else:
                kw_hits += 12.0

    if kw_hits > 0:
        score = max(score, min(92.0, 48.0 + kw_hits)) if score < 60 else min(100.0, score + min(12.0, kw_hits * 0.2))

    # 3. Direct fuzzy similarity against official error text & title
    target = _normalize(f"{entry['title']} {entry['error_en']}")
    ratio = SequenceMatcher(None, norm, target).ratio() * 100.0
    target_tokens = set(t for t in re.findall(r"[a-z0-9]+", target) if len(t) >= 3)
    query_tokens = set(t for t in tokens if len(t) >= 3)
    overlap = 0.0
    if target_tokens and query_tokens:
        common = target_tokens & query_tokens
        overlap = (len(common) / max(1, min(len(target_tokens), len(query_tokens)))) * 68.0
        # Extra boost for long matching words
        if any(len(w) >= 7 for w in common):
            overlap += 8.0

    fuzzy_score = max(ratio * 0.9, overlap)
    if fuzzy_score > score:
        score = fuzzy_score

    # Slight disambiguation for UW (daily limit) — no 61 monthly entry in new PDF
    if "daily" in combined_norm and entry["id"] == 25:
        score = min(100.0, score + 18.0)

    # Disambiguate Bluetooth scanner vs Bluetooth printer
    has_printer_word = "printer" in combined_norm or (
        "print" in combined_norm and not is_fingerprint_query
    )
    if has_printer_word:
        if entry["id"] == 13:
            score = min(100.0, score + 22.0)
        elif entry["id"] in (10, 15):
            score = max(0.0, score - 15.0)

    # Disambiguate BC Agent Periodic E-KYC (48) vs Customer Re-KYC (47)
    is_bc_periodic_kyc = any(
        k in combined_norm
        for k in ("bc e-kyc", "bc ekyc", "bc kyc", "bc agent", "periodic kyc", "11 month", "do re-kyc", "touchpoint")
    )
    if is_bc_periodic_kyc:
        if entry["id"] == 48:
            score = min(100.0, score + 28.0)
        elif entry["id"] == 47:
            score = max(0.0, score - 18.0)

    return round(min(99.9, score), 1)


def serialize_error(entry: dict, lang: str = "en", confidence: float | None = None) -> dict:
    lang = lang if lang in ("en", "ta", "te", "hi") else "en"
    cat = CATEGORIES[entry["category"]]
    return {
        "id": entry["id"],
        "display_code": entry["display_code"],
        "title": entry["title"],
        "error_en": entry["error_en"],
        "category": entry["category"],
        "category_label": cat[lang],
        "category_en": cat["en"],
        "solution": entry["solution"][lang],
        "solution_en": entry["solution"]["en"],
        "all_solutions": entry["solution"],
        "confidence": round(confidence, 1) if confidence is not None else None,
    }


def match_error(query: str, lang: str = "en") -> dict:
    """Match a user query (typed text, OCR output, or voice transcript) against all 38 errors."""
    raw = (query or "").strip()
    if not raw:
        return {"found": False, "query": raw, "match": None, "alternatives": []}

    norm = _normalize(raw)
    compact = _compact(raw)
    ocr_fixed = _fix_ocr_variants(raw)

    scored = []
    for entry in ERRORS:
        s = _score_entry(entry, raw, norm, compact, ocr_fixed)
        if s >= 28.0:
            scored.append((s, entry))

    scored.sort(key=lambda pair: pair[0], reverse=True)

    if not scored or scored[0][0] < 45.0:
        suggestions = [serialize_error(e, lang, s) for s, e in scored[:3]]
        return {
            "found": False,
            "query": raw,
            "match": None,
            "alternatives": suggestions,
        }

    top_score, top_entry = scored[0]
    alternatives = [
        serialize_error(e, lang, s)
        for s, e in scored[1:4]
        if s >= max(42.0, top_score - 32.0)
    ]

    return {
        "found": True,
        "query": raw,
        "match": serialize_error(top_entry, lang, top_score),
        "alternatives": alternatives,
    }
