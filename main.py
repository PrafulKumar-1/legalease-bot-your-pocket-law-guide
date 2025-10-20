import nltk
import random

# Download necessary NLTK data (only needs to be done once)
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

try:
    nltk.data.find('corpora/wordnet')
except LookupError:
    nltk.download('wordnet')

# Define legal knowledge base (simplified)
legal_knowledge = {
    "starting a business": [
        "You need to register your business name.",
        "Consider the legal structure: sole proprietorship, partnership, LLC, etc.",
        "Obtain necessary licenses and permits.",
        "Comply with tax regulations."
    ],
    "contracts": [
        "A contract requires offer, acceptance, and consideration.",
        "Contracts should be in writing to be enforceable.",
        "Read all contract terms carefully before signing.",
        "Seek legal advice if you don't understand a contract."
    ],
    "intellectual property": [
        "Protect your trademarks, patents, and copyrights.",
        "Consider registering your trademarks.",
        "Copyright protects original works of authorship.",
        "Patents protect inventions."
    ],
    "employment law": [
        "Comply with minimum wage laws.",
        "Provide a safe working environment.",
        "Avoid discrimination in hiring and employment practices.",
        "Understand employee rights and responsibilities."
    ],
    "data privacy": [
        "Collect only necessary data.",
        "Protect personal data from unauthorized access.",
        "Comply with data privacy regulations (e.g., GDPR, CCPA).",
        "Have a clear privacy policy."
    ]
}

# Define greeting and goodbye messages
greetings = ["Hello!", "Hi there!", "Good day!", "Greetings!"]
goodbyes = ["Goodbye!", "See you later!", "Farewell!", "Have a great day!"]

# Function to respond to user input
def respond(user_input):
    user_input = user_input.lower()
    sentences = nltk.sent_tokenize(user_input)
    words = []
    for sentence in sentences:
        words.extend(nltk.word_tokenize(sentence))

    # Check for greetings
    for word in words:
        if word in [x.lower() for x in greetings]:
            return random.choice(greetings)

    # Check for keywords in user input
    for topic, responses in legal_knowledge.items():
        if topic in user_input:
            return random.choice(responses)

    # Check for goodbyes
    for word in words:
        if word in [x.lower() for x in goodbyes]:
            return random.choice(goodbyes)

    # If no match, provide a default response
    return "I'm sorry, I don't have information on that topic. Please try rephrasing your question or ask about starting a business, contracts, intellectual property, employment law, or data privacy."

# Example usage (no user input required)
example_questions = [
    "Hi, I want to start a business.",
    "Tell me about contracts.",
    "What about employment law?",
    "Goodbye!",
    "What is the weather like today?"
]

for question in example_questions:
    response = respond(question)
    print(f"Question: {question}")
    print(f"Answer: {response}")
    print("-" * 20)