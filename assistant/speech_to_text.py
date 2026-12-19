"""
speech_to_text.py
------------------
Capture speech from the microphone and convert it to text using the
Google Web Speech API via SpeechRecognition.

This is intentionally isolated behind a single function so the rest of the
project can treat voice input the same as keyboard input.
"""

from __future__ import annotations

import config

try:
    import speech_recognition as sr
except ImportError as exc:  # pragma: no cover - import is environment-specific
    raise RuntimeError(
        "SpeechRecognition is not installed. Run: pip install SpeechRecognition PyAudio"
    ) from exc


def listen() -> str:
    """Listen through the microphone and return recognized text.

    Returns an empty string when recognition fails or nothing is heard.
    This lets the higher-level CLI keep working with a clean fallback path.
    """
    recognizer = sr.Recognizer()
    microphone = sr.Microphone()

    try:
        with microphone as source:
            recognizer.adjust_for_ambient_noise(
                source,
                duration=config.AMBIENT_NOISE_DURATION,
            )
            audio = recognizer.listen(
                source,
                timeout=config.LISTEN_TIMEOUT,
                phrase_time_limit=config.LISTEN_TIMEOUT,
            )
    except sr.WaitTimeoutError:
        return ""
    except OSError as exc:
        return f"Microphone error: {exc}"

    try:
        result = recognizer.recognize_google(
            audio,
            language=config.RECOGNITION_LANGUAGE,
        )
        return result
    except sr.UnknownValueError:
        return ""
    except sr.RequestError as exc:
        return f"Speech recognition unavailable: {exc}"
