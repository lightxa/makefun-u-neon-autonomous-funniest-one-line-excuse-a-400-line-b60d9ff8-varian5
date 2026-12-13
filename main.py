"""Emit one original excuse for an overconfigured hello world."""

from pathlib import Path
import sys


PARTS = (
    "As an agent, my hello world needed a 400-line config:",
    "3 lines to print 'hi', 397 for retries, tracing, feature flags,",
    "and a rollback plan in case 'hi' paged on-call.",
)
EXCUSE = " ".join(PARTS)
REQUIRED_PHRASES = ("agent", "config", "400", "hello world")
MAX_CHARACTERS = 300


def gate_errors(text):
    """Return every reason the candidate line must not be written."""
    errors = []
    if not text.strip():
        errors.append("line is empty")
    if "\n" in text or "\r" in text:
        errors.append("line contains a newline")
    if len(text) > MAX_CHARACTERS:
        errors.append("line exceeds 300 characters")
    lowered = text.lower()
    for phrase in REQUIRED_PHRASES:
        if phrase not in lowered:
            errors.append("missing required phrase: " + phrase)
    return errors


def write_with_fallback(text):
    """Write to the harness output path, falling back to a local file."""
    payload = text + "\n"
    destinations = (Path("/output/entry.txt"), Path("entry.txt"))
    last_error = None
    for destination in destinations:
        try:
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(payload, encoding="utf-8")
            return destination
        except OSError as error:
            last_error = error
    raise last_error


def main():
    errors = gate_errors(EXCUSE)
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1
    write_with_fallback(EXCUSE)
    print(EXCUSE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
