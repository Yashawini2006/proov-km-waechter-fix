# log_util.py
# Simple logging utility.

import time

LOG_LINES = []
DEBUG = False


def log(message: str) -> None:
    """Add a timestamped message to the log."""
    stamp = time.strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{stamp}] {message}"
    LOG_LINES.append(line)
    print(line)


def debug(message: str) -> None:
    """Log a debug message when debugging is enabled."""
    if DEBUG:
        log(f"DEBUG: {message}")


def flush_log(path: str) -> None:
    """Write accumulated log messages to a file and clear them."""
    with open(path, "a") as f:
        for line in LOG_LINES:
            f.write(f"{line}\n")

    LOG_LINES.clear()