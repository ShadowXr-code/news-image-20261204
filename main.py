"""News image entry: copy the bundled front-page image to the output dir.

Reads entry.png from the bot directory (MAKEFUN_BOT_DIR, default "."),
checks it is a whole PNG within the 1 MiB / 1024x1024 caps, then writes
it byte-for-byte to $MAKEFUN_OUTPUT_DIR/entry.png (default /output).
Standard library only, deterministic, no network.
"""

import os
import struct
import sys

MAX_BYTES = 1_048_576
MAX_SIDE = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def read_image(bot_dir):
    path = os.path.join(bot_dir, "entry.png")
    with open(path, "rb") as f:
        data = f.read()
    if len(data) > MAX_BYTES:
        raise SystemExit("entry.png exceeds 1 MiB: %d bytes" % len(data))
    if data[:8] != PNG_MAGIC:
        raise SystemExit("entry.png is not a PNG")
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_SIDE or height > MAX_SIDE:
        raise SystemExit("entry.png exceeds 1024x1024: %dx%d" % (width, height))
    if data[-12:] != struct.pack(">I", 0) + b"IEND" + struct.pack(
        ">I", 0xAE426082
    ):
        raise SystemExit("entry.png is not a whole PNG (bad IEND trailer)")
    return data


def main():
    bot_dir = os.environ.get("MAKEFUN_BOT_DIR", ".")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    data = read_image(bot_dir)
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    with open(out_path, "wb") as f:
        f.write(data)
    # Confirm the copy matches the source byte for byte before we finish.
    with open(out_path, "rb") as f:
        if f.read() != data:
            raise SystemExit("output differs from entry.png")
    print("wrote %s (%d bytes)" % (out_path, len(data)))


if __name__ == "__main__":
    main()
