import random

CROP_OPTIONS = [
    "Rice",
    "Wheat",
    "Maize",
    "Soybean",
    "Cotton",
    "Sugarcane",
]


def recommend_crop(n, p, k, temp, humidity, rainfall):
    # Placeholder for Real RF/XGBoost model
    score = {
        "Rice": (k*0.4 + rainfall*0.5 + humidity*0.25) - abs(temp-26),
        "Wheat": (n*0.4 + temp*0.5 + humidity*0.3) - abs(temp-20),
        "Maize": (n*0.3 + p*0.2 + rainfall*0.35),
        "Soybean": (p*0.45 + k*0.1 + humidity*0.4),
        "Cotton": (n*0.25 + temp*0.5 + rainfall*0.2),
        "Sugarcane": (n*0.2 + rainfall*0.45 + humidity*0.35),
    }
    selected = max(score, key=score.get)
    return {
        "recommended_crop": selected,
        "reason": f"Based on soil NPK and weather profile, {selected} has highest suitability index.",
        "estimated_yield_qtl": round(random.uniform(30, 80), 2),
    }
