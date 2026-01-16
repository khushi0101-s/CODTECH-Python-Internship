import nltk
from nltk.chat.util import Chat, reflections

pairs = [
    ["hi|hello", ["Hello! How can I help you today?"]],
    ["what is python", ["Python is a popular programming language."]],
    ["what is machine learning", ["Machine learning allows systems to learn from data."]],
    ["what is your name", ["I am a chatbot built using Python and NLP."]],
    ["bye", ["Goodbye! Have a great day."]]
]

chatbot = Chat(pairs, reflections)

print("Chatbot is running. Type 'bye' to exit.")
chatbot.converse()
