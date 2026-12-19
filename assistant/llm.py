"""Ollama-backed text generation for the assistant."""

from __future__ import annotations

import config

try:
    import ollama
except ImportError:  # pragma: no cover - environment-specific
    ollama = None


def _clean_response(raw_text: str) -> str:
    """Normalize Ollama output for spoken responses."""
    cleaned = (raw_text or "").strip()
    if not cleaned:
        return "I didn't get a response back from the model."

    cleaned = cleaned.replace("```", "")
    cleaned = cleaned.replace("\n\n", " ")
    return cleaned.strip()


def _extract_message_content(response) -> str:
    """Handle both older and newer Ollama response formats."""
    if response is None:
        return ""

    if isinstance(response, dict):
        message = response.get("message") or {}
        if isinstance(message, dict):
            content = message.get("content", "")
            if content:
                return str(content)
        content = response.get("content", "")
        if content:
            return str(content)
        return ""

    if hasattr(response, "message"):
        message = getattr(response, "message")
        if message is not None:
            content = getattr(message, "content", "")
            if content:
                return str(content)

    content = getattr(response, "content", "")
    if content:
        return str(content)

    return str(response)


def generate(prompt: str) -> str:
    """Send a prompt to the configured local Ollama model and return the text."""
    if not prompt or not prompt.strip():
        return "No prompt was provided."

    if ollama is None:
        return (
            "Ollama is not installed in this environment. "
            "Run: pip install ollama"
        )

    try:
        client = ollama.Client(host=config.OLLAMA_HOST, timeout=config.OLLAMA_TIMEOUT)
        response = client.chat(
            model=config.OLLAMA_MODEL,
            messages=[{"role": "user", "content": prompt.strip()}],
            stream=False,
        )
        content = _extract_message_content(response)
        return _clean_response(content)
    except ConnectionError as exc:
        return (
            "Ollama isn't running. Start it with 'ollama serve' "
            "and make sure the model is available."
        )
    except Exception as exc:  # pragma: no cover - runtime server/model issues
        error_text = str(exc).lower()
        if "model" in error_text or "not found" in error_text:
            return (
                f"The model '{config.OLLAMA_MODEL}' is not available. "
                f"Run: ollama pull {config.OLLAMA_MODEL}"
            )
        if "connect" in error_text or "refused" in error_text or "unreachable" in error_text:
            return "Ollama server is unavailable or not running."
        return f"Ollama error: {exc}"
