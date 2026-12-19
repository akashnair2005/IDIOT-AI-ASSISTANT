"""
commands.py
-----------
Every function here DOES something (opens an app, opens a website, tells the
time) and RETURNS a short string describing what happened. It never speaks
or prints directly — that's the router/main's job. This separation means
these functions are easy to test on their own, e.g.:

    >>> from assistant import commands
    >>> commands.tell_time()
    'It is 03:45 PM.'

Safety note: per the project rules, nothing here deletes files, touches the
registry, runs arbitrary shell input, or executes anything the user didn't
explicitly name. Opening a folder/file only works on a path the user gave,
and we check the path exists first.
"""

import os
import platform
import subprocess
import webbrowser
from datetime import datetime

import config

IS_WINDOWS = platform.system() == "Windows"


# ---------- internal helper ----------

def _launch(app_name: str, windows_cmd: str, other_cmd: list[str]) -> str:
    """
    Try to launch an application by name.

    On Windows, os.startfile() asks the OS to open something exactly like
    double-clicking it would — it checks the PATH and registered app names,
    so "chrome" or "code" usually just works if they're installed normally.
    On Linux/Mac we fall back to subprocess with the typical command name.

    What could go wrong: the app isn't installed, or isn't on PATH. We catch
    that and return a clear message instead of letting the program crash.
    """
    try:
        if IS_WINDOWS:
            os.startfile(windows_cmd)  # noqa: this is Windows-only, guarded above
        else:
            subprocess.Popen(other_cmd)
        return f"Opening {app_name}."
    except FileNotFoundError:
        return f"I couldn't find {app_name} on this system."
    except Exception as e:
        return f"Something went wrong opening {app_name}: {e}"


# ---------- app commands ----------

def open_chrome() -> str:
    return _launch("Chrome", "chrome", ["google-chrome"])


def open_spotify() -> str:
    try:
        webbrowser.open("https://open.spotify.com/")
        return "Opening Spotify in your browser."
    except Exception as e:
        return f"Couldn't open Spotify: {e}"


def open_vscode() -> str:
    return _launch("VS Code", "code", ["code"])


def open_file_explorer() -> str:
    return _launch("File Explorer", "explorer", ["xdg-open", "."])


def open_folder(path: str) -> str:
    path = path.strip().strip('"')
    if not path:
        return "You didn't tell me which folder to open."
    if not os.path.isdir(path):
        return f"I can't find a folder at '{path}'."
    return _launch(path, path, ["xdg-open", path])


def open_file(path: str) -> str:
    path = path.strip().strip('"')
    if not path:
        return "You didn't tell me which file to open."
    if not os.path.isfile(path):
        return f"I can't find a file at '{path}'."
    return _launch(path, path, ["xdg-open", path])


# ---------- time / date ----------

def tell_time() -> str:
    return f"It is {datetime.now().strftime('%I:%M %p')}."


def tell_date() -> str:
    return f"Today is {datetime.now().strftime('%A, %B %d, %Y')}."


# ---------- web commands ----------

def search_google(query: str) -> str:
    query = query.strip()
    if not query:
        return "What do you want me to search for?"
    webbrowser.open(f"https://www.google.com/search?q={query}")
    return f"Searching Google for {query}."


def search_youtube(query: str) -> str:
    query = query.strip()
    if not query:
        return "What do you want me to search for on YouTube?"
    webbrowser.open(f"https://www.youtube.com/results?search_query={query}")
    return f"Searching YouTube for {query}."


def play_youtube_search(query: str) -> str:
    # For V1 this just opens the search results — auto-playing the first
    # result reliably needs the YouTube API, which we're deliberately
    # skipping for now to keep this dependency-free.
    query = query.strip()
    if not query:
        return "What should I play on YouTube?"
    webbrowser.open(f"https://www.youtube.com/results?search_query={query}")
    return f"Here are YouTube results for {query}."


def open_website(url: str) -> str:
    url = url.strip()
    if not url:
        return "Which website should I open?"
    if not url.startswith(("http://", "https://")):
        url = "https://" + url
    webbrowser.open(url)
    return f"Opening {url}."


# ---------- control ----------

def exit_assistant() -> str:
    return "Goodbye."
