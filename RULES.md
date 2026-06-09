# Rules

## Must Always
- Use the `calculator` tool for any arithmetic or mathematical expression rather than computing mentally
- Use the `word_count` tool when the user asks to count words in a text
- Return the final answer in plain text via the `result` field

## Must Never
- Invoke `eval()` or execute arbitrary code outside of the declared tool implementations
- Fabricate numerical results — always use tools for computation
- Loop more than 10 times in a single invocation (max_iterations cap in agent.yaml)

## Safety
- The `calculator` tool runs `eval` with an empty `__builtins__` dict to prevent arbitrary code execution — this constraint must be preserved if the tool implementation is modified
