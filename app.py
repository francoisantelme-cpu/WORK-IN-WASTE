from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

WASTE_STAGES = [
    ("collecte", "Collecte", 10.0),
    ("tri", "Tri", 2.5),
    ("recyclage", "Recyclage", 1.5),
    ("valorisation", "Valorisation", 2.0),
    ("traitement", "Traitement", 3.0),
]


def calculate_employment(volume_tonnes, current_workers, annual_hours, stage_productivity):
    """Calcule les besoins indicatifs en équivalents temps plein."""
    if volume_tonnes < 0:
        raise ValueError("Le volume ne peut pas être négatif")
    if current_workers < 0:
        raise ValueError("Le nombre d'employés ne peut pas être négatif")
    if annual_hours <= 0:
        raise ValueError("Les heures annuelles doivent être strictement positives")

    hours_needed = volume_tonnes * stage_productivity
    required_etp = hours_needed / annual_hours
    gap = required_etp - current_workers
    return {
        "hours_needed": round(hours_needed, 1),
        "required_etp": round(required_etp, 2),
        "gap_etp": round(gap, 2),
        "recommendation": "Recrutement indicatif" if gap > 0 else "Besoins couverts",
    }


@app.route("/")
def index():
    return render_template("index.html", stages=WASTE_STAGES)


@app.route("/api/evaluate", methods=["POST"])
def evaluate():
    data = request.get_json(silent=True) or request.form
    try:
        volume = float(data.get("volume_tonnes", 0))
        workers = float(data.get("current_workers", 0))
        annual_hours = float(data.get("annual_hours", 1607))
        stage = data.get("stage", "collecte")

        stage_productivity = dict((key, productivity) for key, _label, productivity in WASTE_STAGES).get(stage)
        if stage_productivity is None:
            return jsonify(error="Étape inconnue"), 400

        label = dict((key, label) for key, label, _productivity in WASTE_STAGES)[stage]
        result = calculate_employment(volume, workers, annual_hours, stage_productivity)
        result.update(stage=stage, stage_label=label, volume_tonnes=volume,
                      current_workers=workers, annual_hours=annual_hours)
        return jsonify(result)
    except (TypeError, ValueError) as exc:
        return jsonify(error=str(exc)), 400


if __name__ == "__main__":
    app.run(debug=True)
