from pathlib import Path
import joblib
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

model = joblib.load(Path(__file__).parent.parent / "model" / "model.joblib")
app = FastAPI(title="Détecteur de spam SMS")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

class Message(BaseModel):
    text: str = Field(min_length=1, max_length=2000)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict")
def predict(message: Message):
    proba = dict(zip(model.classes_, model.predict_proba([message.text])[0]))
    spam = float(proba["spam"])
    return {"label": "spam" if spam >= 0.5 else "ham", "spam_probability": round(spam, 4)}

@app.get("/")
def home():
    return {"message": "API de détection de spam SMS", "documentation": "/docs"}
