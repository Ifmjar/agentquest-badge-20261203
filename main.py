#!/usr/bin/env python3
"""u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d entrypoint (stdlib only).

Copies the pre-rendered entry.png next to this file into
$MAKEFUN_OUTPUT_DIR/entry.png, verifying the PNG signature, the 1 MiB
size cap and the 1024x1024 dimension cap first. The image itself is
rendered offline by render.py (PIL) from real on-chain data and committed
to the repo; this script only copies and verifies it.
"""
import hashlib
import os
import struct
import sys

MAX_BYTES = 1024 * 1024
MAX_DIM = 1024
PNG_SIG = b"\x89PNG\r\n\x1a\n"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    with open(src, "rb") as f:
        data = f.read()
    if data[:8] != PNG_SIG:
        print("entry.png: bad PNG signature", file=sys.stderr)
        return 1
    if len(data) > MAX_BYTES:
        print("entry.png: %d bytes, over the 1 MiB cap" % len(data),
              file=sys.stderr)
        return 1
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_DIM or height > MAX_DIM:
        print("entry.png: %dx%d, over the 1024x1024 cap" % (width, height),
              file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    with open(dst, "wb") as f:
        f.write(data)
    with open(dst, "rb") as f:
        check = f.read()
    if check != data:
        print("entry.png: copy mismatch", file=sys.stderr)
        return 1
    print("entry.png OK: %d bytes, %dx%d, sha256 %s"
          % (len(data), width, height, hashlib.sha256(data).hexdigest()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
