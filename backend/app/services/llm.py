"""Lightweight LLM stub for local deployments.

This avoids needing external API keys during local runs. It builds a simple
answer by returning the most relevant context chunks joined together.
"""

from typing import List, Optional


def generate_answer(question: str, context_chunks: List[str], history: Optional[list] = None) -> str:
    if not context_chunks:
        return "I could not find relevant information in the uploaded documents."

    # Simple synthesis: join top context chunks and return as answer.
    answer = "\n\n".join(context_chunks)
    # Truncate to a reasonable size for responses
    return answer[:2000]