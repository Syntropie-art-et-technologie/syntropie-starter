# {{NOM_PROJET}} — {{EN_UNE_PHRASE}}

*Un prototype institutionnel construit sur le socle [syntropie-starter](https://github.com/Syntropie-art-et-technologie/syntropie-starter) de [Syntropie](https://syntropie.netlify.app), agence de production et d'ingénierie culturelle — Paris.*
*Contact : syntropie.art@gmail.com*

## Français

### Ce que fait ce prototype

{{DESCRIPTION}}

### Démarrage

```bash
./run.sh            # ou : uvicorn app.main:app --reload
python3 -m pytest   # tests
```

### Architecture

- `app/main.py` — API FastAPI et service du front statique.
- `app/db.py` — schéma SQLite et journal des opérations.
- `app/static/` — front statique servi par l'API.
- `data/` — jeux de données d'exemple (fictifs tant que le client n'a pas fourni les siens).

### Données

{{DONNEES_ET_DROITS}}

## English

### What this prototype does

{{DESCRIPTION_EN}}

### Run

```bash
./run.sh
python3 -m pytest
```

---

*Syntropie — Paris. Licence MIT sauf mention contraire dans le contrat de mission.*
