def rule_based_classify(text: str):
    t = text.lower().strip()

    # Identity / social checks
    identity_patterns = [
        "am i talking", "who is this", "are you", "is this",
        "who am i talking to", "are you there"
    ]

    greetings = [
        "hi", "hello", "hii", "hey", "bro", "bhai",
        "good morning", "good evening"
    ]

    # Pure noise
    if len(t) <= 3:
        return "cold", 0.95

    if any(p in t for p in identity_patterns):
        return "cold", 0.95

    if t in greetings:
        return "cold", 0.90

    # Clear business keywords → skip rules, go ML
    business_keywords = [
        "price", "pricing", "cost", "demo", "quotation",
        "plans", "charges", "buy", "purchase", "service"
    ]

    if any(k in t for k in business_keywords):
        return None, None  # let ML decide

    # Otherwise unclear
    return "unclear", 0.60
