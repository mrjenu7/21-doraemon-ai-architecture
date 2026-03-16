# Doraemon-style AI interaction system

class Memory:
    def __init__(self):
        self.history = []

    def store(self, user, response):
        self.history.append((user, response))

    def retrieve(self):
        return self.history[-3:]


def detect_intent(message):
    message = message.lower()

    if "weather" in message:
        return "weather_query"
    if "joke" in message:
        return "tell_joke"

    return "general_chat"


def llm_reasoning(intent, message, memory):

    if intent == "weather_query":
        return "The weather today is sunny with 28°C."

    if intent == "tell_joke":
        return "Why did the robot become a comedian? Because it had great artificial humor!"

    context = memory.retrieve()
    return f"Let's continue our conversation. You said: {message}"


memory = Memory()

while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    intent = detect_intent(user_input)

    response = llm_reasoning(intent, user_input, memory)

    memory.store(user_input, response)

    print("Doraemon:", response)