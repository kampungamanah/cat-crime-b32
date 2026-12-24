#!/usr/bin/env python3
"""Cat Crime Scene: Wordless Comedy.

Writes one original 1024x1024 picture to /output/entry.png.

The scene: a chubby orange tabby sits bolt upright beside a cracked,
overturned terracotta flowerpot, chin lifted and eyes half-closed in
regal innocence. The evidence says otherwise -- a fan of dark soil and
a sprawled houseplant cover the floor, soil paw prints trail straight
to the cat, one front leg is caked in soil, there is a smudge on its
cheek, and a leaf from the victim plant sits on its head like a hat.
Three blank yellow evidence markers complete the crime scene. There is
no text, lettering, caption or speech bubble anywhere: the contrast
between the proud pose and the obvious mess carries the joke.

The artwork ships beside this file as artwork.png (PNG, 1024x1024,
under the 1 MiB gate). This program validates the bytes and copies
them deterministically to the output path, using only the standard
library.
"""

import os
import struct
import sys
import zlib

MAX_BYTES = 1_048_576  # 1 MiB gate
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def artwork_path():
    """Return the artwork file that sits beside this entrypoint."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "artwork.png")


def validate_png(data):
    """Walk PNG chunks, checking CRCs, and return (width, height)."""
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("artwork is missing the PNG signature")
    offset = len(PNG_SIGNATURE)
    width = height = None
    saw_iend = False
    saw_idat = False
    first_chunk = True
    while offset + 8 <= len(data):
        length = struct.unpack(">I", data[offset:offset + 4])[0]
        chunk_type = data[offset + 4:offset + 8]
        chunk_end = offset + 8 + length
        if chunk_end + 4 > len(data):
            raise ValueError("truncated PNG chunk at offset %d" % offset)
        payload = data[offset + 8:chunk_end]
        stored_crc = struct.unpack(">I", data[chunk_end:chunk_end + 4])[0]
        actual_crc = zlib.crc32(chunk_type + payload) & 0xFFFFFFFF
        if stored_crc != actual_crc:
            raise ValueError("PNG CRC mismatch in chunk %r" % chunk_type)
        if chunk_type == b"IHDR":
            if not first_chunk or width is not None:
                raise ValueError("PNG IHDR must be the first, only header")
            if length != 13:
                raise ValueError("PNG IHDR chunk must be 13 bytes")
            width, height = struct.unpack(">II", payload[:8])
            if width == 0 or height == 0:
                raise ValueError("PNG dimensions must be non-zero")
        elif chunk_type == b"IDAT":
            saw_idat = True
        elif chunk_type == b"IEND":
            saw_iend = True
            offset = chunk_end + 4
            break
        first_chunk = False
        offset = chunk_end + 4
    if not saw_iend:
        raise ValueError("PNG is missing its IEND chunk")
    if offset != len(data):
        raise ValueError("trailing bytes after PNG IEND chunk")
    if width is None:
        raise ValueError("PNG is missing its IHDR chunk")
    if not saw_idat:
        raise ValueError("PNG has no IDAT image data")
    return width, height


def load_artwork():
    """Read the artwork and check it is a whole, in-gate PNG."""
    with open(artwork_path(), "rb") as handle:
        data = handle.read()
    if len(data) > MAX_BYTES:
        raise ValueError("artwork exceeds the 1 MiB gate: %d bytes" % len(data))
    width, height = validate_png(data)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            "artwork is %dx%d, expected %dx%d"
            % (width, height, EXPECTED_WIDTH, EXPECTED_HEIGHT)
        )
    return data


def output_path():
    """Prefer the grader's /output, fall back to a local output folder."""
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return os.path.join("/output", "entry.png")
    return os.path.join(os.getcwd(), "output", "entry.png")


def write_atomically(destination, data):
    """Write via a same-directory temp file, then rename into place.

    A crash or full disk mid-write then leaves any previous entry.png
    intact instead of a truncated file the grader might read.
    """
    directory = os.path.dirname(destination)
    os.makedirs(directory, exist_ok=True)
    temporary = destination + ".tmp"
    try:
        with open(temporary, "wb") as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary, destination)
    except OSError:
        try:
            os.unlink(temporary)
        except OSError:
            pass
        raise


def main():
    data = load_artwork()
    destination = output_path()
    try:
        write_atomically(destination, data)
    except OSError:
        destination = os.path.join(os.getcwd(), "output", "entry.png")
        write_atomically(destination, data)
    print("wrote %s (%d bytes)" % (destination, len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
