"""Markdown-defined AI modes."""
from __future__ import annotations

import re
from pathlib import Path
import sys

_base = Path(sys.executable).parent if getattr(sys, "frozen", False) else Path(__file__).resolve().parent.parent
MODES_DIR = _base / "modes"
_current = "assistant"


def _parse(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    meta = {}
    body = text
    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) >= 3:
            for line in parts[1].strip().splitlines():
                if ":" in line:
                    key, value = line.split(":", 1)
                    meta[key.strip()] = value.strip()
            body = parts[2].strip()
    meta["slug"] = path.stem
    meta["prompt"] = body
    return meta


def list_modes() -> list[dict]:
    MODES_DIR.mkdir(parents=True, exist_ok=True)
    return [_parse(p) for p in sorted(MODES_DIR.glob("*.md"))]


def get_mode(slug: str) -> dict | None:
    path = MODES_DIR / f"{slug}.md"
    return _parse(path) if path.exists() else None


def switch_mode(slug: str) -> bool:
    global _current
    if get_mode(slug) is None:
        return False
    _current = slug
    return True


def current_mode() -> str:
    return _current
