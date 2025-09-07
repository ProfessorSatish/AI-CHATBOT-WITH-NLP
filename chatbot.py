import nltk
import random
import datetime
from nltk.chat.util import Chat, reflections
from nltk.corpus import wordnet

# Download necessary NLTK data (only needs to be done once)
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')
try:
    nltk.data.find('corpora/wordnet')
except LookupError:
    nltk.download('wordnet')
try:
    nltk.data.find('taggers/averaged_perceptron_tagger')
except LookupError:
    nltk.download('averaged_perceptron_tagger')

# 🔹 Helper Functions
def get_meaning(word):
    syns = wordnet.synsets(word)
    if syns:
        return syns[0].definition()
    return "Sorry, I couldn't find the meaning."

def calculate(expression):
    try:
        return f"The answer is: {eval(expression)}"
    except:
        return "Sorry, I couldn’t calculate that."

def get_time():
    return f"The current time is {datetime.datetime.now().strftime('%H:%M:%S')}"

def get_joke():
    return random.choice([
        "Why don’t scientists trust atoms? Because they make up everything!",
        "I told my computer I needed a break, and it said: 'No problem, I’ll go to sleep.'",
        "Why was the math book sad? Because it had too many problems."
    ])

# Quiz questions
quiz = {
    "What is the capital of France?": "Paris",
    "2 + 2 = ?": "4",
    "Who developed Python?": "Guido van Rossum"
}

# 🔹 Conversation Pairs (static responses only)
pairs = [
    [r"tell me a joke", [get_joke()]],

    [r"what time is it\??", [get_time()]],

    [r"calculate (.*)", ["CALC"]],  # Special handling

    [r"meaning of (.*)", ["MEANING"]],  # Special handling

    [r"quiz", [random.choice(list(quiz.keys()))]],

    [r"my name is (.*)", ["Hello %1, How are you today?"]],

    [r"what is your name\??", ["My name is Chatbot and I'm a conversational chatbot."]],

    [r"how are you \?", ["I'm doing good\nHow about You ?"]],

    [r"sorry (.*)", ["Its alright", "Its OK, never mind"]],

    [r"i'm (.*) doing good", ["Nice to hear that", "Alright :)"]],

    [r"hi|hey|hello", ["Hello", "Hey there"]],

    [r"(.*) age\?", ["I'm a computer program, I don't have an age."]],

    [r"quit", ["Bye, take care. See you soon :)", "It was nice talking to you. See you soon :)"]],

    [r"(.*)", [
        "I'm sorry, I don't understand. Could you please rephrase that?",
        "I am not sure how to respond to that.",
        "My apologies, I am still under development and can't answer that."
    ]]
]

def chatbot():
    print("🤖 Hi, I'm Chatbot! Type 'quit' to exit.")
    chat = Chat(pairs, reflections)

    try:
        while True:
            user_input = input("> ").strip()
            if user_input.lower() in ["quit", "exit", "bye"]:
                print(random.choice(["Goodbye!", "See you soon!", "Bye! Take care."]))
                break

            # Handle custom features
            if user_input.startswith("calculate "):
                expr = user_input.split("calculate ", 1)[1]
                print(calculate(expr))
            elif user_input.startswith("meaning of "):
                word = user_input.split("meaning of ", 1)[1]
                print(get_meaning(word))
            elif user_input.lower() == "quiz":
                q, a = random.choice(list(quiz.items()))
                print("📝 Quiz:", q)
                ans = input("Your answer: ")
                if ans.strip().lower() == a.lower():
                    print("✅ Correct!")
                else:
                    print(f"❌ Wrong! The correct answer is: {a}")
            elif user_input.lower() == "tell me a joke":
                print(get_joke())
            elif user_input.lower() in ["time", "what time is it?", "current time"]:
                print(get_time())
            else:
                print(chat.respond(user_input))

    except KeyboardInterrupt:
        print("\n[!] Chat ended by user.")

if __name__ == "__main__":
    chatbot()
