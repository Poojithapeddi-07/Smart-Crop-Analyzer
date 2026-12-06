# Smart Crop Analyzer

AI-powered agriculture assistant for Indian farmers.

## Features
- Crop disease detection from leaf images
- Market price prediction per crop/location
- Crop recommendation based on soil/weather
- Profit estimation tool
- Session based Streamlit UI + MongoDB persistence

## Run
1. python -m venv .venv
2. .venv\Scripts\activate
3. pip install -r requirements.txt
4. set MONGO_URI="your_uri"
5. streamlit run app.py

## Project layout
- `app.py` (Streamlit UI)
- `models/` (prediction model stubs)
- `utils/db.py` (MongoDB integration)
- `utils/auth.py` (simplified auth)
- `utils/profit.py` (calc functions)

## Notes
- model implementations are placeholders; plug in your training pipeline.
- use realistic datasets and retrain models for production.
