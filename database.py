"""
TraceMedia – SQLite database helper
====================================
Stores users, posts (media), likes, and verification logs.
"""

from __future__ import annotations

import os
import sqlite3
from contextlib import contextmanager
from datetime import datetime, timezone
from typing import Any, Generator, Optional


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


class Database:
    """Thin wrapper around SQLite for TraceMedia."""

    def __init__(self, db_path: str):
        self.db_path = db_path
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        self._init_tables()

    # ------------------------------------------------------------------
    @contextmanager
    def _connect(self) -> Generator[sqlite3.Connection, None, None]:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA journal_mode=WAL")
        try:
            yield conn
            conn.commit()
        finally:
            conn.close()

    def _init_tables(self) -> None:
        with self._connect() as conn:
            conn.executescript(
                """
                CREATE TABLE IF NOT EXISTS users (
                    id          INTEGER PRIMARY KEY AUTOINCREMENT,
                    username    TEXT    UNIQUE NOT NULL,
                    password    TEXT    NOT NULL,
                    bio         TEXT    DEFAULT '',
                    is_admin    INTEGER DEFAULT 0,
                    created_at  TEXT    NOT NULL
                );

                CREATE TABLE IF NOT EXISTS media (
                    id              INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id         INTEGER NOT NULL,
                    original_name   TEXT    NOT NULL,
                    stored_name     TEXT    NOT NULL,
                    caption         TEXT    DEFAULT '',
                    psnr            REAL,
                    ssim            REAL,
                    uploaded_at     TEXT    NOT NULL,
                    FOREIGN KEY (user_id) REFERENCES users(id)
                );

                CREATE TABLE IF NOT EXISTS likes (
                    id          INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id     INTEGER NOT NULL,
                    media_id    INTEGER NOT NULL,
                    created_at  TEXT    NOT NULL,
                    UNIQUE(user_id, media_id),
                    FOREIGN KEY (user_id)  REFERENCES users(id),
                    FOREIGN KEY (media_id) REFERENCES media(id)
                );

                CREATE TABLE IF NOT EXISTS verifications (
                    id              INTEGER PRIMARY KEY AUTOINCREMENT,
                    verifier_id     INTEGER NOT NULL,
                    media_id        INTEGER,
                    filename        TEXT    NOT NULL,
                    extracted_uid   INTEGER,
                    confidence      REAL,
                    verified_at     TEXT    NOT NULL,
                    FOREIGN KEY (verifier_id) REFERENCES users(id)
                );
                """
            )
            # Migration: add columns if missing on older DB
            try:
                conn.execute("ALTER TABLE media ADD COLUMN caption TEXT DEFAULT ''")
            except sqlite3.OperationalError:
                pass
            try:
                conn.execute("ALTER TABLE users ADD COLUMN bio TEXT DEFAULT ''")
            except sqlite3.OperationalError:
                pass

    # ------------------------------------------------------------------
    # Users
    # ------------------------------------------------------------------
    def create_user(self, username: str, password_hash: str, is_admin: bool = False) -> int:
        with self._connect() as conn:
            cur = conn.execute(
                "INSERT INTO users (username, password, is_admin, created_at) VALUES (?, ?, ?, ?)",
                (username, password_hash, int(is_admin), _now()),
            )
            return cur.lastrowid  # type: ignore[return-value]

    def get_user_by_name(self, username: str) -> Optional[sqlite3.Row]:
        with self._connect() as conn:
            return conn.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()

    def get_user_by_id(self, uid: int) -> Optional[sqlite3.Row]:
        with self._connect() as conn:
            return conn.execute("SELECT * FROM users WHERE id = ?", (uid,)).fetchone()

    def list_users(self) -> list[sqlite3.Row]:
        with self._connect() as conn:
            return conn.execute("SELECT * FROM users ORDER BY id").fetchall()

    # ------------------------------------------------------------------
    # Media / Posts
    # ------------------------------------------------------------------
    def save_media(
        self, user_id: int, original_name: str, stored_name: str,
        psnr: float, ssim: float, caption: str = ""
    ) -> int:
        with self._connect() as conn:
            cur = conn.execute(
                "INSERT INTO media (user_id, original_name, stored_name, caption, psnr, ssim, uploaded_at) "
                "VALUES (?, ?, ?, ?, ?, ?, ?)",
                (user_id, original_name, stored_name, caption, psnr, ssim, _now()),
            )
            return cur.lastrowid  # type: ignore[return-value]

    def get_media_by_user(self, user_id: int) -> list[sqlite3.Row]:
        with self._connect() as conn:
            return conn.execute(
                "SELECT m.*, u.username, "
                "(SELECT COUNT(*) FROM likes l WHERE l.media_id = m.id) AS like_count "
                "FROM media m JOIN users u ON m.user_id = u.id "
                "WHERE m.user_id = ? ORDER BY m.uploaded_at DESC",
                (user_id,),
            ).fetchall()

    def get_all_media(self) -> list[sqlite3.Row]:
        with self._connect() as conn:
            return conn.execute(
                "SELECT m.*, u.username, "
                "(SELECT COUNT(*) FROM likes l WHERE l.media_id = m.id) AS like_count "
                "FROM media m JOIN users u ON m.user_id = u.id "
                "ORDER BY m.uploaded_at DESC"
            ).fetchall()

    def get_media_by_id(self, media_id: int) -> Optional[sqlite3.Row]:
        with self._connect() as conn:
            return conn.execute(
                "SELECT m.*, u.username, "
                "(SELECT COUNT(*) FROM likes l WHERE l.media_id = m.id) AS like_count "
                "FROM media m JOIN users u ON m.user_id = u.id WHERE m.id = ?",
                (media_id,),
            ).fetchone()

    def get_user_post_count(self, user_id: int) -> int:
        with self._connect() as conn:
            row = conn.execute("SELECT COUNT(*) FROM media WHERE user_id = ?", (user_id,)).fetchone()
            return row[0] if row else 0

    # ------------------------------------------------------------------
    # Likes
    # ------------------------------------------------------------------
    def toggle_like(self, user_id: int, media_id: int) -> bool:
        """Toggle like on a post. Returns True if liked, False if unliked."""
        with self._connect() as conn:
            existing = conn.execute(
                "SELECT id FROM likes WHERE user_id = ? AND media_id = ?",
                (user_id, media_id),
            ).fetchone()
            if existing:
                conn.execute("DELETE FROM likes WHERE id = ?", (existing["id"],))
                return False
            else:
                conn.execute(
                    "INSERT INTO likes (user_id, media_id, created_at) VALUES (?, ?, ?)",
                    (user_id, media_id, _now()),
                )
                return True

    def is_liked_by(self, user_id: int, media_id: int) -> bool:
        with self._connect() as conn:
            row = conn.execute(
                "SELECT 1 FROM likes WHERE user_id = ? AND media_id = ?",
                (user_id, media_id),
            ).fetchone()
            return row is not None

    def get_liked_media_ids(self, user_id: int) -> set[int]:
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT media_id FROM likes WHERE user_id = ?", (user_id,)
            ).fetchall()
            return {r["media_id"] for r in rows}

    # ------------------------------------------------------------------
    # Verifications
    # ------------------------------------------------------------------
    def save_verification(
        self, verifier_id: int, filename: str, extracted_uid: int,
        confidence: float, media_id: int | None = None
    ) -> int:
        with self._connect() as conn:
            cur = conn.execute(
                "INSERT INTO verifications (verifier_id, media_id, filename, extracted_uid, confidence, verified_at) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                (verifier_id, media_id, filename, extracted_uid, confidence, _now()),
            )
            return cur.lastrowid  # type: ignore[return-value]

    def get_verifications(self) -> list[sqlite3.Row]:
        with self._connect() as conn:
            return conn.execute(
                "SELECT v.*, u.username AS verifier_name FROM verifications v "
                "JOIN users u ON v.verifier_id = u.id "
                "ORDER BY v.verified_at DESC"
            ).fetchall()
