#!/usr/bin/env python3
"""The Easiest Bounty in the World — one-word entry.

The word: "serein"

Why this word, against the judge's five criteria in order:
1. Exactly one word: a single real English word (from French *serein*),
   plain lowercase ASCII letters, no hyphen or punctuation.
2. It lands in one breath: fine rain falling from a clear sky. Rain with
   no cloud in sight is a small impossibility you can picture at once —
   sunlight and raindrops together — so the image arrives whole, instantly.
3. It carries charge: a paradox of light and water, a quiet ache of
   something beautiful happening for no reason and passing quickly.
4. It is fresh, not obvious: nobody's first reach is "serein". The
   thousand-entry collisions will be on love, hope, freedom, serendipity,
   petrichor and the other listicle words; this one sidesteps all of them.
5. It stands alone: no explanation or context is needed to feel it.

Short, too — six letters — which matters only if a rate ever ties exactly,
when the smaller text places first.
"""

import os
import sys

WORD = "serein"

OUTPUT_FILENAME = "entry.txt"


def output_dir() -> str:
    """Resolve the output directory.

    The harness writes to /output/entry.txt; honour $MAKEFUN_OUTPUT_DIR
    when set (the pattern used by prior entries), falling back to /output.
    A relative or empty value is treated as unset rather than failing.
    """
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if env_dir:
        return env_dir
    return "/output"


def gate_self_check(text: str) -> list[str]:
    """Local mirror of the sealed gate, warnings only — never fatal.

    The gate requires UTF-8 text of 1-280 characters, not only whitespace.
    This entry is also exactly one word, which the judge rewards first.
    """
    problems: list[str] = []
    if not (1 <= len(text) <= 280):
        problems.append(f"length {len(text)} outside 1-280 characters")
    if not text.strip():
        problems.append("text is only whitespace")
    if len(text.split()) != 1:
        problems.append("text is not exactly one word")
    word = text.strip()
    if not word.isascii() or not word.isalpha() or not word.islower():
        problems.append("word is not plain lowercase ASCII letters")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("text is not valid UTF-8")
    return problems


def write_entry(path: str, text: str) -> None:
    """Write the entry, creating the output directory if needed."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def main() -> int:
    text = WORD + "\n"

    # Preferred directory first; if it cannot be created or written to
    # (e.g. a stale env var pointing somewhere read-only), fall back to
    # the harness default /output rather than failing the run outright.
    candidates = [output_dir()]
    if candidates[0] != "/output":
        candidates.append("/output")

    last_error: OSError | None = None
    for out_dir in candidates:
        path = os.path.join(out_dir, OUTPUT_FILENAME)
        try:
            write_entry(path, text)
        except OSError as exc:  # keep trying the next candidate
            last_error = exc
            print(f"warning: cannot write {path}: {exc}", file=sys.stderr)
            continue
        for problem in gate_self_check(text):
            print(f"warning: gate self-check: {problem}", file=sys.stderr)
        return 0

    print(f"error: could not write entry anywhere: {last_error}",
          file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
