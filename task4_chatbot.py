def get_reply(message: str) -> str:
    cleaned = message.strip().lower()

    if cleaned in {"hello", "hi", "hey"}:
        return "Hi!"
    elif cleaned in {"how are you", "how are you?"}:
        return "I'm fine, thanks!"
    elif cleaned in {"bye", "goodbye", "exit"}:
        return "Goodbye!"
    else:
        return "Sorry, I didn't understand that. Try 'hello', 'how are you', or 'bye'."


def run_chatbot() -> None:
    print("=== Basic Chatbot (type 'bye' to quit) ===")
    while True:
        user_input = input("You: ")
        reply = get_reply(user_input)
        print(f"Bot: {reply}")
        if user_input.strip().lower() in {"bye", "goodbye", "exit"}:
            break


if __name__ == "__main__":
    run_chatbot()