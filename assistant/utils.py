"""
utils.py
--------
Small helpers shared across the assistant.

The `respond()` function is the *single output point* for the entire
assistant. Every time the assistant "says" something, it goes through here.

Why centralize output? Because now (Stage 3) we can change it once to add
TTS, and *every* message automatically gets spoken — without touching
commands.py, main.py, or anywhere else. This is the "single responsibility
principle" in action: one function owns "how does the assistant speak?"
"""

import config
from assistant import speech_to_text
from assistant import text_to_speech


def get_input() -> str:
    """Get input from either the keyboard or the microphone based on config."""
    if config.INPUT_MODE == "voice":
        user_input = speech_to_text.listen()
        if user_input:
            print(f"You (voice): {user_input}")
        return user_input

    try:
        return input("You: ")
    except (EOFError, KeyboardInterrupt):
        return ""


def respond(text: str) -> None:
    """Print and speak the assistant's reply."""
    # Print so the user sees it (useful for debugging, or if they look at the console)
    print(f"{config.ASSISTANT_NAME}: {text}")

    # Speak so the user hears it
    text_to_speech.speak(text)