import pandas as pd
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score
import joblib

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

print("=== AI Incident Classifier — Model Training ===\n")

# ── 1. Load data ──────────────────────────────────────────────
df = pd.read_csv(os.path.join(BASE_DIR, "data", "incidents.csv"))
print(f"Loaded {len(df)} tickets\n")

# ── 2. Prepare inputs and outputs ────────────────────────────
X = df["text"]
y_category = df["category"]
y_priority = df["priority"]

# ── 3. Split into training and test data ──────────────────────
X_train, X_test, yc_train, yc_test, yp_train, yp_test = train_test_split(
    X, y_category, y_priority,
    test_size=0.2,
    random_state=42
)

print(f"Training on {len(X_train)} tickets")
print(f"Testing on  {len(X_test)} tickets\n")

# ── 4. TF-IDF: convert text into numbers ─────────────────────
vectorizer = TfidfVectorizer(
    max_features=500,
    ngram_range=(1, 2),
    stop_words="english"
)

X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec  = vectorizer.transform(X_test)

print(f"Vocabulary size: {len(vectorizer.vocabulary_)} unique word patterns\n")

# ── 5. Train category model ───────────────────────────────────
print("Training category model...")
cat_model = LogisticRegression(max_iter=1000, random_state=42)
cat_model.fit(X_train_vec, yc_train)

cat_predictions = cat_model.predict(X_test_vec)
cat_accuracy = accuracy_score(yc_test, cat_predictions)
print(f"Category accuracy: {cat_accuracy:.1%}\n")
print("Category breakdown:")
print(classification_report(yc_test, cat_predictions))

# ── 6. Train priority model ───────────────────────────────────
print("Training priority model...")
pri_model = LogisticRegression(max_iter=1000, random_state=42)
pri_model.fit(X_train_vec, yp_train)

pri_predictions = pri_model.predict(X_test_vec)
pri_accuracy = accuracy_score(yp_test, pri_predictions)
print(f"Priority accuracy: {pri_accuracy:.1%}\n")
print("Priority breakdown:")
print(classification_report(yp_test, pri_predictions))

# ── 7. Save models ────────────────────────────────────────────
ml_dir = os.path.join(BASE_DIR, "ml")
os.makedirs(ml_dir, exist_ok=True)
joblib.dump(vectorizer,  os.path.join(ml_dir, "vectorizer.pkl"))
joblib.dump(cat_model,   os.path.join(ml_dir, "category_model.pkl"))
joblib.dump(pri_model,   os.path.join(ml_dir, "priority_model.pkl"))

print("Models saved:")
print(f"  {os.path.join(ml_dir, 'vectorizer.pkl')}")
print(f"  {os.path.join(ml_dir, 'category_model.pkl')}")
print(f"  {os.path.join(ml_dir, 'priority_model.pkl')}")

# ── 8. Live prediction test ───────────────────────────────────
print("\n=== Live prediction test ===")
test_tickets = [
    "VPN not connecting after password reset",
    "Laptop screen cracked and won't turn on",
    "Suspicious email with attachment received",
    "User locked out of their account",
    "Microsoft Teams crashing on every launch",
]

for ticket in test_tickets:
    vec = vectorizer.transform([ticket])
    category = cat_model.predict(vec)[0]
    priority = pri_model.predict(vec)[0]
    print(f"  '{ticket}'")
    print(f"   → Category: {category} | Priority: {priority}\n")