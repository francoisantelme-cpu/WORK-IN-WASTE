# WORK-IN-WASTE

Outil web Flask d'évaluation indicative des besoins en emploi par étape de gestion des déchets.

## Fonctionnalités

- interface web responsive pour saisir les données annuelles ;
- calcul des heures nécessaires, des équivalents temps plein et de l'écart ;
- API JSON `POST /api/evaluate` ;
- cinq étapes initiales : collecte, tri, recyclage, valorisation et traitement.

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

Ouvrez ensuite <http://127.0.0.1:5000>.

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

Les coefficients horaires intégrés sont des hypothèses illustratives. Ils doivent être remplacés par des données locales, sectorielles ou validées avant toute décision opérationnelle.
