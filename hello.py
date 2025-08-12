import json
import datetime
import os

MEMORY_FILE = "chatbot_memory.json"

def load_memory():
    """Load saved data from file or start fresh."""
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "r") as f:
            return json.load(f)
    else:
        # Initialize with some default responses
        return {
            "responses": {
                "hello": "Hi! How are you?",
                "hi": "Hello there!",
                "how are you": "I'm fine, thanks! How about you?",
                "your name": "I'm SmartBot, your chat buddy.",
                "what can you do": "I can chat with you and remember what you teach me.",
                "time": "",  # placeholder for time response
                "date": ""   # placeholder for date response
            }
        }

def save_memory(data):
    """Save data to file."""
    with open(MEMORY_FILE, "w") as f:
        json.dump(data, f)

def get_time():
    return datetime.datetime.now().strftime("%H:%M:%S")

def get_date():
    return datetime.datetime.now().strftime("%Y-%m-%d")

def main():
    print("🤖 Hi! I'm SmartBot. Type 'bye' to exit.")
    memory = load_memory()
    responses = memory["responses"]

    while True:
        user = input("You: ").lower().strip()

        if user == "bye":
            save_memory(memory)
            print("SmartBot: Bye! I’ll remember our chat.")
            break

        # Special date/time responses
        if "time" in user:
            print(f"SmartBot: The current time is {get_time()}")
            continue
        if "date" in user:
            print(f"SmartBot: Today is {get_date()}")
            continue

        # Teach new question-answer pairs
        if user.startswith("learn "):
            try:
                question, answer = user.replace("learn ", "").split(":", 1)
                question = question.strip()
                answer = answer.strip()
                responses[question] = answer
                print(f"SmartBot: Got it! I'll remember that '{question}' means '{answer}'.")
            except ValueError:
                print("SmartBot: Please use the format learn question:answer")
            continue

        # Show learned questions
        if user == "what do you remember":
            if responses:
                print("SmartBot: Here are the questions I know:")
                for q in responses:
                    print(f"- {q}")
            else:
                print("SmartBot: I don't remember anything yet.")
            continue

        # Check if input matches any known question keyword
        found = False
        for q in responses:
            if q in user:
                # If response is empty string (like for time/date keys), handle separately
                if q == "time":
                    print(f"SmartBot: The current time is {get_time()}")
                elif q == "date":
                    print(f"SmartBot: Today is {get_date()}")
                else:
                    print(f"SmartBot: {responses[q]}")
                found = True
                break

        if not found:
            print("SmartBot: I don't know about that. You can teach me by typing 'learn question:answer'.")

if __name__ == "__main__":
    main()
