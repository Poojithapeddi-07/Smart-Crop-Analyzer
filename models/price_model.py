import random

def predict_price(crop, location, horizon=7):
    base = {
        "Rice": 3000,
        "Wheat": 2600,
        "Maize": 2200,
        "Cotton": 5200,
        "Sugarcane": 300,
    }.get(crop, 2500)

    trend = []
    price = base + random.randint(-100, 100)
    for day in range(horizon):
        change = random.uniform(-0.03, 0.05)
        price = max(100, price * (1 + change))
        trend.append(round(price, 2))

    return {
        "crop": crop,
        "location": location,
        "predicted_price": round(trend[-1], 2),
        "trend": trend,
    }
