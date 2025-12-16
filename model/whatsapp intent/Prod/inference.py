import pandas as pd
import joblib

model = joblib.load("models/whatsapp_intent_v1.joblib")

def predict(input_data):
    # Create DataFrame with SAME columns as training
    X = pd.DataFrame([{
        "reply_text": input_data.reply_text,
        "reply_time_sec": input_data.reply_time_sec,
        "message_count": input_data.message_count
    }])

    pred = model.predict(X)[0]
    conf = float(max(model.predict_proba(X)[0]))

    return {
        "category": pred,
        "confidence": round(conf, 2),
        "reasons": []
    }
