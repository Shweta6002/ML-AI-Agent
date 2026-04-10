# 🤖 AutoStream Agentic AI

An intelligent conversational AI agent that assists users with product inquiries, answers questions using a knowledge base (RAG), and captures leads through a structured multi-step interaction.

---

## 📌 Project Overview

AutoStream Agent is an **Agentic AI system** designed to:

* Understand user intent (greeting, inquiry, high-intent)
* Answer questions using a knowledge base (RAG)
* Handle multi-turn conversations with memory
* Capture leads (name, email, platform)
* Execute actions (tool calling)

---

## 🚀 Features

### ✅ 1. Intent Detection

Classifies user input into:

* Greeting
* Inquiry (pricing, policies, support)
* High Intent (purchase, signup)

---

### ✅ 2. RAG (Retrieval-Augmented Generation)

* Uses a local JSON knowledge base
* Answers questions about:

  * Pricing plans
  * Refund policy
  * Support policy

---

### ✅ 3. Memory Handling

* Stores user details during conversation:

  * Name
  * Email
  * Platform preference
* Ensures multi-step flow without losing context

---

### ✅ 4. Lead Capture Tool

* Captures user information only after all fields are filled
* Simulates backend tool execution

---

### ✅ 5. Conversation Flow Control

* Prevents skipping steps
* Handles invalid inputs (email/platform validation)
* Guides user during interruptions

---

## 🛠️ Tech Stack

* Python
* JSON (Knowledge Base)
* Rule-based Intent Detection
* CLI-based Chat Interface

---

## 📂 Project Structure

```
Agentic AI/
│── app.py               # Main agent loop
│── intent.py           # Intent detection logic
│── rag.py              # Knowledge retrieval (RAG)
│── tools.py            # Lead capture tool
│── knowledge_base.json # Data source
│── .env                # API keys (optional)
```

---

## ⚙️ How to Run

### 1. Clone the repository

```
git clone <your-repo-link>
cd Agentic AI
```

---

### 2. Create virtual environment

```
python -m venv myenv
source myenv/bin/activate   # Linux/Mac
myenv\Scripts\activate      # Windows
```

---

### 3. Install dependencies

```
pip install -r requirements.txt
```

---

### 4. Run the agent

```
python app.py
```

---

## 💬 Example Interaction

```
You: hi
Agent: Hi! How can I help you today?

You: pricing
Agent:
Basic Plan: $29/month, 10 videos, 720p
Pro Plan: $79/month, unlimited videos, 4K, AI captions

You: I want to buy
Agent: What's your name?

You: Shweta
Agent: Nice to meet you, Shweta 😊

You: shweta@gmail.com
Agent: Got it 👍

You: youtube
Agent: Perfect 🚀
Agent: You're all set! 🎉
```

---

## 🧠 Design Decisions

* Implemented **rule-based intent detection** for reliability and zero API dependency
* Built **RAG system using JSON** for fast and simple retrieval
* Added **fallback mechanism** to handle unknown intents via knowledge base
* Ensured **tool execution only after complete data collection**

---

## ⚠️ Note on LLM Integration

The system is designed to support LLM-based intent detection (e.g., OpenAI/Gemini).
However, due to API quota limitations, a rule-based fallback approach was implemented.

---

## 🎯 Future Improvements

* Integrate LLM for smarter responses
* Add Streamlit UI for better user experience
* Store leads in a database
* Deploy as a web application

---

## Demo Video ##
Link: https://youtu.be/a6tBaETremw

## 📌 Author

**Shweta Khatri**

## ⭐ Conclusion

This project demonstrates:

* Agentic AI design
* Multi-turn conversation handling
* Retrieval-based QA (RAG)
* Tool-based execution

---
