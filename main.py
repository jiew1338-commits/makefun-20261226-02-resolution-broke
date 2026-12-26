#!/usr/bin/env python3
"""Resolution confession entry: publish the line as entry.txt."""
import os
from pathlib import Path

TEXT = "My resolution was to stop snoozing my alarm; I broke it at 6:01 a.m. on January 1st, with my eyes still closed."


def main() -> int:
    assert len(TEXT) <= 160
    out = Path(os.environ.get("ENTRY_OUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
