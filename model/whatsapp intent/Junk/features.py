import joblib
import pandas as pd

# =========================
# LOAD TRAINED MODEL
# =========================
model = joblib.load("models/whatsapp_intent_v1.joblib")

# =========================
# HARD GUARD CONFIG
# =========================

NON_BUSINESS_PATTERNS = [
    "friend", "bro", "bhai", "sis",
    "buddy", "just hi", "hello friend",
    "whats up", "wassup"
]

GENERIC_REPLIES = [
    "ok", "okay", "yes", "no", "hi", "hello",
    "hmm", "yo", "👍", "🙂"
]

SERVICE_KEYWORDS = [
    "price", "pricing", "cost", "demo",
    "service", "booking", "appointment",
    "need", "looking", "quotation"
]

GIBBERISH_VOWEL_RATIO = 0.35


# =========================
# HELPER FUNCTIONS
# =========================

def is_gibberish(text: str) -> bool:
    """
    Detect random / nonsense text using vowel ratio
    """
    clean = "".join(c for c in text.lower() if c.isalpha())
    if len(clean) < 5:
        return True

    vowels = sum(1 for c in clean if c in "aeiou")
    ratio = vowels / len(clean)

    return ratio < GIBBERISH_VOWEL_RATIO


def contains_service_intent(text: str) -> bool:
    return any(k in text for k in SERVICE_KEYWORDS)


# =========================
# MAIN PREDICT FUNCTION
# =========================

def predict(input_data):
    text = input_data.reply_text.lower().strip()

    # -------------------------
    # 1️⃣ HARD RULES (NO ML)
    # -------------------------

    # Gibberish detection
    if is_gibberish(text):
        return {
            "category": "cold",
            "confidence": 0.95,
            "reasons": ["gibberish_text"]
        }

    # Generic replies
    if text in GENERIC_REPLIES:
        return {
            "category": "cold",
            "confidence": 0.90,
            "reasons": ["generic_reply"]
        }

    # Social / non-business intent
    if any(p in text for p in NON_BUSINESS_PATTERNS):
        return {
            "category": "cold",
            "confidence": 0.90,
            "reasons": ["non_business_message"]
        }

    # -------------------------
    # 2️⃣ ML MODEL (CONTROLLED)
    # -------------------------

    X = pd.DataFrame([{
        "reply_text": input_data.reply_text,
        "reply_time_sec": input_data.reply_time_sec,
        "message_count": input_data.message_count
    }])

    pred = model.predict(X)[0]
    probs = model.predict_proba(X)[0]
    conf = float(max(probs))

    # -------------------------
    # 3️⃣ SAFETY OVERRIDES
    # -------------------------

    # If ML says qualified but no service intent → downgrade
    if pred == "qualified" and not contains_service_intent(text):
        return {
            "category": "unclear",
            "confidence": round(conf * 0.8, 2),
            "reasons": ["no_clear_service_intent"]
        }

    # Low confidence safeguard
    if conf < 0.55:
        return {
            "category": "unclear",
            "confidence": round(conf, 2),
            "reasons": ["low_confidence"]
        }

    # -------------------------
    # 4️⃣ FINAL RESULT
    # -------------------------

    return {
        "category": pred,
        "confidence": round(conf, 2),
        "reasons": ["ml_prediction"]
    }
