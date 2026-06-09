# Memory

No persistent memory by default.

<!-- TRANSLATION NOTE: The source LangGraph agent uses no checkpointer and
     therefore has no cross-session state persistence. Memory here is
     per-session and is reset on each invocation. To enable persistent
     memory, update agent.yaml memory.backend to "sqlite" or another
     supported backend. -->
