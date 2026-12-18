#!/usr/bin/env python3
"""Deny Everything: The Cat on the Keyboard.

One picture, close-up comedy: a tabby cat sitting squarely on a
computer keyboard, caught in the act, wide innocent eyes denying
everything while one paw stays planted on the keys and the monitor
behind glows with the gibberish it just typed. entry.jpg was
generated whole with Nano Banana 3 on 2026-12-18 and viewed
before entry: the face carries the gag at thumbnail size and the
screen shows only nonsense squiggles, no readable words.
Hand-written wrapper 2026-12-18.
Wide eyes plus a planted paw is denial in one frame.
"""
import os
import shutil
from pathlib import Path


def picture_path():
    path = Path(__file__).resolve().parent / "entry.jpg"
    head = path.read_bytes()[:2]
    assert head == b"\xff\xd8", "JPEG magic bytes"
    assert path.stat().st_size > 100000, "full-size picture"
    return path


def main():
    source = picture_path()
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination / "entry.jpg")
    print("cat-keyboard entry.jpg written:", source.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
