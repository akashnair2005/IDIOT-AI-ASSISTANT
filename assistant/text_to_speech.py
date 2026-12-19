"""
text_to_speech.py
------------------
Speak text out loud using the most reliable Windows-native option available.

This module exposes a stable `speak(text)` interface so the rest of the app
never cares which backend is being used behind the scenes.

Priority order:
  1. Windows SAPI (native Windows voice engine; best for this project)
  2. pyttsx3 fallback (works on other platforms)

This keeps the project architecture unchanged while improving reliability on
Windows machines with installed voices like Microsoft Zira Desktop.
"""

from __future__ import annotations

import config


def _speak_with_sapi(text: str, voice_index: int) -> bool:
    """Try to speak via Windows SAPI. Returns True if successful."""
    try:
        import win32com.client

        speaker = win32com.client.Dispatch("SAPI.SpVoice")
        voices = speaker.GetVoices()

        if voices and len(voices) > 0:
            safe_index = max(0, min(voice_index, len(voices) - 1))
            speaker.Voice = voices.Item(safe_index)

        # SAPI rate is a small integer from roughly -10 to +10, so map the
        # higher pyttsx3-style rate value into a gentler Windows speech rate.
        sapi_rate = int((config.TTS_RATE - 175) / 15)
        speaker.Rate = max(-10, min(10, sapi_rate))
        speaker.Volume = int(config.TTS_VOLUME * 100)
        speaker.Speak(text)
        return True
    except Exception:
        return False


def _speak_with_pyttsx3(text: str, voice_index: int) -> None:
    """Fallback for non-Windows systems or if SAPI is unavailable."""
    import pyttsx3

    engine = pyttsx3.init()
    voices = engine.getProperty("voices")
    if voices:
        safe_index = max(0, min(voice_index, len(voices) - 1))
        engine.setProperty("voice", voices[safe_index].id)

    engine.setProperty("rate", config.TTS_RATE)
    engine.setProperty("volume", config.TTS_VOLUME)
    engine.say(text)
    engine.runAndWait()


def speak(text: str) -> None:
    """
    Speak text out loud.

    The function is intentionally simple: all the complexity is hidden here.
    This keeps the rest of the assistant logic unaware of the TTS backend.
    """
    if not text or not text.strip():
        return

    # Prefer native Windows SAPI because it is the most reliable option on
    # Windows machines with installed voices such as Microsoft Zira Desktop.
    if _speak_with_sapi(text, config.TTS_VOICE_INDEX):
        return

    # Fallback for non-Windows or any SAPI failure.
    _speak_with_pyttsx3(text, config.TTS_VOICE_INDEX)