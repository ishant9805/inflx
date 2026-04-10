Hello  from INFLX...

state = {
  "user_input": str,

  "intent": str,  # greeting | inquiry | high_intent

  "name": str | None,
  "email": str | None,
  "platform": str | None,

  "stage": str,  # normal | collecting | completed

  "response": str
}

`nodes/` → business logic (graph execution units)
`services/` → external systems (LLM, embeddings)
`tools/` → side effects (lead capture)
`graph/` → orchestration
