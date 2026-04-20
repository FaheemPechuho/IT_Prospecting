"""utils/logger.py — Simple timestamped console logger."""

from datetime import datetime


def log(step: str, message: str) -> None:
    ts = datetime.now().strftime("%H:%M:%S")
    print(f"[{ts}] [{step.upper():12s}] {message}")


def banner(text: str) -> None:
    line = "─" * (len(text) + 4)
    print(f"\n┌{line}┐")
    print(f"│  {text}  │")
    print(f"└{line}┘\n")
