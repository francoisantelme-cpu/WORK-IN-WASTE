# WORK-IN-WASTE

Outil web d'évaluation indicative des besoins en emploi par étape de gestion des déchets.

## Installation

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Lancement

```bash
python app.py
```

Ouvrez ensuite `http://127.0.0.1:5000`.

## API

`POST /api/evaluate`

```json
{
  "stage": "tri",
  "volume_tonnes": 1000,
  "current_workers": 1,
  "annual_hours": 1607
}
```

## Tests

```bash
pip install -r requirements-dev.txt
pytest
```

## Précaution

Les coefficients horaires intégrés sont des hypothèses illustratives, à remplacer par des données locales, sectorielles ou statistiquement validées avant toute décision opérationnelle.
