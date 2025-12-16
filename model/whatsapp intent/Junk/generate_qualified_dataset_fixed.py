import pandas as pd
import random
import os

NUM_SAMPLES = 1000
OUTPUT = "data/whatsapp_intent_qualified.csv"

sentences = [
    "I want pricing details for your service",
    "Can you share the cost and plans?",
    "I am interested in a demo of your product",
    "Please tell me the price for your services",
    "I want to know your service charges",
    "Can you provide quotation for your services?",
    "I am looking for a demo and pricing",
    "Please share cost and onboarding process",
    "I want to book a demo call",
    "Can you explain your service packages?",
    "I need pricing for website development",
    "How much do you charge for your services?",
    "I am interested in your business solution",
    "Can you send me your pricing structure?",
    "Please provide quotation and timeline",
    "I need a demo for your software",
    "Looking for pricing and features",
    "I am interested in your paid plans",
    "How can I book a demo?",
    "I am planning to buy your service",
    "I want pricing for WhatsApp automation",
    "How much does your automation service cost?",
    "I need a demo of your WhatsApp solution",
    "Can you share pricing for monthly plans?",
    "I am interested in enterprise pricing"
]

rows = []
for _ in range(NUM_SAMPLES):
    rows.append({
        "reply_text": random.choice(sentences),
        "reply_time_sec": random.choice([60, 90, 120, 150, 180]),
        "message_count": 1,
        "label": "qualified"
    })

df = pd.DataFrame(rows)

os.makedirs("data", exist_ok=True)
df.to_csv(OUTPUT, index=False)

print("✅ QUALIFIED DATASET GENERATED")
print("Rows:", len(df))
print("Columns:", df.columns.tolist())
