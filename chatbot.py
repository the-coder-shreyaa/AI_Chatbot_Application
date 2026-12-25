import re
from difflib import SequenceMatcher
from collections import Counter

class ChatbotEngine:
    """Lightweight intent-based chatbot using text normalization and similarity scoring."""

    def __init__(self):
        self.intents = [
            {
                "tag": "greeting",
                "patterns": ["hello", "hi", "hey", "good morning", "good evening", "how are you"],
                "responses": ["Hello! How can I help you today?", "Hi there! What would you like to know?"]
            },
            {
                "tag": "about",
                "patterns": ["who are you", "what are you", "introduce yourself", "your name"],
                "responses": ["I'm HelpBot, a simple AI-style chatbot built with Python. I can answer common questions and guide you through basic topics."]
            },
            {
                "tag": "hours",
                "patterns": ["working hours", "opening hours", "when are you available", "office timing"],
                "responses": ["I'm available whenever this application is running. For an organization-specific schedule, please check its official website."]
            },
            {
                "tag": "contact",
                "patterns": ["contact support", "customer care", "phone number", "email address", "talk to a person"],
                "responses": ["I can help with general questions here. For account-specific support, please use the contact details on the organization's official website."]
            },
            {
                "tag": "python",
                "patterns": ["what is python", "learn python", "python programming", "python language"],
                "responses": ["Python is a beginner-friendly, high-level programming language used in web development, automation, data science, and AI."]
            },
            {
                "tag": "weather",
                "patterns": ["weather", "temperature", "is it raining", "forecast"],
                "responses": ["I don't have a live weather connection in this demo. Please check a trusted weather service for current conditions."]
            },
            {
                "tag": "thanks",
                "patterns": ["thanks", "thank you", "thank you so much", "that's helpful"],
                "responses": ["You're welcome!", "Happy to help. Ask me anything else."]
            },
            {
                "tag": "goodbye",
                "patterns": ["bye", "goodbye", "see you", "exit", "quit"],
                "responses": ["Goodbye! Have a great day.", "See you again. Take care!"]
            }
        ]
        self.fallbacks = [
            "I'm not fully sure I understood. Could you rephrase that?",
            "I don't have an answer for that yet. Try asking about Python, support, working hours, or this chatbot.",
            "Could you add a little more detail so I can help?"
        ]

    @staticmethod
    def normalize(text):
        text = text.lower().strip()
        text = re.sub(r"[^a-z0-9\s]", " ", text)
        return re.sub(r"\s+", " ", text)

    @staticmethod
    def similarity(a, b):
        """Combine sequence similarity with token overlap for a simple NLP score."""
        seq_score = SequenceMatcher(None, a, b).ratio()
        a_words, b_words = set(a.split()), set(b.split())
        overlap = len(a_words & b_words) / max(1, len(a_words | b_words))
        return 0.55 * seq_score + 0.45 * overlap

    def get_response(self, message):
        normalized = self.normalize(message)
        best_intent, best_score = None, 0.0

        for intent in self.intents:
            for pattern in intent["patterns"]:
                score = self.similarity(normalized, self.normalize(pattern))
                if score > best_score:
                    best_intent, best_score = intent, score

        # A small confidence threshold avoids forcing unrelated questions into an intent.
        if best_intent and best_score >= 0.36:
            import random
            response = random.choice(best_intent["responses"])
            return {"response": response, "intent": best_intent["tag"], "confidence": round(best_score, 2)}

        return {"response": self.fallbacks[len(normalized) % len(self.fallbacks)],
                "intent": "fallback", "confidence": round(best_score, 2)}
