import random
import requests

# ---------------------------------------
# 💬 Empathetic Responses
# ---------------------------------------

comfort_responses = [
    "I'm really sorry you're feeling like this 💔",
    "It's okay to feel sad sometimes. You're doing your best 💫",
    "Take a deep breath... you're not alone in this 🌿",
    "Pain takes time to heal, but you will get stronger every day 💖",
    "You are worthy of love, peace, and happiness — never forget that 💕"
]

motivation_quotes = [
    "“Every day may not be good... but there’s something good in every day.” 🌤️",
    "“Healing is not linear. Be gentle with yourself.” 🌸",
    "“You are enough. You always have been.” 💫",
    "“It’s just a bad day, not a bad life.” ☀️",
    "“What’s coming is better than what’s gone.” 🌈"
]

breathing_tips = [
    "Try this: Inhale for 4 seconds, hold for 4, exhale for 4. Repeat it 5 times 🌬️",
    "Close your eyes, take a deep breath, and unclench your jaw — you deserve calm 🌿",
    "Put your hand on your heart and remind yourself: ‘I’m safe right now.’ 💙"
]

# ---------------------------------------
# 🔹 Optional: Random API for Quotes
# ---------------------------------------
def get_quote():
    try:
        response = requests.get("https://zenquotes.io/api/random")
        data = response.json()
        quote = data[0]['q']
        author = data[0]['a']
        return f'💬 "{quote}" — {author}'
    except:
        return random.choice(motivation_quotes)

# ---------------------------------------
# 🔹 Chat Logic
# ---------------------------------------

def chatbot_response(user_input):
    user_input = user_input.lower()

    # Heartbreak keywords
    if any(word in user_input for word in ["breakup", "heartbroken", "love", "ex"]):
        return random.choice(comfort_responses)

    # Anxiety / depression
    elif any(word in user_input for word in ["anxious", "anxiety", "panic", "sad", "lonely", "depressed", "stress"]):
        return random.choice(comfort_responses) + "\n\n" + random.choice(breathing_tips)

    # Motivation
    elif "motivate" in user_input or "quote" in user_input or "hope" in user_input:
        return get_quote()

    # Self-care / coping
    elif "cope" in user_input or "help" in user_input:
        return "Try doing one kind thing for yourself today 💙\nMaybe write your thoughts, go for a short walk, or listen to calming music 🎧"

    # General greeting
    elif any(word in user_input for word in ["hi", "hello", "hey"]):
        return random.choice(["Hey there 🌼", "Hi! How are you feeling today?", "Hello 💫 I’m here to listen."])

    # Gratitude
    elif "thank" in user_input:
        return "You’re very welcome 💛 Remember, healing is a journey — not a race."

    # Exit
    elif any(word in user_input for word in ["bye", "exit", "quit"]):
        return "Sending you peace and light 🌻 Take care of yourself 💖"

    # Fallback
    else:
        return "I may not have all the answers, but I’m here to listen if you want to talk 🫶"

# ---------------------------------------
# 🔹 Main Function
# ---------------------------------------
def main():
    print("🤍 ChatBuddy Care — your emotional support companion")
    print("You can talk about anything — heartbreak, stress, or feelings.")
    print("Type 'bye' anytime to end the chat.\n")

    while True:
        user_input = input("You: ")
        response = chatbot_response(user_input)
        print(f"ChatBuddy Care: {response}\n")

        if any(word in user_input.lower() for word in ["bye", "exit", "quit"]):
            break

if __name__ == "__main__":
    main()
