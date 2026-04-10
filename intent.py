def detect_intent(message):
    message = message.lower()

    # Greeting
    if any(word in message for word in ["hi", "hello", "hey"]):
        return "greeting"
    
    # Inquiry (UPDATED 🔥)
    elif any(word in message for word in [
        "price", "plan", "cost", "pricing",
        "refund", "policy", "support", "help"
    ]):
        return "inquiry"
    
    # High intent
    elif any(word in message for word in [
        "buy", "purchase", "subscribe",
        "i want", "interested", "get started"
    ]):
        return "high_intent"
    
    return "unknown"