"""MindBloom - local NLP API.   Run:  uvicorn app:app --reload --port 8001
POST /analyze  {"text": "journal entry..."}  ->  emotions (top 3) + stress"""
import joblib
from fastapi import FastAPI
from pydantic import BaseModel

emo = joblib.load("emotion_model.joblib")
stress = joblib.load("stress_model.joblib")
app = FastAPI(title="MindBloom NLP")

class Entry(BaseModel):
    text: str

@app.post("/analyze")
def analyze(entry: Entry):
    e_probs = emo["clf"].predict_proba(emo["vec"].transform([entry.text]))[0]
    top = sorted(zip(emo["labels"], e_probs), key=lambda x: -x[1])[:3]
    s_prob = float(stress["clf"].predict_proba(stress["vec"].transform([entry.text]))[0][1])
    return {
        "emotions": [{"label": l, "score": round(float(p), 3)} for l, p in top],
        "stress": {"label": "stress" if s_prob >= 0.5 else "not stress", "score": round(s_prob, 3)},
    }
