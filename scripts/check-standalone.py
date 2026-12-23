#!/usr/bin/env python3
"""Fail if an app binary still holds an address of a SimpMusic server. Usage: check-standalone.py BINARY"""
import sys
from pathlib import Path

FORBIDDEN = [
    "api-lyrics.simpmusic.org",
    "chart.simpmusic.org",
    "api.simpmusic.org",
    "simpmusic.org/rss.xml",
    "maxrave-dev/simpmusic-files",
    "repos/maxrave-dev/SimpMusic",
    "ingest.sentry.io/",
    "ingest.us.sentry.io/",
    "ingest.de.sentry.io/",
]
# Always in the app. Not finding it means the scan cannot see Kotlin's strings, so a pass would mean nothing.
CONTROL = "music.youtube.com"

data = Path(sys.argv[1]).read_bytes()


def found(text: str) -> bool:
    # Kotlin/Native stores string literals as Latin-1 or UTF-16, depending on the compiler version.
    return text.encode() in data or text.encode("utf-16-le") in data


if not found(CONTROL):
    sys.exit(f"Control string {CONTROL} not found: the scan does not work on this binary")
hits = [text for text in FORBIDDEN if found(text)]
if hits:
    sys.exit("SimpMusic addresses in the binary: " + ", ".join(hits))
print(f"OK: none of {len(FORBIDDEN)} SimpMusic addresses in {sys.argv[1]}")
