from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ml.predict import predict_ticket
from backend.database import save_prediction, get_all_predictions, get_stats

app = FastAPI(
    title="AI Incident Classifier",
    description="Predicts category and priority of IT support tickets",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class TicketRequest(BaseModel):
    text: str

class TicketResponse(BaseModel):
    text: str
    category: str
    priority: str
    confidence: float


@app.get("/")
def root():
    return {"status": "running", "message": "AI Incident Classifier is live"}


@app.post("/predict", response_model=TicketResponse)
def predict(ticket: TicketRequest):
    if not ticket.text.strip():
        raise HTTPException(status_code=400, detail="Ticket text cannot be empty")

    result = predict_ticket(ticket.text)

    # Save to database every time a prediction is made
    save_prediction(
        text=ticket.text,
        category=result["category"],
        priority=result["priority"],
        confidence=result["confidence"]
    )

    return TicketResponse(
        text=ticket.text,
        category=result["category"],
        priority=result["priority"],
        confidence=result["confidence"]
    )


@app.post("/predict/batch")
def predict_batch(tickets: list[TicketRequest]):
    if len(tickets) > 50:
        raise HTTPException(status_code=400, detail="Max 50 tickets per batch")

    results = []
    for ticket in tickets:
        result = predict_ticket(ticket.text)
        save_prediction(
            text=ticket.text,
            category=result["category"],
            priority=result["priority"],
            confidence=result["confidence"]
        )
        results.append({
            "text": ticket.text,
            "category": result["category"],
            "priority": result["priority"],
            "confidence": result["confidence"]
        })

    return {"count": len(results), "predictions": results}


@app.get("/history")
def history():
    """Returns all past predictions stored in the database."""
    rows = get_all_predictions()
    return {
        "count": len(rows),
        "predictions": [
            {
                "id":         r[0],
                "text":       r[1],
                "category":   r[2],
                "priority":   r[3],
                "confidence": r[4],
                "created_at": str(r[5])
            }
            for r in rows
        ]
    }


@app.get("/stats")
def stats():
    """Returns summary stats — used by the dashboard in Phase 6."""
    return get_stats()