from intent import detect_intent
from rag import get_answer
from tools import mock_lead_capture

memory = {
    "name": None,
    "email": None,
    "platform": None
}

def agent():
    print("🤖 AutoStream Agent Ready!")

    while True:
        user = input("You: ")

        intent = detect_intent(user)

        # Greeting
        if intent == "greeting":
            print("Agent: Hi! How can I help you today?")

        # Inquiry → RAG
        elif intent == "inquiry":
            answer = get_answer(user)
            print(f"Agent: {answer}")
            
        # High Intent OR continue collecting data
        elif intent == "high_intent" or any(memory.values()):
        
            # Step 1: Name
            if memory["name"] is None:
                print("Agent: What's your name?")
                name = input("You: ")
                memory["name"] = name
                print(f"Agent: Nice to meet you, {name} 😊")
        
            # Step 2: Email
            elif memory["email"] is None:
                print("Agent: What's your email?")
                email = input("You: ")
        
                if "@" in email and "." in email:
                    memory["email"] = email
                    print("Agent: Got it 👍")
                else:
                    print("Agent: Please enter a valid email ❗")
        
            # Step 3: Platform
            elif memory["platform"] is None:
                print("Agent: Which platform? (YouTube/Instagram)")
                platform = input("You: ").lower()
        
                if platform in ["youtube", "instagram"]:
                    memory["platform"] = platform
                    print("Agent: Perfect 🚀")
                else:
                    print("Agent: Please choose YouTube or Instagram only ❗")
        
            # Step 4: Execute tool
            if all(memory.values()):
                mock_lead_capture(
                    memory["name"],
                    memory["email"],
                    memory["platform"]
                )
        
                print("Agent: You're all set! 🎉")

                # Reset memory
                memory["name"] = None
                memory["email"] = None
                memory["platform"] = None
        else:
            print("Agent: Can you please clarify?")

if __name__ == "__main__":
    agent()