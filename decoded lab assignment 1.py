# Project 1: Rule-Based AI Chatbot
# DecodeLabs | Artificial Intelligence | Batch 2026

def chatbot():
    print("Bot: Hello! I am DecodeBot 🤖")
    print("Bot: Type 'bye' / 'exit' / 'quit' to stop.")
    print("Bot: You can ask me: hello, how are you, your name, help, etc.")
    print("-" * 50)

    while True:
        # PHASE 1: Input & Sanitization
        # HeLLo, HELLO, hello -> all become "hello"
        raw_input = input("You: ")
        clean_input = raw_input.lower().strip()

        # PHASE 2: Exit Commands - Continuous Loop Break
        if clean_input in ["bye", "exit", "quit", "goodbye"]:
            print("Bot: Goodbye! Thanks for chatting. 👋")
            break

        # PHASE 3: Rule-Based Logic - if-elif-else
        elif clean_input in ["hello", "hi", "hey", "assalam o alaikum", "salam"]:
            print("Bot: Hello! How are you? 😊")

        elif "how are you" in clean_input:
            print("Bot: I am great! Thanks for asking. How about you?")

        elif "your name" in clean_input or "who are you" in clean_input:
            print("Bot: I am DecodeBot, your Rule-Based AI Chatbot made in Python.")

        elif "what can you do" in clean_input or "help" in clean_input:
            print("Bot: I can chat with you! Try: hello, how are you, your name, joke, time, bye")

        elif "joke" in clean_input:
            print("Bot: Why did the computer go to the doctor? Because it had a virus! 😂")

        elif "ai" in clean_input or "artificial intelligence" in clean_input:
            print("Bot: AI is making machines think like humans. This bot is step 1 - Rule-Based AI.")

        elif "python" in clean_input:
            print("Bot: Python is the best language for AI and Chatbots!")

        elif "thank" in clean_input:
            print("Bot: You're welcome! Anytime. 😊")

        elif "weather" in clean_input:
            print("Bot: I can't check live weather yet, but in Bhimber it's usually sunny!")

        elif "creator" in clean_input or "made you" in clean_input:
            print("Bot: I was created by you as Project 1 at DecodeLabs!")

        # PHASE 4: Default / Fallback - If no rule matches
        else:
            print("Bot: Sorry, I didn't understand that. Try 'help' to see what I can do.")

# Run the chatbot
chatbot()