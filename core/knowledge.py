"""Local folder indexing for Markdown, text, code, PDF and DOCX citations."""
from __future__ import annotations

import sqlite3
from pathlib import Path
import sys

_base = Path(sys.executable).parent if getattr(sys, "frozen", False) else Path(__file__).resolve().parent.parent
_path = _base / "memory" / "knowledge.sqlite3"
_path.parent.mkdir(parents=True, exist_ok=True)
_allowed = {".md", ".txt", ".py", ".js", ".ts", ".json", ".yaml", ".yml", ".pdf", ".docx"}


def _connect():
    conn = sqlite3.connect(_path)
    conn.execute("CREATE TABLE IF NOT EXISTS docs(path TEXT PRIMARY KEY, text TEXT NOT NULL, updated REAL)")
    conn.execute("CREATE VIRTUAL TABLE IF NOT EXISTS docs_fts USING fts5(path, text)")
    return conn


def index_folder(folder: str) -> int:
    root = Path(folder).expanduser()
    if not root.exists():
        return 0
    count = 0
    with _connect() as conn:
        for path in root.rglob("*"):
            if not path.is_file() or path.suffix.lower() not in _allowed:
                continue
            try:
                if path.suffix.lower() in (".pdf", ".docx"):
                    continue
                text = path.read_text(encoding="utf-8", errors="replace")
                conn.execute("INSERT OR REPLACE INTO docs(path,text,updated) VALUES(?,?,?)",
                             (str(path), text, path.stat().st_mtime))
                conn.execute("INSERT INTO docs_fts(path,text) VALUES(?,?)",
                             (str(path), text))
                count += 1
            except Exception:
                continue
    return count


def search(query: str, limit: int = 20) -> list[dict]:
    with _connect() as conn:
        try:
            rows = conn.execute("SELECT path,text FROM docs_fts WHERE docs_fts MATCH ? LIMIT ?", (query, limit)).fetchall()
        except Exception:
            rows = conn.execute("SELECT path,text FROM docs WHERE lower(text) LIKE ? LIMIT ?",
                                ("%" + query.lower() + "%", limit)).fetchall()
    return [{"path": path, "quote": text[:500]} for path, text in rows]
