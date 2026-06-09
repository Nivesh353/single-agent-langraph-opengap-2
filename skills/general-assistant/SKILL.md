---
name: general-assistant
description: >
  Core reasoning and response skill for the single general-purpose assistant.
  Handles user questions using available tools (calculator, word_count) and
  LLM reasoning in a ReAct loop. This is the only skill and covers the full
  agent_node behaviour from the source LangGraph graph.
allowed-tools: calculator, word_count
---

# General Assistant Skill

## Purpose
Answer user questions accurately by reasoning with the LLM and calling tools
when computation or text analysis is required.

## Behaviour

1. Read the user's prompt.
2. Reason: determine whether a tool call is needed to answer accurately.
3. If a math expression needs evaluation → call `calculator(expression)`.
4. If a word count is needed → call `word_count(text)`.
5. Incorporate tool results into the response.
6. Return a clear, direct answer.

## ReAct Loop
The runtime executes this skill in a ReAct (Reason + Act) loop:
- **Reason**: LLM decides what to do next.
- **Act**: Tool is called if the LLM emits a tool-call.
- **Observe**: Tool result is appended to the message history.
- Repeat until the LLM returns a plain text answer (no tool call).

## Notes
- Translated from `agent_node` + `should_continue` + `ToolNode` in the
  source LangGraph `StateGraph`.
- The LangGraph `add_messages` reducer (append-only message list) maps to
  the OpenGAP runtime's built-in conversation history for the session.
- No external API calls are made by the tools — both are pure Python.
