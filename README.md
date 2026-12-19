# I.D.I.O.T.
**Intelligence-Driven Integrated Operations & Task System**

A local, JARVIS-inspired desktop assistant built incrementally. No paid APIs —
system commands run locally, and conversational AI (when connected) runs
through [Ollama](https://ollama.com) on your machine.

## Status: Stage 2 of 8 — text-based command routing

Voice input/output and Ollama aren't wired in yet. Right now you type
commands and get printed responses, so the command logic can be tested
without also debugging audio.

## Run it

```bash
python main.py
```

Try:
```
open chrome
what time is it
search google for binary search
play sliding window leetcode
explain recursion   <- currently returns a stub message (Ollama comes in Stage 5)
exit
```

## Project structure

```
IDIOT/
├── main.py                 # entry point / main loop
├── config.py                # all tunable settings
├── requirements.txt
├── assistant/
│   ├── command_router.py    # decides: action command, or AI question?
│   ├── commands.py          # the actual actions (open apps, search, etc.)
│   ├── llm.py                # Ollama integration (stub until Stage 5)
│   ├── text_to_speech.py     # stub until Stage 3
│   ├── speech_to_text.py     # stub until Stage 4
│   └── utils.py               # shared helpers (respond())
└── data/
    └── memory.json            # reserved for future conversation memory
```

## Roadmap

- [x] Stage 1 — project structure
- [x] Stage 2 — text-based commands
- [ ] Stage 3 — text-to-speech (pyttsx3)
- [ ] Stage 4 — speech-to-text (SpeechRecognition + microphone)
- [ ] Stage 5 — Ollama integration
- [ ] Stage 6 — connect the full voice pipeline
- [ ] Stage 7 — error handling hardening
- [ ] Stage 8 — cleanup, docs, wake-word (optional V1.5)
