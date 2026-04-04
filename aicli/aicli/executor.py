import readline
import subprocess
import sys


def editable_prompt(prefill: str) -> str:
    def hook():
        readline.insert_text(prefill)
        readline.redisplay()

    readline.set_startup_hook(hook)
    try:
        return input("> ").strip()
    finally:
        readline.set_startup_hook()


def execute(command: str) -> int:
    if not command:
        print("Empty command, skipping.")
        return 1
    result = subprocess.run(command, shell=True)
    return result.returncode
