# single-agent-langraph → OpenGAP

**Source framework**: LangGraph  
**Target framework**: OpenGAP  
**Source repo**: https://github.com/patel-lyzr/single-agent-langraph  
**Translated by**: Framework Translator Agent v2.0.0

---

## What this agent does

A helpful general-purpose assistant that uses a **ReAct-style tool-use loop**:

1. User sends a prompt
2. LLM reasons about it
3. If a tool call is needed → tool is executed → result fed back to LLM
4. Loop repeats until the LLM produces a final text answer

### Tools
| Tool | Description |
|------|-------------|
| `calculator` | Evaluates a basic math expression (e.g. `2 + 2 * 10`) |
| `word_count` | Counts the number of words in a text string |

---

## File Structure

```
single-agent-langraph/        ← OpenGAP agent root
├── agent.yaml                ← Agent manifest (model, tools, skills, orchestration)
├── SOUL.md                   ← Agent identity and core instructions (system prompt)
├── RULES.md                  ← Behavioural constraints
├── README.md                 ← This file
├── tools/
│   ├── calculator.yaml       ← Tool interface declaration
│   ├── calculator.py         ← Tool implementation (preserved verbatim)
│   ├── word_count.yaml       ← Tool interface declaration
│   └── word_count.py         ← Tool implementation (preserved verbatim)
├── skills/
│   └── general-assistant/
│       └── SKILL.md          ← ReAct reasoning skill
└── memory/
    └── MEMORY.md             ← Per-session memory (no persistence by default)
```

---

## Running the agent

### Prerequisites

```bash
pip install opengap        # or: pip install gitagent
export OPENAI_API_KEY=sk-...
# Optional:
export OPENAI_MODEL=gpt-4o
```

### Run

```bash
# With gitagent CLI
gitagent --dir . "What is 123 * 456?"

# With opengap CLI
opengap run --agent . --input '{"prompt": "How many words are in: the quick brown fox?"}'

# Validate structure
opengap validate
```

---

## Translation Notes

| # | Source (LangGraph) | CIR Concept | Target (OpenGAP) | Fidelity |
|---|-------------------|-------------|-----------------|----------|
| 1 | `agent_node` (StateGraph node) | Agent — general-purpose assistant | `SOUL.md` + `skills/general-assistant/SKILL.md` | Direct |
| 2 | `@tool calculator` | Tool — math evaluator | `tools/calculator.yaml` + `tools/calculator.py` | Direct |
| 3 | `@tool word_count` | Tool — word counter | `tools/word_count.yaml` + `tools/word_count.py` | Direct |
| 4 | `should_continue` + `add_conditional_edges` | Conditional routing (ReAct loop) | `orchestration.loop: react` in `agent.yaml` | Adapted |
| 5 | `ToolNode(tools)` | Tool execution node | Handled by OpenGAP runtime (auto-dispatch) | Adapted |
| 6 | `State.messages` with `add_messages` reducer | Append-only conversation history | OpenGAP session conversation context (per-session) | Direct |
| 7 | `MemorySaver` (absent — no checkpointer) | No persistence | `memory.backend: in-memory` | Direct |
| 8 | `BedrockAgentCoreApp` entrypoint | AWS Bedrock deployment wrapper | Omitted — OpenGAP uses its own runtime entrypoint | Lossy |
| 9 | `OPENAI_MODEL` env var | Model selection | `model.id: "${OPENAI_MODEL:-gpt-4o}"` | Direct |

### Lossy Translation Detail

**BedrockAgentCoreApp** (`bedrock_agentcore`): The source wraps the LangGraph graph in an AWS Bedrock AgentCore entrypoint. This is a deployment/hosting concern, not a core agent behaviour. OpenGAP uses `gitagent` / `opengap run` as its runtime. If you need AWS Bedrock deployment, you can wrap the OpenGAP agent invocation inside a BedrockAgentCoreApp handler manually.
