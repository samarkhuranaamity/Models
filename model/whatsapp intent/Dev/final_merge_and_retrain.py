import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
import joblib
import os

# =========================
# LOAD DATASETS (ALL THREE)
# =========================
df_base = pd.read_csv("data/whatsapp_intent_train.csv")
df_spam = pd.read_csv("data/whatsapp_intent_sms_spam.csv")
df_qualified = pd.read_csv("data/whatsapp_intent_qualified.csv")

# =========================
# FORCE SCHEMA
# =========================
COLUMNS = ["reply_text", "reply_time_sec", "message_count", "label"]
df_base = df_base[COLUMNS]
df_spam = df_spam[COLUMNS]
df_qualified = df_qualified[COLUMNS]

# =========================
# MERGE
# =========================
df = pd.concat([df_base, df_spam, df_qualified], ignore_index=True)

# =========================
# CLEAN
# =========================
df = df.dropna()
df = df.sample(frac=1, random_state=42).reset_index(drop=True)

print("\nFINAL DATASET SIZE:", df.shape)
print("\nLABEL DISTRIBUTION:")
print(df["label"].value_counts())

# =========================
# TRAIN / TEST SPLIT
# =========================
X = df[["reply_text", "reply_time_sec", "message_count"]]
y = df["label"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# =========================
# PIPELINE
# =========================
preprocessor = ColumnTransformer([
    ("text", TfidfVectorizer(
        ngram_range=(1, 2),
        min_df=2,
        max_features=500
    ), "reply_text"),
    ("num", StandardScaler(), ["reply_time_sec", "message_count"])
])

model = Pipeline([
    ("prep", preprocessor),
    ("clf", LogisticRegression(
        max_iter=1500,
        class_weight="balanced"
    ))
])

# =========================
# TRAIN
# =========================
model.fit(X_train, y_train)

# =========================
# EVALUATE
# =========================
y_pred = model.predict(X_test)
print("\n=== CLASSIFICATION REPORT ===")
print(classification_report(y_test, y_pred))

# =========================
# SAVE
# =========================
os.makedirs("models", exist_ok=True)
joblib.dump(model, "models/whatsapp_intent_v3.joblib")

print("\n✅ Model saved as models/whatsapp_intent_v3.joblib")
