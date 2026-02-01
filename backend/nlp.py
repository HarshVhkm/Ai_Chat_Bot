import spacy

nlp = spacy.load("en_core_web_sm")

def process_message(text):
    text_lower = text.lower()
    doc = nlp(text_lower)

    if "remind" in text_lower:
        return {
            "intent": "reminder",
            "response": "⏰ Got it! I’ve saved your reminder."
        }

    if "task" in text_lower:
        return {
            "intent": "task",
            "response": "📌 Task noted successfully!"
        }

    if "hello" in text_lower or "hi" in text_lower:
        return {
            "intent": "greeting",
            "response": "👋 Hello! How can I assist you today?"
        }

    return {
        "intent": "chat",
        "response": "🤖 I’m here to help. Ask me anything!"
    }
