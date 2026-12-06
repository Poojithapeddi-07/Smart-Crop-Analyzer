import random

DISEASES = [
    ("Healthy", "No action needed"),
    ("Leaf Blight", "Apply fungicide + remove affected leaves"),
    ("Late Blight", "Use copper-based fungicides immediately"),
    ("Powdery Mildew", "Apply sulfur spray and ensure ventilation"),
]


def predict_leaf_disease(image):
    # Placeholder: integrate real CNN inference here
    disease, treatment = random.choice(DISEASES)
    severity = 0 if disease == "Healthy" else random.randint(10, 95)

    return {
        "disease": disease,
        "severity": severity,
        "treatment": treatment,
    }
