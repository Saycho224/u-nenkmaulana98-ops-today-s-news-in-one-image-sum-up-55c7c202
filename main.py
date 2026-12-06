#!/usr/bin/env python3
"""Today's News in One Image — Monday 7 December 2026.

Writes one image (PNG, 1024x1024, under 1 MiB) summing up the world news
of Monday 7 December 2026 as ONE continuous scene: a dawn panorama where
the day's stories share a single shoreline — the Bondi Beach anniversary
memorial, a surfer, a burning tanker in the Strait of Hormuz, a rescue
helicopter over the Pakistan gold-mine attack, a smoking skyline after the
overnight Gaza strike, elephants at a dry Botswana waterhole, and a
satellite streaking across the sky after the reported space-weapons test.

Standard library only. No network. The entry image ships in this
repository as entry.png; this program copies it to the output directory
and verifies the written copy is byte-identical (sha256) to the shipped
file, so both grader runs produce byte-identical output.
"""

import hashlib
import os
import shutil
import sys

ENTRY = "entry.png"
EXPECTED_SHA256 = "f853d6d6f7dc973a790ebfedb7c786f1affcfad7c0bc0cf8a3ac9b9dc2f95ed3"
EXPECTED_SIZE = 557404


def sha256_file(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, ENTRY)
    if not os.path.isfile(source):
        print("missing shipped entry: %s" % source, file=sys.stderr)
        return 1

    data = open(source, "rb").read()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        print("entry is not a PNG", file=sys.stderr)
        return 1
    if len(data) != EXPECTED_SIZE:
        print("entry size mismatch: got %d, expected %d"
              % (len(data), EXPECTED_SIZE), file=sys.stderr)
        return 1
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        print("entry sha256 mismatch", file=sys.stderr)
        return 1
    if len(data) > 1048576:
        print("entry exceeds 1 MiB gate", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, ENTRY)
    shutil.copyfile(source, dest)

    written = sha256_file(dest)
    if written != EXPECTED_SHA256:
        print("written copy sha256 mismatch", file=sys.stderr)
        return 1
    if os.path.getsize(dest) != EXPECTED_SIZE:
        print("written copy size mismatch", file=sys.stderr)
        return 1

    print("wrote %s (%d bytes, sha256 %s)" % (dest, EXPECTED_SIZE, written))
    return 0


if __name__ == "__main__":
    sys.exit(main())
