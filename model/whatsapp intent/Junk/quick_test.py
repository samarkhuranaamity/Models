from inference import predict
from schema import ModelInput

tests = [
    ModelInput(
        reply_text="I want pricing and demo for your service",
        reply_time_sec=120,
        message_count=1
    ),
    ModelInput(
        reply_text="pricing?",
        reply_time_sec=300,
        message_count=1
    ),
    ModelInput(
        reply_text="ok",
        reply_time_sec=600,
        message_count=1
    )
]

for t in tests:
    print(predict(t))
