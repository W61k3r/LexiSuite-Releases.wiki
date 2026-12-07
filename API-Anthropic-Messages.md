# Anthropic Messages API

The Messages form is the request shape Anthropic's clients use (`messages`, `system`, `max_tokens`, tools with an
`input_schema`). Since version `990f5c8` (December 5, 2026) the Panel's gateway accepts it at the same base URL as chat completions, so a
client built for that form can use any running instance through the gateway.

1. Set up the gateway as on [OpenAI-compatible API](API-OpenAI-Compatible): read the `base_url` from
   **Base URLs** (`GET /api/gateway/connect`), turn on multi-user mode and create an API key in **Access and API
   keys**.
2. Point the client at the gateway and give it the key, either as `Authorization: Bearer KEY` or as the `x-api-key`
   header that Messages clients send.
3. Choose a model ID from `GET /v1/models` and send `POST /v1/messages` with a user message and `max_tokens`. Answers
   come back whole or streamed (`"stream": true`), with the stop reason. Tool calls come back as `tool_use` blocks.

Example request body:

```json
{"model":"MODEL_ID","max_tokens":128,"messages":[{"role":"user","content":"Hello"}]}
```

**Straight to the engine.** A LexiEngine instance also serves `POST /v1/messages` and `POST /v1/messages/count_tokens`
on its own address; there a Messages answer also names the stop sequence that matched. `count_tokens` is not served by the gateway: send it to the engine. In the **API workbench**
(`/rust/api`) these routes are listed with `ENGINE_URL`; set it to the protected URL of the engine and use a
credential configured for that engine. Do not reuse a Panel token unless that engine was configured to accept it.
If the engine is not present or not listening, the result is unavailable or refused. See [Panel API](Panel-API).

## Control reference

| Control | Help text |
| --- | --- |
| **Messages** (`api.messages`) | Use the separate engine Messages route only when the active engine declares support. |
