from typing import Callable

from .store import EmbeddingStore


class KnowledgeBaseAgent:
    """
    An agent that answers questions using a vector knowledge base.

    Retrieval-augmented generation (RAG) pattern:
        1. Retrieve top-k relevant chunks from the store.
        2. Build a prompt with the chunks as context.
        3. Call the LLM to generate an answer.
    """

    def __init__(self, store: EmbeddingStore, llm_fn: Callable[[str], str]) -> None:
        self.store = store
        self.llm_fn = llm_fn

    def build_prompt(self, question: str, retrieved_chunks: list[dict]) -> str:
        if retrieved_chunks:
            context_lines = [
                f"[{index}] {chunk['content']}"
                for index, chunk in enumerate(retrieved_chunks, start=1)
            ]
            context = "\n".join(context_lines)
        else:
            context = "No relevant context retrieved."

        prompt = (
            "Answer the user's question using only the provided context.\n"
            f"Question: {question}\n"
            "Context:\n"
            f"{context}\n"
            "Answer:"
        )
        return prompt

    def answer(self, question: str, top_k: int = 3, metadata_filter: dict | None = None) -> str:
        if metadata_filter:
            retrieved_chunks = self.store.search_with_filter(question, top_k=top_k, metadata_filter=metadata_filter)
        else:
            retrieved_chunks = self.store.search(question, top_k=top_k)
        prompt = self.build_prompt(question, retrieved_chunks)
        return self.llm_fn(prompt)
