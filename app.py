from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict, Optional

# Create FastAPI app
app = FastAPI(title="AI Content Moderation API")

# Input model
class TextIn(BaseModel):
    text: Optional[str] = None

# Simulated model (None means we’ll use fallback logic)
model = None

# Optional label mapping (for when you have a trained model)
LABEL_MAP = {
    0: "acceptable",
    1: "needs_review",
    2: "toxic"
}

@app.post("/predict")
def predict(payload: TextIn) -> Dict:
    text = payload.text or ""
    if not text:
        raise HTTPException(status_code=400, detail="text is required")
    
    # Fallback logic if no ML model is loaded
    if model is None:
        low = text.lower()
        
        # 1️⃣ Toxic language detection
        toxic_words = ["idiot", "hate", "die", "stupid", "toxic", "offensive", "kill", "damn", "hell"]
        if any(bad in low for bad in toxic_words):
            category = "toxic"
            confidence = 0.95
        # 2️⃣ Spam or promotional content
        elif "http" in low or "buy now" in low or "click here" in low or "www." in low:
            category = "needs_review"
            confidence = 0.85
        # 3️⃣ Uncertain or questionable content
        elif any(word in low for word in ["maybe", "questionable", "review", "unsure", "might", "possibly"]):
            category = "needs_review"
            confidence = 0.70
        # 4️⃣ Borderline words
        elif any(word in low for word in ["dumb", "crazy", "weird", "strange", "annoying"]):
            category = "needs_review"
            confidence = 0.75
        # 5️⃣ Default to acceptable
        else:
            category = "acceptable"
            confidence = 0.8
        
        return {"category": category, "confidence": confidence}
    
    # If a trained model exists, use it
    probs = model.predict_proba([text])[0]
    pred = int(model.predict([text])[0])
    confidence = float(max(probs))
    category = LABEL_MAP.get(pred, "needs_review")
    return {"category": category, "confidence": round(confidence, 4)}


# Run the FastAPI app when executed directly
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
