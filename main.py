
import argparse
import time

from dotenv import load_dotenv

from providers import get_provider
from conversation import Conversation
from errors import (
    ConfigurationError,
    InputValidationError,
    classify_provider_error
)
from usage import estimate_cost


def run_chat(provider_name="mock"):

    load_dotenv()

    try:
        provider = get_provider(provider_name)

    except (ConfigurationError, ValueError) as exc:
        print("Configuration error:", exc)
        return 2

    conversation = Conversation()

    print(f"\nChat started using {provider_name}")
    print("Type /exit to quit.\n")

    while True:

        try:
            prompt = input("You: ")

        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            return 0

        if prompt.strip().lower() in ["/exit", "/quit"]:
            print("Goodbye!")
            return 0

        try:
            conversation.validate_prompt(prompt)

            start = time.perf_counter()

            answer = provider.generate(prompt)

            latency = time.perf_counter() - start

            conversation.add_turn(prompt, answer)

            cost = estimate_cost(prompt, answer)

            print("\nAssistant:", answer)

            print(
                f"Status: success | "
                f"Latency: {latency:.3f}s | "
                f"Example cost: ${cost:.8f}"
            )

        except InputValidationError as exc:
            print("Input error:", exc)

        except Exception as exc:
            category = classify_provider_error(exc)
            print(f"Provider error ({category}): {exc}")


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--provider",
        default="mock",
        choices=["mock", "openai", "gemini"]
    )

    args = parser.parse_args()

    return run_chat(args.provider)


if __name__ == "__main__":
    raise SystemExit(main())
