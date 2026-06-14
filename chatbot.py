import datetime

# Knowledge Base
knowledge_base = {
    "python": "Python is a high-level programming language used for web development, AI, data science, and more.",
    "ai": "Artificial Intelligence is the simulation of human intelligence in machines.",
    "machine learning": "Machine Learning is a branch of AI that enables systems to learn from data.",
    "chatbot": "A chatbot is a software application that simulates human conversation."
}

# Intent Patterns and Responses
responses = {
    "greeting": ["hello", "hi", "hey", "good morning", "good evening"],
    "help": ["help", "assist", "support"],
    "bye": ["bye", "goodbye", "exit", "quit"],
    "small_talk": ["how are you", "what's up", "how is it going"]
}

# Function to log conversation
def log_conversation(user_msg, bot_msg):
    with open("chat_history.txt", "a") as file:
        timestamp = datetime.datetime.now()
        file.write(f"\n[{timestamp}]")
        file.write(f"\nUser: {user_msg}")
        file.write(f"\nBot: {bot_msg}\n")

# Function to get response
def get_response(user_input):
    user_input = user_input.lower()

    # Greeting Intent
    for word in responses["greeting"]:
        if word in user_input:
            return "Hello! How can I help you today?"

    # Help Intent
    for word in responses["help"]:
        if word in user_input:
            return ("I can answer questions about Python, AI, "
                    "Machine Learning, and Chatbots.")

    # Small Talk Intent
    for word in responses["small_talk"]:
        if word in user_input:
            return "I'm doing great! Thanks for asking."

    # Knowledge Base Search
    for topic in knowledge_base:
        if topic in user_input:
            return knowledge_base[topic]

    # Bye Intent
    for word in responses["bye"]:
        if word in user_input:
            return "Goodbye! Have a nice day."

    return "Sorry, I don't understand that. Try asking something else."

# Main Chat Loop
print("=== Rule-Based Chatbot ===")
print("Type 'bye' to exit.\n")

while True:
    user_input = input("You: ")

    bot_response = get_response(user_input)

    print("Bot:", bot_response)

    log_conversation(user_input, bot_response)

    if user_input.lower() in ["bye", "exit", "quit", "goodbye"]:
        break