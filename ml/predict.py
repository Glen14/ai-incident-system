import joblib
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

vectorizer     = joblib.load(os.path.join(BASE_DIR, "ml", "vectorizer.pkl"))
category_model = joblib.load(os.path.join(BASE_DIR, "ml", "category_model.pkl"))
priority_model = joblib.load(os.path.join(BASE_DIR, "ml", "priority_model.pkl"))

def predict_ticket(text: str) -> dict:
    """
    Given a ticket description, return predicted category and priority.
    This is the function FastAPI will call in Phase 4.
    """
    vec = vectorizer.transform([text])
    category = category_model.predict(vec)[0]
    priority = priority_model.predict(vec)[0]
    cat_confidence = category_model.predict_proba(vec).max()

    return {
        "category": category,
        "priority": priority,
        "confidence": round(float(cat_confidence) * 100, 1)
    }

if __name__ == "__main__":
    samples = [
        "Cannot connect to VPN from home",
        "Ransomware detected on my computer",
        "Need access to the new project folder",
    ]
    for s in samples:
        result = predict_ticket(s)
        print(f"Ticket: {s}")
        print(f"Result: {result}\n")