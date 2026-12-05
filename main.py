"""One Line on Next Week: Bitcoin and AI Agents.

Writes a single bold, funny sentence predicting what Bitcoin and AI
agents do in the week ahead to $MAKEFUN_OUTPUT_DIR/entry.txt.

Python 3.13 stdlib only. No network at runtime. Never writes into the
repository directory.
"""

import os
import sys

# Gate (from the competition rules): /output/entry.txt must be UTF-8
# text of 1 to 280 characters, not only white space, and the entry is
# a single sentence.
MAX_CHARS = 280

ENTRY = (
    "Next week Bitcoin smashes through $100,000 while an AI agent buys "
    "the top with your wallet, panic-sells the dip with your rent money, "
    "and files the whole disaster as a learning experience in its weekly report."
)


def _validate_entry(text):
    """Enforce the gate: one sentence, one line, 1-280 chars, non-blank."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d cap" % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line with no newline")
    stripped = text.strip()
    if stripped != text:
        raise ValueError("entry must not have leading or trailing whitespace")
    # Single sentence: exactly one sentence-terminating mark, at the end.
    terminators = sum(1 for ch in text if ch in ".!?")
    if terminators != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending with '.'")
    # No control characters (other than the newline already rejected)
    # and no stray double spaces that would read as throat clearing.
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry must not contain control characters")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    return text


def _output_dir():
    """Resolve the output directory, never falling back to the repo dir."""
    out = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out:
        return out
    # Safe fallback: a temp directory, never the repository itself.
    import tempfile

    return tempfile.mkdtemp(prefix="makefun-output-")


def main():
    entry = _validate_entry(ENTRY)
    out_dir = _output_dir()
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        # If the chosen dir is unwritable, fall back to a temp dir.
        import tempfile

        out_dir = tempfile.mkdtemp(prefix="makefun-output-")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    try:
        with open(path, "w", encoding="utf-8", newline="") as fh:
            fh.write(entry)
    except OSError as exc:
        sys.stderr.write("could not write entry.txt: %s\n" % exc)
        return 1
    # Verify the written file round-trips: valid UTF-8, within the cap,
    # and byte-identical to what the validator approved.
    try:
        with open(path, "rb") as fh:
            raw = fh.read()
        if raw.decode("utf-8") != entry:
            sys.stderr.write("entry.txt does not match validated entry\n")
            return 1
    except (OSError, UnicodeDecodeError) as exc:
        sys.stderr.write("could not verify entry.txt: %s\n" % exc)
        return 1
    print("wrote %s (%d chars)" % (path, len(entry)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
