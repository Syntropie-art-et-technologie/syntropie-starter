"""syntropie-starter — socle FastAPI + SQLite + front statique.

Démarrage : ./run.sh puis http://127.0.0.1:8000
Base : variable d'environnement STARTER_DB (défaut : starter.db).
"""
from __future__ import annotations

import json
import os
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from .db import journaliser, ouvrir

RACINE = Path(__file__).resolve().parent.parent
STATIQUE = Path(__file__).resolve().parent / "static"
CHEMIN_DB = os.environ.get("STARTER_DB", str(RACINE / "starter.db"))

app = FastAPI(title="syntropie-starter", version="0.1.0",
              description="Socle Syntropie pour prototypes institutionnels.")
conn = ouvrir(CHEMIN_DB)


def _charger_exemple() -> int:
    """Charge les événements d'exemple si la table est vide."""
    if conn.execute("SELECT COUNT(*) FROM evenements").fetchone()[0]:
        return 0
    donnees = json.loads((RACINE / "data" / "exemple-evenements.json").read_text(encoding="utf-8"))
    for ev in donnees["evenements"]:
        conn.execute(
            "INSERT INTO evenements (titre, lieu, debut, capacite, inscrits) VALUES (?, ?, ?, ?, ?)",
            (ev["titre"], ev["lieu"], ev["debut"], ev["capacite"], ev["inscrits"]))
    conn.commit()
    journaliser(conn, "chargement_exemple", f"{len(donnees['evenements'])} événements")
    return len(donnees["evenements"])


_charger_exemple()


class Evenement(BaseModel):
    titre: str = Field(min_length=1)
    lieu: str = Field(min_length=1)
    debut: str = Field(min_length=10, description="Date ISO, par exemple 2027-02-14")
    capacite: int = Field(ge=0)
    inscrits: int = Field(default=0, ge=0)


@app.get("/sante")
def sante() -> dict:
    return {"statut": "ok", "service": "syntropie-starter", "version": "0.1.0"}


@app.get("/api/evenements")
def lister_evenements() -> list[dict]:
    lignes = conn.execute("SELECT * FROM evenements ORDER BY debut").fetchall()
    return [dict(l) for l in lignes]


@app.post("/api/evenements", status_code=201)
def creer_evenement(ev: Evenement) -> dict:
    if ev.inscrits > ev.capacite:
        raise HTTPException(status_code=422,
                            detail="Les inscrits dépassent la capacité déclarée.")
    cur = conn.execute(
        "INSERT INTO evenements (titre, lieu, debut, capacite, inscrits) VALUES (?, ?, ?, ?, ?)",
        (ev.titre, ev.lieu, ev.debut, ev.capacite, ev.inscrits))
    conn.commit()
    journaliser(conn, "creation_evenement", f"#{cur.lastrowid} {ev.titre}")
    return {"id": cur.lastrowid, **ev.model_dump()}


@app.get("/api/journal")
def lire_journal() -> list[dict]:
    lignes = conn.execute("SELECT * FROM journal ORDER BY id DESC LIMIT 100").fetchall()
    return [dict(l) for l in lignes]


@app.get("/")
def accueil() -> FileResponse:
    return FileResponse(STATIQUE / "index.html")
