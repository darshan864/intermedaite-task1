import nltk
import random
import string

from nltk.chat.util import Chat, reflections

# Download NLTK data (only needed once)
# nltk.download('punkt')

# Define a list of pairs for pattern matching
pairs = [
    [
        r"hi|hello|hey",
        ["Hello!", "Hi there!", "Hey! How can I help you?"]
    ],
    [
        r"what is your name?",
        ["I'm a simple AI chatbot.", "They call me ChatBot!"]
    ],
    [
        r"how are you ?",
        ["I'm doing well, thank you!", "All good here. How about you?"]
    ],
    [
        r"(.*) your name?",
        ["You can call me ChatBot.", "I'm just a bot with no real name."]
    ],
    [
        r"(.*) help (.*)",
        ["Sure, I'm here to help!", "Tell me how I can assist you."]
    ],
    [
        r"bye|exit|quit",
        ["Goodbye!", "See you later!", "Bye! Take care!"]
    ],
    [
        r"(.*)",
        ["I see.", "Interesting...", "Can you tell me more?", "Let's talk about something else."]
    ]
]

# Create and start the chatbot
def chatbot():
    print("🤖 ChatBot: Hello! Type 'exit' to end the conversation.")
    chat = Chat(pairs, reflections)
    chat.converse()

# Start chatbot
chatbot()
