from llm import get_llm_response


def classify_intent(user_input: str) -> str:
    prompt = f"""
Classify the user's intent into one of these categories ONLY:

1. greeting
2. inquiry
3. high_intent

Definitions:
- greeting: simple hello, hi, hey
- inquiry: asking about pricing, features, plans, policies
- high_intent: user shows buying interest (e.g., "I want to try", "sign me up", "I will buy")

User input: "{user_input}"

Respond with ONLY one word:
greeting OR inquiry OR high_intent
"""

    response = get_llm_response(prompt).strip().lower()

    # safety fallback
    if response not in ["greeting", "inquiry", "high_intent"]:
        return "inquiry"

    return response


# 🔽 TEMP TEST
if __name__ == "__main__":
    tests = [
        "hi",
        "what is your pricing?",
        "i want to buy pro plan",
        "tell me about refund"
    ]

    for t in tests:
        print(t, "->", classify_intent(t))