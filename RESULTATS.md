# Résultats d'exécution — syntropie-starter

Exécutions réelles du 20 décembre 2026 (Python 3.12.3, FastAPI 0.168.3).

## Tests

```
$ python3 -m pytest -q
5 passed in 0.45s
```

5 tests via TestClient : endpoint de santé, front statique servi à la
racine, chargement des 4 événements d'exemple, création d'un événement
retrouvée dans le journal des opérations, création au-delà de la
capacité refusée (422).

## Démarrage réel du serveur (uvicorn)

```
$ uvicorn app.main:app --port 8123
$ curl http://127.0.0.1:8123/sante
{"statut":"ok","service":"syntropie-starter","version":"0.1.0"}
$ curl http://127.0.0.1:8123/api/evenements
[{"id":1,"titre":"Résonances Cartographiées — vernissage", ...}, ... 4 événements]
$ curl http://127.0.0.1:8123/
<!DOCTYPE html> … page du registre d'événements de La Traverse des Brumes
```

Le chargement d'exemple et chaque création sont consignés dans la
table journal, lisible via `GET /api/journal`.
