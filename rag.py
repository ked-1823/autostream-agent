import json
from llm import get_llm_response


def load_knowledge():
    with open("data/knowledge_base.json", "r") as f:
        return json.load(f)


def format_knowledge(kb):
    return f"""
AutoStream Pricing:

Basic Plan:
- Price: {kb['pricing']['basic']['price']}
- Videos: {kb['pricing']['basic']['videos']}
- Resolution: {kb['pricing']['basic']['resolution']}

Pro Plan:
- Price: {kb['pricing']['pro']['price']}
- Videos: {kb['pricing']['pro']['videos']}
- Resolution: {kb['pricing']['pro']['resolution']}
- Features: {", ".join(kb['pricing']['pro']['features'])}

Policies:
- Refund: {kb['policies']['refund']}
- Support: {kb['policies']['support']}
"""


def get_rag_response(user_query: str) -> str:
    kb = load_knowledge()
    context = format_knowledge(kb)

    prompt = f"""
You are an AI assistant for AutoStream.

Use ONLY the information below to answer the question.

Context:
{context}

Question:
{user_query}

Answer clearly and concisely.
"""

    return get_llm_response(prompt)


# 🔽 TEMP TEST
if __name__ == "__main__":
    print(get_rag_response("What is the price of Pro plan?"))