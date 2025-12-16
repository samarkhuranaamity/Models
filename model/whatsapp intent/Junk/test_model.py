from schema import ModelInput
from model import create_model
from inference import predict
from features import extract_features

model = create_model()

tests = [
    {
        "reply_text": "I am looking for pricing and demo for your services",
        "reply_time_sec": 120,
        "message_count": 1
    },
    {
        "reply_text": "pricing?",
        "reply_time_sec": 300,
        "message_count": 1
    },
    {
        "reply_text": "ok",
        "reply_time_sec": 600,
        "message_count": 1
    }
]

for t in tests:
    inp = ModelInput(**t)
    features = extract_features(inp)
    out = predict(model, inp, features)
    print("INPUT:", t)
    print("OUTPUT:", out)
    print("-" * 40)
