# OpenAI-Compatible API

Connect an existing compatible client to the managed Panel gateway. The Panel has a separate engine lifecycle: an API route being registered does not prove a model is running.

1. Open **API workbench** (`/rust/api`), then **Base URLs**. Read the `base_url` from `GET /api/gateway/connect`, which reports blocked single-user mode and any published model IDs.
2. In **Access and API keys**, enable multi-user mode and create an API key. For gateway requests the key belongs in the bearer Authorization header. Store it in a local secret store, never in a URL.
3. Set the existing client's base URL to the gateway's `base_url` (the Panel origin plus `/v1`) and its secret to the created key. For command-line samples set `PANEL_URL` to the origin *without* `/v1`.
4. Use `GET /v1/models` to choose a reported model ID. Submit `POST /v1/chat/completions` only after a model is available. The endpoint handles chat messages; passing `stream:false` requests a non-streaming response.
5. In **Endpoint catalog**, expand **Browse every endpoint (generated from route registration)** and open `POST /v1/chat/completions`; administrators may instead select it and press **Generate examples**. The samples contain `MODEL_ID`; replace it with the model ID from the inventory.

Example JSON for `POST /v1/chat/completions`:

```json
{"model":"MODEL_ID","messages":[{"role":"user","content":"Hello"}],"stream":false}
```

`GET /api/openapi.json` describes the native Panel route set and authorization metadata. Some HTTP-dispatch gateway routes are separate from that native list; their examples are labeled as such. `POST /v1/decide` and `POST /v1/messages/count_tokens` are engine-only endpoints, not proxied by the Panel. See [Panel API](Panel-API) and [Embeddings](API-Embeddings).

## The Responses form through the gateway (new in `990f5c8`, December 5, 2026)

Besides `POST /v1/chat/completions`, the gateway serves `POST /v1/responses` (the newer OpenAI request form, with
`input` and `instructions` in place of `messages` and `system`) and `POST /v1/messages` (the Anthropic Messages form,
see [Anthropic Messages API](API-Anthropic-Messages)), both whole and streamed. The same base URL, key, model IDs,
routing, quotas and usage counts apply to all three. A client written for the Responses form, for example an agent
tool that only speaks it, can therefore use any running instance through the one gateway address:

```json
{"model":"MODEL_ID","input":"Hello","max_output_tokens":128}
```

Tool definitions and tool calls carry over in each form's own shape. Pictures go to `/v1/chat/completions`.

## Pictures in `/v1/chat/completions` (since `8f6f542`)

A LexiEngine model that takes pictures says so in `GET /v1/models`: its row carries `"capabilities": [..., "vision"]`
and an `image_input` record with `"supported": true`, the endpoint, the formats (`png`, `jpeg`), the cell size (40 px)
and the limits. A file without an image tower reports `"supported": false` with the reason.

Send each picture as an `image_url` content part holding a base64 data URL, in a `user` or `tool` message:

```json
{"model": "local", "messages": [{"role": "user", "content": [
  {"type": "image_url", "image_url": {"url": "data:image/png;base64,iVBORw0KGgo..."}},
  {"type": "text", "text": "What is in this picture?"}]}]}
```

- Formats: PNG and JPEG as data URLs. WebP and picture URLs (`https://...`) are refused.
- Limits in the engine: up to 256 pictures in a request, 32 MiB and 64 megapixels each; a picture costs one token per
  started 40 x 40 pixel cell, plus 3. The Panel chat applies smaller limits of its own (see [Panel LexiChat](Panel-LexiChat)).
- Pictures are accepted by `/v1/chat/completions` only; `/v1/responses` and the other endpoints refuse them with the
  reason. Message text must not spell the model's own picture tokens. Audio parts are refused.
- The pictures are encoded on the processor; the next turn of the same conversation does not encode them again.

## Control reference

| Control | Help text |
| --- | --- |
| **Base URLs** (`api.urls`) | Inspect the current gateway URL and locate separate engine endpoints without exposing upstream ports. |
| **Model discovery** (`api.models`) | See available model IDs; an empty model list means there is nothing to request yet. |
| **Chat completions** (`api.chat`) | Call the configured gateway's chat route only when a model is available. |
