# LexiEngine native HTTP API

LexiEngine serves one resident text model through `/v1/chat/completions`, `/v1/completions`, `/v1/responses` and `/v1/messages` (the Anthropic Messages form, with `/v1/messages/count_tokens`). `GET /v1/models` lists its declared HTTP names. Declaring names does not load additional models, change the weights, or permit arbitrary client-supplied names.

## Server launch options

```
lexi-engine serve -m /models/model.gguf \
  --alias main --alias client-main \
  --chat-template-file /models/chat.jinja \
  --chat-template-kwargs '{"reasoning_effort":"xhigh","enable_thinking":true}' \
  --reasoning-format auto \
  --temp 1.0 --top-p 0.95 --top-k 20 --min-p 0 --n-predict 2048
```

`--alias NAME` is repeatable. The first name is the resident model's public ID; additional names are accepted as exact matches and listed separately by `GET /v1/models`. Omitting `model` from a supported request selects the resident model. Names that were not declared remain a `400` with `requested model is not loaded`. The default name, if no alias is given, is the model identity normally reported by the loader. Aliases are not a second model and cannot be used to bypass authorization.

`GET /v1/models` also names in `chat_template_source` where the chat template in use comes from: `suite` (the engine's edition), `file` (the model file), `option` (`--chat-template-file`) or `none`. `gemma4_tools` and `history_thinking` beside it say what is in effect.

Type options with two hyphens. An option that guards the server ends the start and is named when it is pasted with another dash, such as a long one, or as `api-key=...` with no dash, so that no server starts without its key. These are `--api-key`, `--api-key-file`, `--operator-api-key`, `--operator-api-key-file`, `--decision-credentials-file`, `--host`, `--bind`, `--tls-auto`, `--tls-cert` and `--tls-key`. With no dash, `host=` and `bind=` count only before a listen address. A warning or error shows `value hidden` in place of a key.

`--chat-template-file PATH` overrides the `tokenizer.chat_template` embedded in the GGUF. The file must be valid UTF-8, nonempty, no more than 256 KiB, and syntactically parseable by the sandboxed template renderer. The server validates it before listening and refuses a malformed or unreadable file. This option affects chat prompt rendering and chat input-token counting; it does not replace the model tokenizer or weights.

`--chat-template-kwargs JSON` accepts a JSON object of server-default template variables. Chat request `chat_template_kwargs` overrides matching defaults; reserved message/BOS/EOS keys and invalid value types remain rejected. For example, a template that consumes `reasoning_effort` can receive `"xhigh"` from these variables. An arbitrary variable has an effect only when the chosen template actually uses it. There is no separate mechanism that forces a model to generate hidden reasoning.

Sampling defaults apply to requests that omit the respective field: `--temp` (0–2), `--top-p` (0–1), `--top-k` (0–100000), `--min-p` (0–1) and `--n-predict` (1–131072). Explicit request settings take precedence, including explicit zero values; request generation limits and context ceilings are still enforced. Without these switches, existing server sampling defaults remain unchanged.

A request on `/v1/chat/completions`, `/v1/completions`, `/v1/responses` or `/v1/messages` that names no output limit, or 0, is answered until the model ends or the context is full. A server started with `--n-predict` uses that number instead. Where several slots share one smaller cache (`LEXI_QWEN4EXP_CACHE_CELLS`), such a request gets at most half the context. An answer cut at a limit says so (`length`).

`--tensor-parallel N --tensor-parallel-devices LIST` (off by default; Inkling 2 and Qwen3.8 Flash-Next on Vulkan) splits the model's experts across N ranks. LIST names one Vulkan device number per rank, and a number may repeat. The options win over the matching environment switches. A value the engine cannot use is named in a warning at the start and the start goes on: a rank without a readable device number runs on the first device, and a model without tensor parallel runs on one device. What is split, what was measured and the limits are on [LexiEngine-Inkling-2](LexiEngine-Inkling-2).

`--reasoning-loop ACTION[,key=value...]` says what happens when an answer goes round in circles; the Panel has it on Parameters as **Reasoning loop action** and **Reasoning loop thresholds**, and a request can carry its own in `reasoning_loop`, for example `"recover,cut_repeats=on"` or `{"cut_repeats":"on"}`. With `cut_repeats=on` (off by default), an answer that is not streamed and that the guard ended is sent with the repeated text at its end once. It still says `length`, and `usage.reasoning_loop` gives the number of repeats.

## Reasoning response format

`--reasoning-format auto` is the default. For chat output that opens `<think>...</think>`, LexiEngine puts the thought text in `choices[0].message.reasoning_content` and the visible answer alone in `choices[0].message.content`. Streaming chat emits the corresponding `delta.reasoning_content` and `delta.content` frames. Delimiters split across generation events are held back so they do not appear in either field. When generation stops before `</think>`, `content` is empty. The previously supported thought-channel template also continues to be separated.

`--reasoning-format none` disables this output separation and preserves the raw generated text in `content`, including thought delimiters. This is an output-format selection, not a switch to disable reasoning in the model. To disable the template's thinking mode, use `enable_thinking:false` when the template supports it.

Example nonstreaming response excerpt:

```json
{
  "choices": [{
    "index": 0,
    "message": {
      "role": "assistant",
      "reasoning_content": "intermediate text",
      "content": "final answer"
    }
  }]
}
```

The reasoning separation applies to the native chat-completions route; non-chat compatibility endpoints retain their own output contracts. Structured/tool outputs continue to be verified before client-visible structured events are emitted. A template may produce other, currently unsupported reasoning formats; they are not inferred or silently relabeled. None of these options guarantees a particular model capability, performance, or device-backend qualification.

## Reasoning level in a request

A chat request may carry `reasoning_effort` (`none`, `minimal`, `low`, `medium`, `high`, `xhigh`; `off` is the same as `none` and `max` the same as `xhigh`). For a model whose chat template has a thinking switch, any level other than `none` turns thinking on and `none` turns it off. A model whose template names its own levels gets them under its own names. Qwen4's are `off`, `low`, `high` and `xhigh`; for it `minimal` is read as `low` and `medium` as `high`. Qwen3.8 Flash-Next and Qwen3.8 27B take `low`, `medium` and `xhigh`; for them `minimal` is read as `low`, `high` as `xhigh`, and `none` turns thinking off. For a model whose template cannot think, a level other than `none` is answered with 501: the engine does not invent reasoning.

## Conversation history

An assistant message in the history may carry the `reasoning_content` it was returned with. By default it is accepted and left out of the prompt. In requests with tools, `LEXI_HISTORY_THINKING=on` hands it to the model's chat template, which decides what of it the model sees; `off` leaves it out, and `auto`, the default, leaves it out for every model. On any other role the field is refused. A `tool` message may carry the function's `name` beside its `tool_call_id`; the id is what pairs it with its call. Results sent without an id are taken in their order, each for the next call without a result.

## Tools

When the chat template in use renders tools itself (most current models' templates do), the request's `tools`, earlier assistant `tool_calls` and `tool` results are given to the template in its own terms, so the model sees its trained format. Calls are read in the JSON form (`<tool_call>{"name":...,"arguments":{...}}</tool_call>`) and in the function form (`<tool_call><function=NAME><parameter=KEY>VALUE</parameter></function></tool_call>`); in the function form a value is text when the tool's schema says the parameter is a string and is otherwise read as JSON when it is JSON. With a template that has no tool support, and for a request that forces one named tool, the engine uses its own tool prompt.

Every call is verified against its tool's schema before it is returned. Output that only looks like a call is returned as the assistant's text, unless `tool_choice` required a call, in which case it is an error.

**Schemas.** A tool marked `"strict": true` must use a closed object schema with all properties required, and is refused otherwise. A tool that is not strict may use ordinary JSON Schema: an object without `additionalProperties`, `default`, a nullable `anyOf`, `pattern`, `format`, numeric and length bounds, `$ref`. What the engine cannot enforce while decoding is widened to the nearest thing it can, never narrowed, with one exception that follows common practice: an object that lists properties and says nothing about others accepts only the listed ones. The model is shown the schema as the client wrote it.

## Memory plan without loading (new in `990f5c8`, December 5, 2026)

`lexi-engine plan --json -m MODEL -c CTX --cache-type-k K --cache-type-v V --backend B --devices D` prints what the
model would need with those settings, without loading it: weights, attention cache and working memory on each card,
what stays in host memory, the largest context that fits, and `status` `fit`, `refused` (with the reason) or
`unsupported` (no planner for this model and backend, named). Optional `--mmproj`, `--spec-type`, `--tensor-layout`
and `--keep-free-mib` describe the rest of a launch. Today it plans Qwen4 and Gemma 4 on Vulkan. The Panel's memory
calculator and Fit use it for Lexi Engine instances.

**Planning beside a running instance.** The planner reads the free memory on each card from the driver, so memory a
running instance already holds counts as taken. `--held-mib ORD=MIB[,ORD=MIB]` gives that memory back to the plan:
for each listed card (by its Vulkan ordinal, which must be one of `--devices`) the plan counts that many MiB as free,
never more than the card's total. The answer then carries `device_memory`, one row per card with `ordinal`,
`total_bytes`, `held_mib`, `free_before_bytes` and `free_after_bytes`; without `--held-mib` the answer is unchanged.
A zero, a repeated card or a card not in `--devices` is refused before the model file is opened. The Panel passes the
memory its running Lexi Engine instance holds on each card, so the calculator answers for the instance's own
settings while it runs.

## Speculation with the model's own draft head

`--spec-type draft-mtp` (or `mtp`) decodes with the draft head the model file carries, with no second model:
`--spec-draft-n-max N` says how many tokens are drafted ahead per round. The text is the same as without drafting.
Qwen4 on Vulkan drafts one or two tokens ahead. A speculation option a runtime does not support is refused at start
by name. Never give a full-size model as `--spec-draft-model`: that option takes a separate small draft model.

## Arithmetic on the CPU

On the CPU the engine multiplies quantized weights (Q8_0, Q2_K to Q6_K, Q8_K and IQ4_XS) with the activations in
32-bit floating point, against the exactly decoded weights. Every CPU lane works this way: Qwen3.x and dense Qwen3,
the Qwen4 and Flash-Next trunk, Gemma 4 (with E4B and MedGemma), and the experts that Nemotron-H keeps in system
memory. The graphics card lanes compute with the same 32-bit activations, so the CPU and the card read a prompt the
same way. Checked on December 5, 2026 with Qwen4-35B-A3B (UD-Q4_K_M): for the chat turn "In one sentence, why does ice
float on water?" the Vulkan lane and the CPU lane picked the same 12 tokens, and the gap between each of the eight
leading candidates and the winner differed between the two lanes by 0.0001 to 0.0003.

The integer path is there on request: with `LEXI_CPU_INT8_ACTIVATIONS=1` in the engine's environment, the CPU
products round each block of 32 activations to signed bytes and use the integer kernels. That moves the scores a
little (on a 442-token prompt by up to about 1.06 against the exact path). The older switches
`LEXI_QWEN4EXP_EXACT_TRUNK=1` and `LEXI_GEMMA_CPU_REFERENCE=1` are still accepted and ask for what is already the
default. The load line in the instance log names the arithmetic each lane uses.

## Included, off by default

These parts of the engine are included and stay off unless their switch, an environment variable set for the
engine, is given. Rows marked *media* exist only in an engine built with media support.

| Part | Switch |
|---|---|
| Decision backends for a fleet | `LEXI_FLEET_DECISIONS` |
| Scores at given prompt positions, `POST /v1/score`, and reasoning traces, `/v1/om/trace` (Qwen4 and Inkling 2 on Vulkan) | `LEXI_QUALITY_SCORES=1` |
| Requests of other agent programs, taken as they send them | `LEXI_AGENT_HTTP_COMPAT=1` |
| Tool calls that a model writes as text | `LEXI_TEXT_TOOL_COMPAT=1` |
| Tool calls whose opening tag has lost its start | `LEXI_CUT_TOOL_TAG=1` |
| The text model and the picture, sound and video jobs of one engine take turns on the card (*media*) | `LEXI_MEDIA_CARD_QUEUE=1` |
| LexiOS placement | `LEXI_LEXIOS_PLACEMENT` |
| Experts read from an SSD | `LEXI_MOE_SSD` |
| Picture input for Gemma 4 | `LEXI_GEMMA4_VISION=1` |
| GPT-OSS on the processor | `LEXI_GPT_OSS_CPU` |
| Mistral and Phi on the processor | `LEXI_WIR_MISTRAL_PHI_CPU` |
| Diffusion language models | `LEXI_DLM` |
| Qwen4 prompt products in 16-bit floating point (faster prompts; the output is not bit for bit the same) | `LEXI_QWEN4EXP_PROMPT_MATRIX=1` |
| Inkling 2's faster prompt attention kernel (not bit for bit the same) | `LEXI_INKLING_ATTN_FLASH=1` |
| Diffusion image models (*media*) | `LEXI_DIFFUSION_DIT=1` |
| Image editing (*media*) | `LEXI_IMAGE_EDIT` |
| Video generation (*media*) | `LEXI_VIDEO_OUTPUT` |
| Video input in chat (*media*): MP4 without sound, up to 30 seconds and 120 pictures, of complete pictures or as LexiSuite writes them | `LEXI_VIDEO_INPUT=1` |
| Sound input in chat (*media*) | `LEXI_AUDIO_UNDERSTAND=1` with `LEXI_AUDIO_PROJ` |
| Speech codec (*media*) | `LEXI_TTS_CODEC` |
| Spoken conversations (*media*): a transcribing model, a speaking model and an access key are needed; `LEXI_VOICE_NAME` picks the voice; `LEXI_VOICE_THINKING=1` lets the model think first, which can cost 10 seconds of silence or more. Speech is made on the processor: on 8 cores, 3 seconds of speech take about 17 seconds | `LEXI_VOICE_SESSION=1` |

[Engine switches](Reference-Engine-Switches) lists every switch an operator can set, with its values and its default.

### Scores and traces

`POST /v1/score` takes `application/json` and gives the model's own probabilities at chosen prompt positions; other
requests wait while it runs. The `quality-ladder` tool uses it. `/v1/om/trace` answers one question with the reasoning, the answer and the probability of
every answer token; the `trace-factory` tool uses it.

### Requests from other agent programs

With `LEXI_AGENT_HTTP_COMPAT=1` the chat, Responses and Messages routes take what other agent programs send. Tools
always run in the client, never in the engine. What the engine does not do (a server's own tools, stored history,
padding, log probabilities) is left out and named once in the engine's log; where content is missing, the model is told
so. With `LEXI_TEXT_TOOL_COMPAT=1` the engine also reads calls some models write as text (Python call lists, JSON with
single quotes or a trailing comma) when its own reader finds none. Only functions of the request are taken, and a
repaired call is marked. With `LEXI_CUT_TOOL_TAG=1` it reads a call whose opening tag has lost its start
(`<tool_call>=NAME>`) in the same way. Without these two, such replies come back as text.

### Figures of a swarm

`GET /v1/swarm/steps` gives the steps of an engine that serves several agents at once. `lexi-engine swarm-figures
--model FILE --steps FILE` reads that answer, saved to a file, and the model file, and prints the time per step, the
tokens per second of device time and the rate of expert reads. It opens no device.

## Waiting for a busy slot

`--queue-wait SECONDS` (default 0) makes a generation request wait up to that long for a free slot instead of being answered `429 inference_busy` at once. A client that sends two requests at the same moment to a one-slot server then has both answered, one after the other.
