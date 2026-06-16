import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

DB_CONFIG = {
    "host":     os.getenv("DB_HOST", "localhost"),
    "port":     int(os.getenv("DB_PORT", 5432)),
    "database": os.getenv("DB_NAME", "incident_db"),
    "user":     os.getenv("DB_USER", "postgres"),
    "password": os.getenv("DB_PASSWORD", ""),
}

def get_connection():
    """Opens and returns a database connection."""
    return psycopg2.connect(**DB_CONFIG)


def save_prediction(text: str, category: str, priority: str, confidence: float):
    """
    Saves one prediction result to the database.
    Called automatically every time /predict is hit.
    """
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            """
            INSERT INTO predictions (ticket_text, category, priority, confidence)
            VALUES (%s, %s, %s, %s)
            """,
            (text, category, priority, confidence)
        )
        conn.commit()
        cursor.close()
    except Exception as e:
        print(f"Database error: {e}")
    finally:
        if conn:
            conn.close()


def get_all_predictions():
    """Returns all stored predictions, newest first."""
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            """
            SELECT id, ticket_text, category, priority, confidence, created_at
            FROM predictions
            ORDER BY created_at DESC
            """
        )
        rows = cursor.fetchall()
        cursor.close()
        return rows
    except Exception as e:
        print(f"Database error: {e}")
        return []
    finally:
        if conn:
            conn.close()


def get_stats():
    """Returns summary stats for the dashboard in Phase 6."""
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor()

        # Total tickets processed
        cursor.execute("SELECT COUNT(*) FROM predictions")
        total = cursor.fetchone()[0]

        # Count per category
        cursor.execute(
            "SELECT category, COUNT(*) FROM predictions GROUP BY category ORDER BY COUNT(*) DESC"
        )
        by_category = cursor.fetchall()

        # Count per priority
        cursor.execute(
            "SELECT priority, COUNT(*) FROM predictions GROUP BY priority ORDER BY COUNT(*) DESC"
        )
        by_priority = cursor.fetchall()

        # Average confidence
        cursor.execute("SELECT ROUND(AVG(confidence)::numeric, 1) FROM predictions")
        avg_confidence = cursor.fetchone()[0]

        cursor.close()
        return {
            "total": total,
            "by_category": by_category,
            "by_priority": by_priority,
            "avg_confidence": float(avg_confidence) if avg_confidence else 0
        }
    except Exception as e:
        print(f"Database error: {e}")
        return {}
    finally:
        if conn:
            conn.close()