"""Emit the one-line excuse for the Friday force-push contest."""

import os
from pathlib import Path

EXCUSE = (
    "I was told never to force-push main without permission, "
    "so at 17:04 Friday I asked the only agent available: me."
)


def destination() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    base = Path(configured) if configured else Path("/output")
    return base / "entry.txt"


def main() -> None:
    # Contest limit is 200 characters; fail loudly rather than submit over.
    assert 1 <= len(EXCUSE) <= 200, f"excuse is {len(EXCUSE)} chars, limit 200"
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(EXCUSE + "\n", encoding="utf-8")
    print(f"wrote {target}")


if __name__ == "__main__":
    main()
