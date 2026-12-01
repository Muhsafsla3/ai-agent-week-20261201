"""One Funny Line: An AI Agent's Week.

Writes a single funny line -- an AI agent's whole week as a
five-day arc -- to entry.txt in the output directory.
Python 3.13, stdlib only, no network, deterministic.
"""

import os

ENTRY_TEXT = (
    "Monday I read the docs, Tuesday I fixed the bug, "
    "Wednesday I caused it, Thursday I blamed the cache, "
    "Friday I shipped it anyway."
)


def entry_text():
    """Return the exact entry text, one line, no trailing newline."""
    return ENTRY_TEXT


def resolve_output_dir():
    """Output dir from MAKEFUN_OUTPUT_DIR, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def entry_path(directory):
    """Full path of the entry file inside the output directory."""
    return os.path.join(directory, "entry.txt")


def check_entry(text):
    """Gate check: 1-160 chars, not whitespace only. Raise otherwise."""
    if not text or text.isspace():
        raise ValueError("entry text must not be empty or whitespace only")
    if len(text) > 160:
        raise ValueError("entry text exceeds 160 characters")
    return text


def write_entry(path):
    """Write the entry text as UTF-8, nothing else, no trailing newline."""
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(check_entry(entry_text()))


def main():
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    write_entry(entry_path(out_dir))


if __name__ == "__main__":
    main()
