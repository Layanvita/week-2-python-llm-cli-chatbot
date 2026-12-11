
import os

from errors import ConfigurationError


class MockProvider:

    name = "mock"

    def generate(self, prompt):

        if prompt == "__RAISE__":
            raise RuntimeError("Simulated provider failure")

        return f"Mock reply: {prompt}"


class OpenAIProvider:

    name = "openai"

    def __init__(self, model=None):

        api_key = os.getenv("OPENAI_API_KEY")

        if not api_key:
            raise ConfigurationError(
                "OPENAI_API_KEY is missing. "
                "No network request was made."
            )

        from openai import OpenAI

        self.client = OpenAI(api_key=api_key)

        self.model = (
            model or os.getenv("OPENAI_MODEL", "gpt-6.2-sol")
        )

    
    def generate(self, prompt):

        interaction = self.client.interactions.create(
            model=self.model,
            input=prompt
        )

        return interaction.output_text or ""




class GeminiProvider:

    name = "gemini"

    def __init__(self, model=None):

        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ConfigurationError(
                "GEMINI_API_KEY is missing."
            )

        from google import genai

        self.client = genai.Client(api_key=api_key)

        # DEFAULT GEMINI MODEL
        self.model = (
            model or os.getenv(
                "GEMINI_MODEL",
                "gemini-3.8-flash"
            )
        )

    def generate(self, prompt):

        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt
        )

        return response.text or ""


    def generate(self, prompt):

        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt
        )

        return response.text or ""


def get_provider(name, model=None):

    providers = {
        "mock": MockProvider,
        "openai": OpenAIProvider,
        "gemini": GeminiProvider
    }

    if name not in providers:
        raise ValueError(
            f"Unknown provider: {name}"
        )

    return providers[name]() if name == "mock" else providers[name](model)
