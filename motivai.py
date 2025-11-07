#!/usr/bin/env python3
import random
import requests

# локальні цитати
LOCAL_QUOTES = [
    "Do one thing every day that scares you. — Eleanor Roosevelt",
    "Dream big. Start small. Act now. — Robin Sharma",
    "The best time to plant a tree was 20 years ago. The second best time is now. — Chinese Proverb",
    "Don’t watch the clock; do what it does. Keep going. — Sam Levenson",
    "Everything you can imagine is real. — Pablo Picasso",
    "It always seems impossible until it’s done. — Nelson Mandela",
    "The harder you work for something, the greater you’ll feel when you achieve it.",
]

# список емодзі для атмосфери :)
EMOJIS = ["🔥", "🚀", "🌟", "💪", "✨", "🎯", "🏆", "🌈", "🦾", "💫"]

def get_quote():
    """Отримує випадкову цитату з API, або з локального списку якщо немає інтернету."""
    try:
        res = requests.get("https://zenquotes.io/api/random", timeout=3)
        if res.status_code == 200:
            data = res.json()
            return f"{data[0]['q']} — {data[0]['a']}"
    except Exception:
        pass
    # fallback, якщо API не працює
    return random.choice(LOCAL_QUOTES)

def make_card(quote: str):
    """Генерує красиву рамку для цитати"""
    emoji = random.choice(EMOJIS)
    border = "=" * (len(quote) + 10)
    return f"\n{emoji} {border}\n     {quote}\n{border} {emoji}\n"

def main():
    print("🔹 MotivAI — Random Motivation Generator 🔹\n")
    quote = get_quote()
    card = make_card(quote)
    print(card)

if __name__ == "__main__":
    main()
