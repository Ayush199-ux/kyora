from app.providers.groq_provider import GroqProvider


class AIManager:

    def __init__(self):
        self.provider = GroqProvider()

    def generate_response(self, message: str) -> str:
        return self.provider.generate_response(message)