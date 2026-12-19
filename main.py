"""
main.py
-------
The entry point. Deliberately thin: its only job is to run the loop of
"get input -> route it -> respond". All the real logic lives in the
assistant/ package. This is intentional — main.py should stay readable
even as the project grows, because it's the file you (and anyone else)
will look at first to understand the overall flow.

Stage 2: input comes from the keyboard via input().
Stage 4 will swap this for speech_to_text.listen(), and the rest of the
loop won't need to change.
"""

import config
from assistant import command_router
from assistant.utils import get_input, respond


def main() -> None:
    respond("Hello Akash. what is the task?")

    running = True
    while running:
        user_input = get_input()

        if not user_input:
            continue

        response, running = command_router.route(user_input)
        respond(response)


if __name__ == "__main__":
    main()
