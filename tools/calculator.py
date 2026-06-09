"""
Tool: calculator
Evaluate a basic math expression safely.

Preserved verbatim from source LangGraph agent (agent.py).
"""


def calculator(expression: str) -> str:
    """Evaluate a basic math expression. Example: '2 + 2 * 10'"""
    try:
        return str(eval(expression, {"__builtins__": {}}))
    except Exception as e:
        return f"Error: {e}"
