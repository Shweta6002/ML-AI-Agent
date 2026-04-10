import json

def load_knowledge():
    with open("knowledge_base.json") as f:
        return json.load(f)


import json

def load_knowledge():
    with open("knowledge_base.json") as f:
        return json.load(f)

def get_answer(query):
    data = load_knowledge()
    query = query.lower()

    # Pricing
    if any(word in query for word in ["price", "plan", "cost", "pricing"]):
        return f"""
Basic Plan: {data['pricing']['basic']['price']}, {data['pricing']['basic']['videos']}, {data['pricing']['basic']['resolution']}

Pro Plan: {data['pricing']['pro']['price']}, {data['pricing']['pro']['videos']}, {data['pricing']['pro']['resolution']}, AI captions
"""

    # 🔥 NEW: Generic policies handler
    elif any(word in query for word in ["policy", "policies"]):
        return f"""
Refund Policy: {data['policies']['refund']}

Support Policy: {data['policies']['support']}
"""

    # Specific refund
    elif any(word in query for word in ["refund", "money back", "cancel", "return"]):
        return f"Refund Policy: {data['policies']['refund']}"

    # Specific support
    elif any(word in query for word in ["support", "help", "customer care"]):
        return f"Support Policy: {data['policies']['support']}"

    return "Sorry, I couldn't find that. Please ask about pricing or policies."