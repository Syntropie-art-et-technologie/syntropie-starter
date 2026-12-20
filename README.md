# syntropie-starter — le socle réutilisable des prototypes institutionnels de Syntropie

*Un projet du laboratoire public de [Syntropie](https://syntropie.netlify.app), agence de production et d'ingénierie culturelle — Paris.*
*Contact : syntropie.art@gmail.com · GitHub : [Syntropie-art-et-technologie](https://github.com/Syntropie-art-et-technologie)*

---

## Français

### Ce que démontre ce projet

La contribution rapide n° 2 du plan qualité du laboratoire
(`plan-qualite-depots-publics.md`, dossier Sintropia > IA) : un **kit
de démarrage** qui transforme le premier jour d'une mission en
prototype déjà debout — API, base, front, journal, tests, CI et
gabarits de documentation, prêts à instancier pour un client.

### Contenu du kit

1. **API FastAPI** — endpoints de santé (`/sante`), de données et de
   journal ; validation Pydantic ; documentation OpenAPI automatique.
2. **Base SQLite** — schéma d'exemple (registre d'événements) et
   **journal des opérations** intégré : chaque action significative
   de l'application y est consignée et relisible.
3. **Front statique servi par l'API** — une page, zéro étape de build.
4. **Mini-exemple intégré** — le registre d'événements de La Traverse
   des Brumes (institution fictive du laboratoire) : 4 événements
   chargés au premier démarrage, création contrôlée par la capacité.
5. **Gabarits** (`templates/`) — README, SECURITY, CONTRIBUTING à
   instancier pour le dépôt du client.
6. **CI GitHub Actions** — installation et tests à chaque push.
7. **`run.sh`** — crée l'environnement virtuel au premier lancement
   et démarre le serveur.

### Instancier le kit pour un client

```bash
# 1. Copier le dépôt et le renommer
cp -r syntropie-starter prototype-client && cd prototype-client

# 2. Remplacer le modèle d'exemple par celui de la mission
#    app/db.py : schéma ; app/main.py : endpoints ; data/ : jeux fictifs

# 3. Instancier les gabarits
#    templates/*.template.md → README.md, SECURITY.md, CONTRIBUTING.md
#    en remplaçant {{NOM_PROJET}}, {{DESCRIPTION}}, {{DONNEES_ET_DROITS}}

# 4. Lancer, tester, livrer
./run.sh
python3 -m pytest
```

### Architecture

```
syntropie-starter/
├── app/
│   ├── main.py        # API FastAPI + service du front statique
│   ├── db.py          # schéma SQLite + journal des opérations
│   └── static/        # front statique (une page, fetch vers l'API)
├── data/              # jeu d'exemple fictif chargé au premier démarrage
├── templates/         # gabarits README / SECURITY / CONTRIBUTING
├── .github/workflows/ # CI : installation + pytest
├── run.sh             # lancement local en une commande
└── tests/             # 5 tests TestClient
```

### Utilisation

```bash
./run.sh                              # http://127.0.0.1:8000
curl http://127.0.0.1:8000/sante
python3 -m pytest                     # 5 tests
```

### Écarts assumés

- Sur le dépôt public, le fichier `.github/workflows/ci.yml` est
  absent : l'API Git Data refuse les fichiers de workflow avec le
  jeton actuel du compte (scope `workflow` manquant). Il est présent
  dans le dépôt local et dans le kit livré aux clients ; voir
  RESULTATS.md.
- Pas d'authentification dans le socle : les prototypes internes
  n'en demandent pas ; une mission exposée publiquement ajoute la
  couche d'accès adaptée à son périmètre, et le gabarit SECURITY le
  rappelle.
- SQLite assumé pour le prototype ; la migration vers PostgreSQL
  suit le chemin documenté par les spécifications du laboratoire
  quand la mission le demande.
- Le front est une page unique en HTML/JS vanilla : c'est un socle,
  pas un framework front.

---

## English

### What this project demonstrates

Quick contribution #2 of the lab's quality plan: a **starter kit**
that turns the first day of an engagement into a standing prototype —
API, database, front end, operations journal, tests, CI and
documentation templates, ready to instantiate for a client.

### Contents

1. **FastAPI API** — health, data and journal endpoints, Pydantic validation, automatic OpenAPI docs.
2. **SQLite database** — example schema (an events registry) and a built-in **operations journal**.
3. **Static front end served by the API** — one page, zero build step.
4. **Built-in mini-example** — the events registry of La Traverse des Brumes (the lab's fictional institution), capacity-checked creation.
5. **Templates** (`templates/`) — README, SECURITY, CONTRIBUTING for the client repository.
6. **GitHub Actions CI** and a one-command **`run.sh`**.

### Usage

```bash
./run.sh                 # http://127.0.0.1:8000
python3 -m pytest        # 5 TestClient tests
```

To instantiate for a client: copy the repo, replace the example
schema and endpoints with the engagement's model, instantiate the
templates, run, test, deliver.

### Stated limitations

No authentication in the base kit (internal prototypes; a public
deployment adds the access layer its scope requires); SQLite by
design for prototypes; the front end is a single vanilla page — a
base, not a front-end framework.

---

*Syntropie — Paris, décembre 2026. Licence MIT.*
