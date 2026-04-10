from __future__ import annotations

import os
from typing import Callable

DEFAULT_OPENAI_CHAT_MODEL = "gpt-4o-mini"
OPENAI_CHAT_MODEL_ENV = "OPENAI_CHAT_MODEL"


def build_openai_chat_llm(model_name: str | None = None) -> Callable[[str], str]:
    """Create an LLM callback compatible with KnowledgeBaseAgent."""

    from openai import OpenAI

    client = OpenAI()
    resolved_model = model_name or os.getenv(OPENAI_CHAT_MODEL_ENV, DEFAULT_OPENAI_CHAT_MODEL)

    def complete(prompt: str) -> str:
        response = client.chat.completions.create(
            model=resolved_model,
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
        )
        message = response.choices[0].message.content
        if isinstance(message, str):
            return message
        return "" if message is None else str(message)

    setattr(complete, "_model_name", resolved_model)
    return complete
