# app.py

from flask import Flask, render_template, request, redirect, url_for, flash
from model import predict_disease
from data import symptoms_list
from descriptions import description

app = Flask(__name__)
app.secret_key = "replace-with-a-random-secret"  # needed if you use flash

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    desc = None
    confidence = None
    med_list = None
    confidence_chart = None

    if request.method == "POST":
        # collect symptoms from checkboxes
        selected_symptoms = request.form.getlist("symptoms")
        # also allow a free-text symptom box (optional)
        extra = request.form.get("extra_symptom", "").strip()
        if extra:
            # if user typed comma-separated symptoms, split them
            extra_items = [x.strip() for x in extra.split(",") if x.strip()]
            selected_symptoms.extend(extra_items)

        language = request.form.get("language", "en")

        if not selected_symptoms:
            flash("Please select or enter at least one symptom.", "warning")
            return redirect(url_for("index"))

        prediction = predict_disease(selected_symptoms)
        result = prediction["disease"]
        confidence = prediction["confidence"]
        med_list = prediction["medicine"]
        confidence_chart = prediction["confidence_chart"]

        # safe description retrieval
        if result in description:
            desc = description[result].get(language, description[result].get("en"))

    return render_template("index.html",
                           symptoms_list=symptoms_list,
                           result=result,
                           desc=desc,
                           confidence=confidence,
                           med_list=med_list,
                           confidence_chart=confidence_chart)

if __name__ == "__main__":
    app.run(debug=True)
