# AutoStream Conversational AI Agent (Phase 1) 🚀

## 📌 Overview

This project is a **Conversational AI Agent** for a fictional SaaS product **AutoStream**, designed to simulate a **Social-to-Lead workflow**.

👉 Current implementation focuses on:

* Basic intent handling
* Lead capture workflow
* Multi-turn conversation

⚠️ This is an **early-phase implementation**. Advanced features like RAG intelligence and full agent orchestration are still pending.

---

## 🏗️ Project Structure

```
AUTOSTREAM-AGENT/
│
├── __pycache__/        # Python cache files
├── data/               # (Reserved for knowledge base / future RAG)
├── env/                # Virtual environment
│
├── agent.py            # (Planned agent orchestration logic)
├── intent.py           # Intent classification logic
├── llm.py              # LLM interaction (basic responses)
├── main.py             # Main execution entry point
├── rag.py              # (Planned RAG pipeline)
├── tools.py            # Lead capture tool
│
├── requirements.txt    # Dependencies
└── README.md
```

---

## 🧠 Features Implemented

### 1. Basic Intent Handling

The agent can:

* Recognize greetings
* Detect when user shows interest in product (e.g., “I want pro plan”)

---

### 2. Lead Capture Workflow (Core Feature)

When a user shows interest:

1. Agent initiates conversation

2. Collects:

   * Name
   * Email
   * Platform

3. Executes tool after all inputs are collected

---

### 3. Tool Execution (Mock API)

```python
def mock_lead_capture(name, email, platform):
    print(f"Lead captured successfully: {name}, {email}, {platform}")
```

✔ Ensures:

* No premature execution
* All fields collected before triggering

---

### 4. Multi-turn Conversation (State Handling)

The system:

* Tracks user progress
* Asks next required question
* Completes structured flow

---

## ⚙️ How to Run

### 1. Activate environment (optional)

```
env\Scripts\activate   # Windows
```

### 2. Run the project

```
python main.py
```

---

## 💬 Example Interaction

```
You: hii
Bot: Hey! 👋 How can I help you with AutoStream today?

You: i want pro plan
Bot: Great! Let's get you started. What's your name?

You: kedar
Bot: Please share your email.

You: manekedar@gmail.com
Bot: Which platform do you create content on? (YouTube, Instagram, etc.)

You: youtube
Lead captured successfully: kedar, manekedar@gmail.com, youtube
Bot: You're all set! 🚀 Our team will reach out soon.
```

---

## 📸 Screenshots

![alt text](<Screenshot 2026-04-23 210415.png>)
![alt text](<Screenshot 2026-04-23 210427.png>)
![alt text](<Screenshot 2026-04-23 210435.png>)
![alt text](<Screenshot 2026-04-23 211213.png>)

---

## 📊 Current Status

| Component               | Status            |
| ----------------------- | ----------------- |
| Main Flow               | ✅ Done            |
| Intent Handling (Basic) | ✅ Done            |
| Lead Capture            | ✅ Done            |
| RAG                     | ❌ Not Implemented |
| Agent Orchestration     | ❌ Not Implemented |

---




**This project demonstrates the foundational logic behind real-world AI agents — structured conversation and lead capture workflow.**
