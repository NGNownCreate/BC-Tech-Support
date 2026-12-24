# -*- coding: utf-8 -*-
"""
Voice note generation (edge-tts neural Indian voices + pyttsx3 fallback)
and voice note transcription (ffmpeg + local OpenAI Whisper 'tiny').
"""

from __future__ import annotations

import asyncio
import hashlib
import re
import subprocess
import threading
from pathlib import Path

BASE_DIR = Path(__file__).parent
AUDIO_CACHE_DIR = BASE_DIR / "audio_cache"
AUDIO_CACHE_DIR.mkdir(exist_ok=True)

# Neural Indian voices via Microsoft Edge TTS (natural pronunciation, real MP3 files)
VOICE_MAP = {
    "en": {"female": "en-IN-NeerjaExpressiveNeural", "male": "en-IN-PrabhatNeural"},
    "ta": {"female": "ta-IN-PallaviNeural", "male": "ta-IN-ValluvarNeural"},
    "te": {"female": "te-IN-ShrutiNeural", "male": "te-IN-MohanNeural"},
    "hi": {"female": "hi-IN-SwaraNeural", "male": "hi-IN-MadhurNeural"},
}

WHISPER_LANG_MAP = {
    "en": "en",
    "ta": "ta",
    "te": "te",
    "hi": "hi",
    "auto": None,
}

_whisper_model = None
_whisper_lock = threading.Lock()


def clean_for_speech(entry_title: str, display_code: str, solution_text: str, lang: str) -> str:
    """Format an error + solution into a clean, natural voice note script."""
    body = solution_text
    # Read SMS phone numbers more naturally (keep spaces so TTS reads digits nicely)
    body = body.replace("<SPACE>", " space ")
    body = body.replace(">>", ", ")
    body = re.sub(r"\n+", ". ", body)
    body = re.sub(r"\s+", " ", body).strip()

    if lang == "ta":
        intro = f"பிழை {display_code}. தீர்வு: "
    elif lang == "te":
        intro = f"లోపం {display_code}. పరిష్కారం: "
    elif lang == "hi":
        intro = f"त्रुटि {display_code}. समाधान: "
    else:
        intro = f"Error {display_code}, {entry_title}. Solution: "

    return f"{intro}{body}"


async def _edge_save_mp3(text: str, voice: str, out_path: Path, rate: str = "+0%") -> None:
    import edge_tts

    communicate = edge_tts.Communicate(text=text, voice=voice, rate=rate)
    await communicate.save(str(out_path))


def synthesize_voice_note(
    text: str,
    lang: str = "en",
    gender: str = "female",
    rate: str = "+0%",
) -> dict:
    """Generate (or return cached) MP3 voice note. Falls back to pyttsx3 WAV if offline."""
    lang = lang if lang in VOICE_MAP else "en"
    gender = "female"
    voice = VOICE_MAP[lang][gender]

    key = hashlib.sha256(f"{voice}|{rate}|{text}".encode("utf-8")).hexdigest()[:20]
    mp3_path = AUDIO_CACHE_DIR / f"vn_{lang}_{gender}_{key}.mp3"

    if mp3_path.exists() and mp3_path.stat().st_size > 1000:
        return {
            "filename": mp3_path.name,
            "url": f"/api/audio/{mp3_path.name}",
            "voice": voice,
            "engine": "edge-tts",
            "cached": True,
        }

    # Try Edge neural TTS first (produces natural Indian-language MP3 voice notes)
    try:
        asyncio.run(_edge_save_mp3(text, voice, mp3_path, rate=rate))
        if mp3_path.exists() and mp3_path.stat().st_size > 500:
            return {
                "filename": mp3_path.name,
                "url": f"/api/audio/{mp3_path.name}",
                "voice": voice,
                "engine": "edge-tts",
                "cached": False,
            }
    except Exception as exc:
        edge_err = str(exc)
        if mp3_path.exists():
            mp3_path.unlink(missing_ok=True)
    else:
        edge_err = "Empty audio returned"

    # Offline fallback via pyttsx3 (WAV)
    wav_path = AUDIO_CACHE_DIR / f"vn_{lang}_{gender}_{key}.wav"
    if wav_path.exists() and wav_path.stat().st_size > 500:
        return {
            "filename": wav_path.name,
            "url": f"/api/audio/{wav_path.name}",
            "voice": "system-offline",
            "engine": "pyttsx3",
            "cached": True,
        }

    try:
        import pyttsx3

        engine = pyttsx3.init()
        engine.save_to_file(text, str(wav_path))
        engine.runAndWait()
        if wav_path.exists() and wav_path.stat().st_size > 500:
            return {
                "filename": wav_path.name,
                "url": f"/api/audio/{wav_path.name}",
                "voice": "system-offline",
                "engine": "pyttsx3",
                "cached": False,
                "warning": f"Offline fallback used (edge-tts unavailable: {edge_err})",
            }
    except Exception as py_exc:
        raise RuntimeError(f"Voice generation failed. edge-tts: {edge_err}; pyttsx3: {py_exc}")

    raise RuntimeError(f"Voice generation failed: {edge_err}")


def _get_whisper_model():
    global _whisper_model
    with _whisper_lock:
        if _whisper_model is None:
            import whisper

            _whisper_model = whisper.load_model("tiny")
    return _whisper_model


def transcribe_voice_input(audio_path: str | Path, lang: str = "auto") -> str:
    """Convert uploaded/recorded voice note via ffmpeg to 16kHz wav and transcribe with Whisper."""
    src = Path(audio_path).resolve()
    if not src.exists():
        raise FileNotFoundError(f"Audio file not found: {src}")

    wav_tmp = src.with_suffix(".converted.wav")
    try:
        proc = subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-i",
                str(src),
                "-ar",
                "16000",
                "-ac",
                "1",
                "-f",
                "wav",
                str(wav_tmp),
            ],
            capture_output=True,
            text=True,
            timeout=30,
        )
        if proc.returncode != 0:
            raise RuntimeError(f"ffmpeg conversion failed: {proc.stderr[-300:]}")

        model = _get_whisper_model()
        wlang = WHISPER_LANG_MAP.get(lang)
        kwargs = {"fp16": False}
        if wlang:
            kwargs["language"] = wlang
        result = model.transcribe(str(wav_tmp), **kwargs)
        return (result.get("text") or "").strip()
    finally:
        if wav_tmp.exists():
            wav_tmp.unlink(missing_ok=True)
