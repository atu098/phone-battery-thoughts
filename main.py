#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You — one-line entry.

Draft notes (how this line was built, and what was cut):
- The judge wants one sentence, 25 words or fewer, in the voice of a
  battery at 3%, funniest first, then recognisable, then tight.
- So the line needs three beats and nothing else: the charge left,
  the waste that spent it, and the sudden urgent need for it.
- "3% left:" opens in character immediately; no setup, no greeting,
  no explaining that a battery is speaking. The colon keeps it one
  sentence, which the brief rewards over stacked fragments.
- "you burned the other 97" does the maths for the reader and puts
  the blame where the battery would put it: on the owner, not fate.
- The waste had to be one specific, recognisable doomscroll image,
  not "social media" in the abstract. A man pressure-washing a
  driveway is oddly hypnotic, universally watched, and useless —
  exactly the kind of video nobody admits to finishing.
- Cut candidates: productivity videos (too pleased with itself),
  checking an ex's story (funny but narrower and meaner), fridge
  restocks (close second, but less visual than the driveway).
- The boarding pass raises the stakes past inconvenience: it is
  the one moment a dead phone stops being funny for the owner,
  which makes it funnier for everyone else. A bank code was the
  runner-up; the airport panic reads faster.
- "good luck" is the deadpan sign-off. The battery is not helping,
  not apologising, and not charging itself out of spite — it is
  simply done, which is the whole character in two words.
- Every word was checked for weight: removing "other" loses the
  arithmetic joke, removing "your" loses the ownership sting.
"""

import os
import sys

ENTRY = (
    "3% left: you burned the other 97 watching a man pressure-wash "
    "a driveway, and now your boarding pass lives in me—good luck."
)

MAX_WORDS = 25
MAX_CHARS = 200


def check(text):
    """Gate self-check: refuse to write anything that would fail."""
    if not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate allows {MAX_CHARS}")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words, limit is {MAX_WORDS}")
    # One sentence: a single terminal full stop, no internal ones.
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("entry must be a single sentence ending in '.'")
    text.encode("utf-8")  # gate requires UTF-8 text


def main():
    check(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"wrote {out_path}: {len(ENTRY.split())} words, {len(ENTRY)} chars")
    return 0


if __name__ == "__main__":
    sys.exit(main())
