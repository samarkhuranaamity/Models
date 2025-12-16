from schema import ModelInput
from predict_intent import final_predict

print("=== WhatsApp Intent Model FINAL Test ===")
print("Type 'exit' to quit\n")

while True:
    reply_text = input("Enter WhatsApp message: ").strip()
    if reply_text.lower() == "exit":
        break

    try:
        reply_time_sec = int(input("Reply time (seconds after AI reply): ").strip())
        message_count = int(input("Message count: ").strip())
    except ValueError:
        print("❌ reply_time_sec and message_count must be numbers\n")
        continue

    input_data = ModelInput(
        reply_text=reply_text,
        reply_time_sec=reply_time_sec,
        message_count=message_count
    )

    result = final_predict(input_data)

    print("\n--- FINAL SYSTEM OUTPUT ---")
    print(f"Category  : {result['category']}")
    print(f"Confidence: {result['confidence']}")
    print(f"Source    : {result['source']}")
    print("---------------------------\n")
