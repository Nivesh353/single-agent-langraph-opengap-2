"""
Tool: word_count
Count the number of words in a text string.

Preserved verbatim from source LangGraph agent (agent.py).
"""


def word_count(text: str) -> str:
    """Count the number of words in a text string."""
    return str(len(text.split()))
