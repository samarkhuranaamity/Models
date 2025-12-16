import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import FeatureUnion
from sklearn.preprocessing import StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import FunctionTransformer
import joblib

# Load data
df = pd.read_csv("data/whatsapp_intent_train.csv")

X = df[["reply_text", "reply_time_sec", "message_count"]]
y = df["label"]

# Text pipeline
text_pipeline = Pipeline([
    ("tfidf", TfidfVectorizer(
        ngram_range=(1,2),
        min_df=2,
        max_features=300
    ))
])

# Numeric pipeline
num_pipeline = Pipeline([
    ("scaler", StandardScaler())
])

preprocessor = ColumnTransformer([
    ("text", text_pipeline, "reply_text"),
    ("num", num_pipeline, ["reply_time_sec", "message_count"])
])

model = Pipeline([
    ("preprocess", preprocessor),
    ("clf", LogisticRegression(
        multi_class="multinomial",
        max_iter=1000,
        class_weight="balanced"
    ))
])

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Train
model.fit(X_train, y_train)

# Evaluate
y_pred = model.predict(X_test)
print(classification_report(y_test, y_pred))

# Save
joblib.dump(model, "models/whatsapp_intent_v1.joblib")
