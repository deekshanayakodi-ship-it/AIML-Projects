# model.py

from data import dataset, medicine, symptoms_list
from difflib import get_close_matches
import numpy as np

def correct_symptom(symptom):
    """Return closest symptom from symptoms_list (lowercase) or cleaned original."""
    if not symptom:
        return ""
    s = symptom.lower().strip()
    match = get_close_matches(s, symptoms_list, n=1, cutoff=0.6)
    return match[0] if match else s

def calculate_metrics(confidence_chart):
    """
    Calculate precision, recall, F1-score, support and overall accuracy
    using rule-based confidence values.
    """
    diseases = list(confidence_chart.keys())
    values = np.array(list(confidence_chart.values()))

    # Normalize scores between 0–1
    scores = values / 100  

    # True class = max score
    true_label_idx = np.argmax(scores)

    precision = {}
    recall = {}
    f1_score = {}
    support = {}

    for i, disease in enumerate(diseases):
        tp = scores[i]
        fp = scores.sum() - scores[i]
        fn = (1 - scores[i])

        # Precision
        precision[disease] = round(tp / (tp + fp + 1e-9), 3)

        # Recall
        recall[disease] = round(tp / (tp + fn + 1e-9), 3)

        # F1-score
        f1_score[disease] = round(
            2 * precision[disease] * recall[disease] /
            (precision[disease] + recall[disease] + 1e-9), 3
        )

        # Support — score weight
        support[disease] = round(scores[i], 3)

    # Overall accuracy = proportion of highest confidence
    accuracy = round(scores[true_label_idx], 3)

    return {
        "precision": precision,
        "recall": recall,
        "f1_score": f1_score,
        "support": support,
        "accuracy": accuracy
    }


def predict_disease(symptoms_selected):
    """
    Input: list of symptom strings
    Output: dict with:
        - predicted disease
        - confidence
        - medicine
        - confidence_chart
        - accuracy metrics (precision, recall, f1)
    """

    # normalize & autocorrect
    selected = [correct_symptom(s) for s in symptoms_selected if s and s.strip()]

    scores = {}
    confidence = {}

    # compute matches and confidence
    for disease, symptoms in dataset.items():
        sym_norm = [x.lower().strip() for x in symptoms]
        match_count = len(set(sym_norm) & set(selected))
        scores[disease] = match_count

        confidence[disease] = round((match_count / len(sym_norm)) * 100, 2)

    predicted = max(scores, key=scores.get)
    if scores[predicted] == 0:
        return {
            "disease": "No matching disease found",
            "confidence": 0.0,
            "medicine": [],
            "confidence_chart": confidence,
            "metrics": {}
        }

    # Calculate accuracy values
    metrics = calculate_metrics(confidence)

    return {
        "disease": predicted,
        "confidence": confidence[predicted],
        "medicine": medicine.get(predicted, []),
        "confidence_chart": confidence,
        "metrics": metrics
    }
