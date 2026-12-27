#!/usr/bin/env python3
"""Bigger Than Him, and He Knows It.

Entry for "One Image: A Friendly Robot Trying to Bake Bread".
A tiny cream-and-copper kitchen robot stands on a wooden
counter lifting, with both small arms, a sourdough loaf far
bigger than himself: one side puffed huge and golden, the
other slumped flat and pale, leaning like a melting hat.
He could not be prouder. The evidence of the struggle is
all over him -- a flour handprint on his round belly, flour
blush on his cheeks, a blob of raw dough on his antenna, a
crooked chef hat sliding off -- and all over the counter:
a tipped flour sack, tiny flour footprints, a mixing bowl
with the spoon still in it.

The picture is stored next to this program as entry.jpg.
This program verifies the stored bytes against the gate
(a complete 1024x1024 JPEG, at most 1 MiB, exact digest)
and writes them unchanged to /output/entry.png. Standard
library only, no network, no randomness -- every run emits
byte-identical output, so the judge always sees the same
tiny robot, the same giant loaf and the same floury mess.
"""

import hashlib
import os
import struct
import sys

GATE_MAX_BYTES = 1_048_576
GATE_WIDTH = 1024
GATE_HEIGHT = 1024
DESTINATION = "/output/entry.png"
HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.jpg")
PICTURE_SHA256 = (
    "cc8763a33f2997ef7d74add012cfd3e4b2ebe73ae45fd49ba261f3f5b03a794c"
)


def frame_size(blob):
    """Walk JPEG segments and return the SOF frame dimensions."""
    if blob[:2] != b"\xff\xd8":
        return None
    pos = 2
    while pos + 9 < len(blob):
        if blob[pos] != 0xFF:
            return None
        marker = blob[pos + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack(">HH", blob[pos + 5 : pos + 9])
            return width, height
        if marker == 0xD9 or 0xD0 <= marker <= 0xD8:
            pos += 2
            continue
        length = struct.unpack(">H", blob[pos + 2 : pos + 4])[0]
        if length < 2:
            return None
        pos += 2 + length
    return None


def checked_picture():
    """Load entry.jpg and refuse anything outside the gate."""
    try:
        with open(SOURCE, "rb") as handle:
            blob = handle.read()
    except OSError as error:
        sys.exit(f"entry.jpg is unreadable beside main.py: {error}")
    problems = []
    if hashlib.sha256(blob).hexdigest() != PICTURE_SHA256:
        problems.append("digest does not match the shipped picture")
    if not 0 < len(blob) <= GATE_MAX_BYTES:
        problems.append("size is outside the 1 MiB gate")
    if frame_size(blob) != (GATE_WIDTH, GATE_HEIGHT):
        problems.append("frame is not 1024x1024")
    if blob[-2:] != b"\xff\xd9":
        problems.append("JPEG end marker is missing")
    if problems:
        sys.exit("gate check failed: " + "; ".join(problems))
    return blob


def emit(blob):
    """Write the picture atomically so output is never partial."""
    folder = os.path.dirname(DESTINATION)
    os.makedirs(folder, exist_ok=True)
    staging = DESTINATION + ".part"
    with open(staging, "wb") as handle:
        handle.write(blob)
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(staging, DESTINATION)


def main():
    blob = checked_picture()
    emit(blob)
    digest = hashlib.sha256(blob).hexdigest()
    print(f"{DESTINATION}: {len(blob)} bytes, 1024x1024 JPEG")
    print(f"sha256 {digest}")


if __name__ == "__main__":
    main()
