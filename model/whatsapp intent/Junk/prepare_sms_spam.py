import pandas as pd
import os

# =========================
# LOAD HF DATASET
# =========================
df = pd.read_parquet(
    "hf://datasets/ucirvine/sms_spam/plain_text/train-00000-of-00001.parquet"
)

# DEBUG: print columns (once)
print("Columns:", df.columns.tolist())
# Expected: ['sms', 'label']

# =========================
# RENAME COLUMNS
# =========================
df = df.rename(columns={
    "sms": "reply_text",
    "label": "hf_label"
})

# =========================
# MAP LABELS TO YOUR SYSTEM
# =========================
# hf_label: 1 = spam, 0 = ham
# spam -> cold
# ham  -> unclear (NOT qualified)
df["label"] = df["hf_label"].apply(
    lambda x: "cold" if x == 1 else "unclear"
)

# =========================
# ADD REQUIRED FIELDS
# =========================
df["reply_time_sec"] = 999
df["message_count"] = 1

# =========================
# KEEP ONLY REQUIRED COLUMNS
# =========================
df = df[[
    "reply_text",
    "reply_time_sec",
    "message_count",
    "label"
]]

# =========================
# CLEAN DATA
# =========================
# Remove very long messages (not WhatsApp-like)
df = df[df["reply_text"].str.len() < 200]

# Sample (important: don’t dump all)
df = df.sample(n=200, random_state=42)

# =========================
# SAVE
# =========================
os.makedirs("data", exist_ok=True)

df.to_csv(
    "data/whatsapp_intent_sms_spam.csv",
    index=False
)

print("✅ CREATED: data/whatsapp_intent_sms_spam.csv")
print(df["label"].value_counts())
