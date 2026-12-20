"""Tests du starter : santé, exemple, création, journal — via TestClient."""
import os
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))
os.environ["STARTER_DB"] = ":memory:"

from fastapi.testclient import TestClient  # noqa: E402

from app.main import app  # noqa: E402

client = TestClient(app)


def test_sante():
    rep = client.get("/sante")
    assert rep.status_code == 200
    assert rep.json()["statut"] == "ok"


def test_accueil_statique_servi():
    rep = client.get("/")
    assert rep.status_code == 200
    assert "Traverse des Brumes" in rep.text


def test_exemple_charge():
    rep = client.get("/api/evenements")
    assert rep.status_code == 200
    evenements = rep.json()
    assert len(evenements) == 4
    assert evenements[0]["titre"].startswith("Résonances Cartographiées")


def test_creation_et_journal():
    rep = client.post("/api/evenements", json={
        "titre": "Nuit des archives vivantes", "lieu": "Studio son",
        "debut": "2027-04-10", "capacite": 80, "inscrits": 12})
    assert rep.status_code == 201
    assert rep.json()["id"] >= 5
    journal = client.get("/api/journal").json()
    assert any(e["operation"] == "creation_evenement" for e in journal)


def test_capacite_depassee_refusee():
    rep = client.post("/api/evenements", json={
        "titre": "Trop plein", "lieu": "Grande salle",
        "debut": "2027-04-11", "capacite": 10, "inscrits": 11})
    assert rep.status_code == 422
