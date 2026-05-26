import pandas as pd
import pickle

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# =========================================================
# LOAD CSV DATASET
# =========================================================

df = pd.read_csv("spam.csv", encoding="latin-1")

# =========================================================
# KEEP ONLY REQUIRED COLUMNS
# =========================================================

# Rename columns if dataset has default spam dataset format
# Example:
# v1 = label
# v2 = message

if "v1" in df.columns and "v2" in df.columns:
    df = df.rename(columns={
        "v1": "label",
        "v2": "text"
    })

# Keep only needed columns
df = df[["label", "text"]]

# =========================================================
# REMOVE EMPTY VALUES
# =========================================================

df.dropna(inplace=True)

# =========================================================
# CONVERT LABELS TO NUMBERS
# ham = 0
# spam = 1
# =========================================================

df["label"] = df["label"].map({
    "ham": 0,
    "spam": 1
})

# =========================================================
# FEATURES AND LABELS
# =========================================================

X = df["text"]
y = df["label"]

# =========================================================
# TF-IDF VECTORIZATION
# =========================================================

vectorizer = TfidfVectorizer(
    stop_words="english",
    lowercase=True
)

X_vectorized = vectorizer.fit_transform(X)

# =========================================================
# TRAIN TEST SPLIT
# =========================================================

X_train, X_test, y_train, y_test = train_test_split(
    X_vectorized,
    y,
    test_size=0.2,
    random_state=42
)

# =========================================================
# LOGISTIC REGRESSION MODEL
# =========================================================

model = LogisticRegression(max_iter=1000)

# Train model
model.fit(X_train, y_train)

# =========================================================
# MODEL ACCURACY
# =========================================================

y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)

print(f"Accuracy: {accuracy * 100:.2f}%")

# =========================================================
# SAVE MODEL
# =========================================================

pickle.dump(model, open("spam_model.pkl", "wb"))

# =========================================================
# SAVE VECTORIZER
# =========================================================

pickle.dump(vectorizer, open("vectorizer.pkl", "wb"))

print("✅ New Spamora AI model trained successfully!")
print("✅ spam_model.pkl saved")
print("✅ vectorizer.pkl saved")
