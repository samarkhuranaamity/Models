import sys
from schema import ModelInput
from predict_intent import final_predict


def handle_message(text: str):
    data = ModelInput(
        reply_text=text,
        reply_time_sec=2,
        message_count=1
    )
    return final_predict(data)


if __name__ == "__main__":
    # If message passed as argument (from .bat)
    if len(sys.argv) > 1:
        text = " ".join(sys.argv[1:])
        print(handle_message(text))
    else:
        # Interactive mode
        print("WhatsApp Intent Engine v1")
        print("Type 'exit' to quit\n")

        while True:
            msg = input("intent> ").strip()
            if msg.lower() in ["exit", "quit"]:
                break
            print(handle_message(msg))
