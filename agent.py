from intent import classify_intent
from rag import get_rag_response
from tools import mock_lead_capture


def run_agent(state):
    user_input = state["user_input"]

    # Step 1: Detect intent
    # If already in high intent flow, don't override
    if state.get("intent") != "high_intent":
        intent = classify_intent(user_input)
        state["intent"] = intent
    else:
        intent = state["intent"]

    # Step 2: Handle based on intent

    if intent == "greeting":
        state["response"] = "Hey! 👋 How can I help you with AutoStream today?"

    elif intent == "inquiry":
        state["response"] = get_rag_response(user_input)

    elif intent == "high_intent":
        # Lead collection flow
        if not state.get("name"):
            state["response"] = "Great! Let's get you started. What's your name?"
        elif not state.get("email"):
            state["response"] = "Please share your email."
        elif not state.get("platform"):
            state["response"] = "Which platform do you create content on? (YouTube, Instagram, etc.)"
        else:
            # ✅ Only trigger when all data present
            mock_lead_capture(
                state["name"],
                state["email"],
                state["platform"]
            )
            state["response"] = "You're all set! 🚀 Our team will reach out soon."

    else:
        state["response"] = "I'm not sure I understood. Can you rephrase?"

    return state