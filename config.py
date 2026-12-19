"""
config.py
---------
Every value you might want to tweak lives here, not scattered across files.

Why this matters: imagine OLLAMA_MODEL was hardcoded inside llm.py, AND inside
a debug print in main.py, AND inside a test script. To change models you'd
hunt through three files. One source of truth = one place to change it.
"""

# --- Identity ---
ASSISTANT_NAME = "IDIOT"
ASSISTANT_FULL_NAME = "Intelligence-Driven Integrated Operations & Task System"

# --- Apps & browser (used from Stage 2) ---
DEFAULT_BROWSER = "chrome"        # informational for now; used by commands.py

# --- Ollama (used from Stage 5) ---
OLLAMA_MODEL = "llama3.2"         # change to whatever small model you've pulled
OLLAMA_HOST = "http://localhost:11434"
OLLAMA_TIMEOUT = 15                # seconds to wait before giving up on Ollama

# --- Speech (used from Stage 3 / 4) ---
INPUT_MODE = "voice"              # "text" or "voice"; voice is enabled but stops after one failed listen
AMBIENT_NOISE_DURATION = 2.0      # seconds to calibrate mic for ambient noise
LISTEN_TIMEOUT = 12               # seconds to wait for speech before timing out
RECOGNITION_LANGUAGE = "en-IN"   # language for Google SpeechRecognition
TTS_RATE = 160                    # slower, more natural speaking speed for TTS
TTS_VOLUME = 1.0
TTS_VOICE_INDEX = 1              # 1 = Microsoft Zira Desktop (female voice) on this machine

# --- Misc ---
SUBPROCESS_TIMEOUT = 3            # seconds, generic timeout for launching apps
