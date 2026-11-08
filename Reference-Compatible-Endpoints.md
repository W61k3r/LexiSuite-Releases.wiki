# Compatible inference and decision endpoints

These endpoints are for external clients and may belong to the inference service rather than the Panel control API. Starting an instance does not bypass authentication or capability checks.

| Method | Endpoint | Purpose |
| --- | --- | --- |
| POST | `/v1/chat/completions` | Chat completion interface |
| POST | `/v1/messages` | Messages interface |
| POST | `/v1/embeddings` | Embedding vectors |
| POST | `/v1/decide` | Typed yes/no, score and choice responses |
| POST | `/v1/decisions` | Decision service interface |

Verify the selected engine and its enabled capabilities before making requests.
