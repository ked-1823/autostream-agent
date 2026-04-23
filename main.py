from agent import run_agent


def main():
    # Initial state (memory)
    state = {
        "user_input": "",
        "intent": "",
        "response": "",
        "name": None,
        "email": None,
        "platform": None
    }

    print("AutoStream AI Agent 🤖 (type 'exit' to quit)\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            break

        # 🧠 Handle info collection during high intent
        if state.get("intent") == "high_intent":
            if not state.get("name"):
                state["name"] = user_input
            elif not state.get("email"):
                state["email"] = user_input
            elif not state.get("platform"):
                state["platform"] = user_input

        # Update user input
        state["user_input"] = user_input

        # Run agent
        state = run_agent(state)

        print("Bot:", state["response"])


if __name__ == "__main__":
    main()