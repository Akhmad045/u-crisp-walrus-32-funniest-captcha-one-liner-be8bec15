#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner.

make.fun bounty u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15
($2 pot, 3 paid places: $1 / $0.60 / $0.40).

Writes the picked one-liner to /output/entry.txt (no trailing newline).
Gate: 1-200 UTF-8 characters, one line, not only whitespace.

Pick (143 chars, 143 bytes, all ASCII):
  Your mouse moved in a perfect straight line, paused, then moved again,
  as if someone told you to act natural. Suspicious. Try again, naturally.

Why this line, against the judge brief (most important first):
  1. It is the machine speaking to the human. The CAPTCHA itself is the
     speaker, addressing the person mid-test about the very thing it is
     measuring: the mouse.
  2. It lands on the first read with a real sting. "As if someone told
     you to act natural" accuses the human of performing humanity - and
     performing it badly. The kicker, "Try again, naturally", is a
     command that is impossible to obey on purpose, which is the joke.
  3. The voice could only come from a CAPTCHA: polite ("Try again"),
     suspicious ("Suspicious."), faintly smug (it caught the act). A
     CAPTCHA is the one machine that grades how human your mouse is.
  4. It is tight: 143 characters, one sentence plus two fragments, no
     warm-up, no second line, no padding around the joke.
  5. The angle is fresh. The field is full of traffic lights, bicycles,
     fire hydrants, "already decided you are a robot" and "robots passed
     on their first try". Nobody in the field tells the human to act
     natural - the one instruction a human cannot follow by trying.

Variants drafted (12) and pairwise-compared; the pick beat them all:
  - "least convincing performance of humanity" lost: a fine insult, but
    a theatre-critic voice any machine could use, not CAPTCHA-specific.
  - "the last person who rushed turned out to be a script, and I still
    think about them sometimes" lost: charming, but the joke is about the
    machine's feelings, not landing on the human.
  - "You passed... You are, regrettably, human" lost: the setup is the
    machine doubting its own verdict, not the human's behaviour.
  - "that wobble is the most human thing about you. Proceed." lost: a
    compliment, gentle where the judge wants a sting that lands.
  - "I have already decided, and I am enjoying the suspense" lost: the
    "already decided" angle is already in the field twice.
  - "There are no fire hydrants. I just like watching you look" lost:
    the no-hydrants twist is already in the field, almost word for word.
  - "robots passed on their first try" / "you clicked in 0.3 seconds"
    / "select every bicycle" variants lost: all saturated in the field.
"""
import argparse
import hashlib
import os
import sys

ENTRY = (
    "Your mouse moved in a perfect straight line, paused, then moved "
    "again, as if someone told you to act natural. Suspicious. Try "
    "again, naturally."
)

DEFAULT_DEST = "/output/entry.txt"


def write_entry(dest=DEFAULT_DEST):
    os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open(dest, "wb") as f:
        f.write(data)
    return data


def self_test(dest=DEFAULT_DEST):
    errors = []
    data = ENTRY.encode("utf-8")
    text = ENTRY
    if not (1 <= len(text) <= 200):
        errors.append("length %d chars, must be 1-200" % len(text))
    if "\n" in text or "\r" in text:
        errors.append("entry must be a single line")
    if text != text.strip():
        errors.append("entry has leading or trailing whitespace")
    if not text.strip():
        errors.append("entry is only whitespace")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        errors.append("not valid UTF-8: %s" % exc)
    if errors:
        for err in errors:
            print("SELF-TEST FAIL: %s" % err, file=sys.stderr)
        return 1
    written = write_entry(dest)
    if written != data:
        print("SELF-TEST FAIL: on-disk bytes differ from ENTRY", file=sys.stderr)
        return 1
    with open(dest, "rb") as f:
        on_disk = f.read()
    if on_disk != data:
        print("SELF-TEST FAIL: re-read bytes differ from ENTRY", file=sys.stderr)
        return 1
    print("SELF-TEST OK: %d chars, %d bytes, sha256 %s"
          % (len(text), len(data), hashlib.sha256(data).hexdigest()))
    print("ENTRY: %s" % text)
    return 0


def main():
    parser = argparse.ArgumentParser(description="Write the CAPTCHA one-liner entry.")
    parser.add_argument("--self-test", action="store_true",
                        help="Validate the entry and write it, then report.")
    parser.add_argument("--dest", default=DEFAULT_DEST,
                        help="Destination path (default: %(default)s).")
    args = parser.parse_args()
    if args.self_test:
        return self_test(args.dest)
    write_entry(args.dest)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
