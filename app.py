import streamlit as st
from PIL import Image
from datetime import datetime, timedelta

from utils.auth import login, require_login
from utils.db import insert, find, count
from utils.profit import calculate_profit
from models.disease_model import predict_leaf_disease
from models.price_model import predict_price
from models.crop_model import recommend_crop


def show_login():
    st.title("Smart Crop Analyzer")
    st.subheader("Login")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if login(username.strip(), password.strip()):
            st.success("Login successful")
            st.rerun()
        else:
            st.error("Invalid username or password")


def show_dashboard():
    st.title("Smart Crop Analyzer Dashboard")
    st.markdown("## Empowering Indian farmers with image-based disease detection, price forecasting, crop recommendation and profit projection.")

    user = st.session_state.get("user")
    today = datetime.utcnow()
    week_ago = today - timedelta(days=7)

    total_predictions = count("predictions", {"user": user})
    total_disease_logs = count("disease_logs", {"user": user})
    total_crop_recos = count("predictions", {"user": user, "type": "crop_recommendation"})

    st.markdown("### Key metrics")
    c1, c2, c3 = st.columns(3)
    c1.metric("Total Predictions", total_predictions)
    c2.metric("Disease Logs", total_disease_logs)
    c3.metric("Crop Recommendations", total_crop_recos)

    st.markdown("---")
    st.markdown("### Your last 7 days insights")
    predictions_7d = count("predictions", {"user": user, "timestamp": {"$gte": week_ago, "$lte": today}})
    disease_7d = count("disease_logs", {"user": user, "timestamp": {"$gte": week_ago, "$lte": today}})
    crop_7d = count("predictions", {"user": user, "type": "crop_recommendation", "timestamp": {"$gte": week_ago, "$lte": today}})

    st.write(f"- Predictions in last 7 days: {predictions_7d}")
    st.write(f"- Disease logs in last 7 days: {disease_7d}")
    st.write(f"- Crop recommendations in last 7 days: {crop_7d}")

    st.markdown("---")
    st.markdown("### Quick project status")
    st.metric("Disease models active", "CNN (stub)", "Online")
    st.metric("Price models active", "LSTM/XGBoost (stub)", "Online")
    st.metric("Crop recommendation", "RandomForest (stub)", "Online")

    st.markdown("---")
    st.markdown("### Step-by-step flow")
    st.write("1. Upload leaf image for disease detection")
    st.write("2. Predict future crop price by location")
    st.write("3. Recommend best crop for soil/weather")
    st.write("4. Estimate profit based on yield and price")

    if st.button("Go to Disease Detection"):
        st.session_state["page"] = "Disease Detection"
        st.rerun()

    st.markdown("---")
    predictions = find("predictions", {"user": user}, limit=5)
    disease_logs = find("disease_logs", {"user": user}, limit=5)

    st.markdown("**Recent Predictions**")
    for item in predictions:
        st.write(item)

    st.markdown("**Recent Disease Logs**")
    for item in disease_logs:
        st.write(item)

    st.write("4. Compute expected profit using predicted price")

    if st.button("Go to Disease Detection"):
        st.session_state["page"] = "Disease Detection"
        st.rerun()

    st.markdown("---")
    predictions = find("predictions", {"user": st.session_state["user"]}, limit=3)
    disease_logs = find("disease_logs", {"user": st.session_state["user"]}, limit=3)

    st.markdown("**Recent Predictions**")
    for item in predictions:
        st.write(item)

    st.markdown("**Recent Disease Logs**")
    for item in disease_logs:
        st.write(item)


def show_disease_detection():
    st.header("Disease Detection")

    if st.button("Back to Dashboard"):
        st.session_state["page"] = "Dashboard"
        st.rerun()

    uploaded_file = st.file_uploader("Upload leaf image", type=["jpg", "jpeg", "png"])
    if uploaded_file:
        image = Image.open(uploaded_file).convert("RGB")
        st.image(image, caption="Uploaded leaf", use_column_width=True)

        if st.button("Analyze Disease"):
            result = predict_leaf_disease(image)
            st.json(result)

            insert("disease_logs", {
                "user": st.session_state["user"],
                "disease": result["disease"],
                "severity": result["severity"],
                "treatment": result["treatment"],
                "timestamp": datetime.utcnow(),
            })
            st.success("Disease log saved")


def show_price_prediction():
    st.header("Price Prediction")

    if st.button("Back to Dashboard"):
        st.session_state["page"] = "Dashboard"
        st.rerun()

    crop = st.selectbox("Crop", ["Rice", "Wheat", "Maize", "Cotton", "Sugarcane"])
    location = st.text_input("Location", "Karnataka")

    if st.button("Predict Price"):
        data = predict_price(crop, location)
        st.metric("Forecast Price", f"₹{data['predicted_price']}")
        st.line_chart(data["trend"])

        insert("predictions", {
            "user": st.session_state["user"],
            "type": "price",
            "crop": crop,
            "location": location,
            "predicted_price": data["predicted_price"],
            "trend": data["trend"],
            "timestamp": datetime.utcnow(),
        })
        st.success("Price prediction saved")


def show_crop_recommendation():
    st.header("Crop Recommendation")

    if st.button("Back to Dashboard"):
        st.session_state["page"] = "Dashboard"
        st.rerun()

    n = st.number_input("Soil Nitrogen (N)", min_value=0.0, max_value=100.0, value=30.0)
    p = st.number_input("Soil Phosphorus (P)", min_value=0.0, max_value=100.0, value=25.0)
    k = st.number_input("Soil Potassium (K)", min_value=0.0, max_value=100.0, value=25.0)
    temp = st.number_input("Temperature (°C)", min_value=0.0, max_value=50.0, value=26.0)
    humidity = st.number_input("Humidity (%)", min_value=0.0, max_value=100.0, value=70.0)
    rainfall = st.number_input("Rainfall (mm)", min_value=0.0, max_value=500.0, value=100.0)

    if st.button("Recommend Crop"):
        result = recommend_crop(n, p, k, temp, humidity, rainfall)
        st.json(result)

        insert("predictions", {
            "user": st.session_state["user"],
            "type": "crop_recommendation",
            "input": {"n": n, "p": p, "k": k, "temp": temp, "humidity": humidity, "rainfall": rainfall},
            "recommended_crop": result["recommended_crop"],
            "estimated_yield_qtl": result["estimated_yield_qtl"],
            "timestamp": datetime.utcnow(),
        })
        st.success("Recommendation saved")


def show_profit_calculation():
    st.header("Profit Calculator")

    if st.button("Back to Dashboard"):
        st.session_state["page"] = "Dashboard"
        st.rerun()

    area = st.number_input("Land area (acres)", min_value=0.1, value=1.0)
    investment = st.number_input("Investment (₹)", min_value=0.0, value=10000.0)
    predicted_price = st.number_input("Predicted price per quintal (₹)", min_value=0.0, value=3000.0)
    yield_qtl = st.number_input("Expected yield (quintals per acre)", min_value=0.1, value=45.0)

    if st.button("Calculate Profit"):
        p = calculate_profit(area, investment, yield_qtl, predicted_price)
        st.json(p)

        insert("predictions", {
            "user": st.session_state["user"],
            "type": "profit_calculation",
            "area": area,
            "investment": investment,
            "predicted_price": predicted_price,
            "yield_qtl": yield_qtl,
            "estimated_revenue": p["estimated_revenue"],
            "estimated_profit": p["estimated_profit"],
            "roi_percent": p["roi_percent"],
            "timestamp": datetime.utcnow(),
        })
        st.success("Profit calculation saved")


def main():
    if "user" not in st.session_state:
        st.session_state["user"] = None

    if not require_login():
        show_login()
        return

    st.sidebar.title("Smart Crop Analyzer")
    st.sidebar.write(f"Logged in as: {st.session_state['user']}")

    pages = ["Dashboard", "Disease Detection", "Price Prediction", "Crop Recommendation", "Profit Calculator", "Logout"]
    default_page = st.session_state.get("page", "Dashboard")
    default_index = pages.index(default_page) if default_page in pages else 0
    page = st.sidebar.radio("Navigate", pages, index=default_index)
    st.session_state["page"] = page

    if page == "Dashboard":
        show_dashboard()
    elif page == "Disease Detection":
        show_disease_detection()
    elif page == "Price Prediction":
        show_price_prediction()
    elif page == "Crop Recommendation":
        show_crop_recommendation()
    elif page == "Profit Calculator":
        show_profit_calculation()
    elif page == "Logout":
        st.session_state["user"] = None
        st.session_state["page"] = "Dashboard"
        st.rerun()


if __name__ == "__main__":
    main()
