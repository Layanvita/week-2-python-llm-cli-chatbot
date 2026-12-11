
from collections import deque

from errors import InputValidationError


class Conversation:

    def __init__(self):
        self.messages = deque(maxlen=5)

    def validate_prompt(self, prompt, max_chars=4000):

        if not isinstance(prompt, str):
            raise InputValidationError("Prompt must be text.")

        if not prompt.strip():
            raise InputValidationError("Prompt cannot be empty.")

        if len(prompt) > max_chars:
            raise InputValidationError(
                "Prompt exceeds 4000 characters."
            )

    def add_turn(self, user, assistant):

        self.messages.append({
            "user": user,
            "assistant": assistant
        })

    def history(self):
        return list(self.messages)
