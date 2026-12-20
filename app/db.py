"""Base SQLite du starter : table des événements (exemple) et journal.

Le schéma d'exemple est volontairement minuscule — un registre
d'événements — pour être remplacé par le modèle du client lors de
l'instanciation du kit.
"""
from __future__ import annotations

import sqlite3
from pathlib import Path

SCHEMA = """
CREATE TABLE IF NOT EXISTS evenements (
    id INTEGER PRIMARY KEY,
    titre TEXT NOT NULL,
    lieu TEXT NOT NULL,
    debut TEXT NOT NULL,
    capacite INTEGER NOT NULL DEFAULT 0,
    inscrits INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE IF NOT EXISTS journal (
    id INTEGER PRIMARY KEY,
    horodatage TEXT NOT NULL DEFAULT (datetime('now')),
    operation TEXT NOT NULL,
    detail TEXT NOT NULL DEFAULT ''
);
"""


def ouvrir(chemin: str | Path) -> sqlite3.Connection:
    conn = sqlite3.connect(str(chemin), check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA)
    return conn


def journaliser(conn: sqlite3.Connection, operation: str, detail: str = "") -> None:
    conn.execute("INSERT INTO journal (operation, detail) VALUES (?, ?)", (operation, detail))
    conn.commit()
