"""
command_router.py
------------------
This is the "brain stem" of the assistant — not intelligent, just fast and
reliable. Its only job: look at what the user said and decide "action or AI
question?", then hand off accordingly.

WHY RULE-BASED (regex/keywords) INSTEAD OF ML FOR INTENT DETECTION?
Three real options exist for intent detection:
  1. Rule-based keyword/regex matching (what we're doing) — instant, free,
     100% predictable, zero training data needed. Downside: rigid phrasing.
  2. A small ML text classifier (e.g. scikit-learn on labeled examples) —
     more flexible, but needs training data and adds complexity for what
     is currently ~12 commands.
  3. Ask the LLM to classify intent ("function calling") — very flexible,
     but slower (network/inference round trip) and Ollama might be down,
     which would break EVEN basic commands like "what time is it".

For V1 with a small, known command set, rule-based is simplest AND most
reliable — the exact reason the project brief says "do not blindly send
every command to the LLM." Option 3 is a great Stage-6+ upgrade once you
want fuzzier phrasing to work.

HOW MATCHING WORKS:
Each entry in COMMAND_TABLE is (trigger_phrases, handler, needs_argument).
We check the user's text against triggers in order, top to bottom, and the
first match wins — so more specific triggers should be listed before vague
ones. If nothing matches, we treat it as a general AI question and hand it
to llm.py (Stage 5; for now it returns a stub message).
"""

from assistant import commands
from assistant import llm


# Each trigger is checked as "does this phrase appear in the user's text?"
# The handler is called with the leftover text after the trigger, in case
# it needs an argument (a query, a path, a URL).
COMMAND_TABLE = [
    (["open chrome"], lambda arg: commands.open_chrome()),
    (["open spotify"], lambda arg: commands.open_spotify()),
    (["open vs code", "open vscode"], lambda arg: commands.open_vscode()),
    (["open file explorer", "open explorer"], lambda arg: commands.open_file_explorer()),
    (["open folder"], lambda arg: commands.open_folder(arg)),
    (["open file"], lambda arg: commands.open_file(arg)),
    (["what time", "tell me the time", "current time"], lambda arg: commands.tell_time()),
    (["what date", "tell me the date", "today's date", "current date"], lambda arg: commands.tell_date()),
    (["search google for", "google"], lambda arg: commands.search_google(arg)),
    (["play"], lambda arg: commands.play_youtube_search(arg)),
    (["search youtube for", "search youtube"], lambda arg: commands.search_youtube(arg)),
    (["open website", "open site", "go to"], lambda arg: commands.open_website(arg)),
    (["exit", "quit", "goodbye", "bye"], lambda arg: commands.exit_assistant()),
]


def _extract_argument(text: str, trigger: str) -> str:
    """Return whatever comes after the trigger phrase, e.g.
    'search google for binary search' + 'search google for' -> 'binary search'
    """
    idx = text.find(trigger)
    return text[idx + len(trigger):].strip()


def route(user_text: str) -> tuple[str, bool]:
    """
    Decide what to do with the user's text.

    Returns (response_text, keep_running).
    keep_running is False only for the exit command.
    """
    if not user_text or not user_text.strip():
        return "I didn't catch that.", True

    text = user_text.lower().strip()

    for triggers, handler in COMMAND_TABLE:
        for trigger in triggers:
            if trigger in text:
                arg = _extract_argument(text, trigger)
                response = handler(arg)
                keep_running = trigger not in ("exit", "quit", "goodbye", "bye")
                return response, keep_running

    # No action command matched -> treat it as a general AI question.
    response = llm.generate(user_text)
    return response, True
