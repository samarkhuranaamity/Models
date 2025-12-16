from rules import rule_based_classify
from inference import predict as ml_predict


BUSINESS_KEYWORDS = [
    "price", "pricing", "cost", "demo",
    "quotation", "quote", "plans",
    "charges", "buy", "purchase", "service"
]


def final_predict(input_data):
    text = input_data.reply_text.lower().strip()

    # =========================
    # STEP 1: RULE ENGINE
    # =========================
    rule_label, rule_conf = rule_based_classify(text)
    if rule_label is not None:
        return {
            "category": rule_label,
            "confidence": rule_conf,
            "source": "rule"
        }

    # =========================
    # STEP 2: ML MODEL
    # =========================
    ml_result = ml_predict(input_data)

    # =========================
    # STEP 3: SAFETY DOWNGRADE
    # =========================
    has_business_keyword = any(k in text for k in BUSINESS_KEYWORDS)

    if (
        ml_result["category"] == "qualified"
        and ml_result["confidence"] < 0.70
        and not has_business_keyword
    ):
        return {
            "category": "unclear",
            "confidence": ml_result["confidence"],
            "source": "ml_downgraded"
        }

    # =========================
    # FINAL OUTPUT
    # =========================
    return {
        "category": ml_result["category"],
        "confidence": ml_result["confidence"],
        "source": "ml"
    }
