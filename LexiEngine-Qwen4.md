# LexiEngine: Qwen4-35B-A3B

LexiEngine runs Qwen4-35B-A3B, a mixture-of-experts model: it holds 35 billion weights but uses only about 3 billion
of them for each token, so it answers quickly on one graphics card. This page says what the model can do on
LexiEngine, how to set it up in the Panel, and which settings it takes.

New in version `990f5c8` (December 5, 2026). Version `f13f84e` (December 12, 2026) reworks how the model runs on Vulkan ([Benchmarks](Benchmarks)) and adds recovery adapters; with the draft head it writes the same text as without it, every tool call valid. The speeds quoted on this page were measured on version `ad31b74` (December 6, 2026).

## What it can do

- **Chat with a separate thought.** The model thinks before it answers. LexiEngine keeps the thought apart from the
  answer, so a chat window can show or hide it. How hard it thinks is a setting: **Reasoning effort** `xhigh`,
  `high`, `low` or `off` (see below).
- **Use tools.** A client can hand the model a list of tools (functions it may call) and get back a call with its
  arguments, on `/v1/chat/completions`, `/v1/responses` and `/v1/messages`, whole or streamed. A client can also
  require a call (`tool_choice` `"required"`) or name the one tool to call.
- **Read pictures.** With its picture projector file loaded beside the model (a second, small GGUF file that turns a
  picture into tokens the model reads), a chat message can carry PNG or JPEG pictures. Example: send a screenshot and
  ask "which button is greyed out?". Pictures go to `/v1/chat/completions`; see
  [OpenAI-compatible API](API-OpenAI-Compatible).
- **Draft ahead with its own draft head.** The model file carries a small extra layer that guesses the next token.
  LexiEngine checks each guess with the full model and keeps only what the full model would have written, so the text
  is the same as without drafting, only faster. On by choice, see **Speculation** below.
- **Long context.** Up to the 262,144 tokens the model file declares, as far as the card's memory holds them. A
  smaller cache type holds more context in the same memory (see **Cache types** below).

Where it runs: on a **Vulkan** card (AMD, Intel or NVIDIA), which is the full runtime with everything above, and on
the **processor** (`cpu` backend), which serves text only: no drafting and no pictures.

## Set it up in the Panel

1. **Models:** download the model's GGUF file, and for pictures also its projector GGUF. A model file an instance
   already runs from another folder is listed too (see [Models](Panel-Models)).
2. **New instance** (at the end of the row of instances under the header): choose **LexiEngine**, the model, a
   context and the card. On a Vulkan card a new Qwen4 instance starts with the 4-bit cache (`q4_0`), the same context in
   about a quarter of the memory of 16-bit.
3. **Parameters:** the form shows the settings this model takes. Settings it does not use are gathered in the closed
   group **Not used by this model**, each with the reason (for example "Qwen4 Vulkan does not bind LoRA adapters").
   A saved value the model does not accept is shown with a one-press correction.
4. The **Model profile** box on **Parameters** reads the sampling values and thinking modes from the model file
   itself. **Fill in the card's thinking values** (or **non-thinking**) puts them in the form; **Save** keeps them.
5. Press **Start**. If the settings do not fit the card, the engine refuses to start and says how much memory it
   needs.

Before starting, the memory calculator on **Parameters** asks the engine's own planner what the settings need:
weights, cache and working memory on each card, and the largest context that fits. Nothing is loaded to answer
(the engine command behind it is `lexi-engine plan --json`).

## Settings

| Setting (Parameters) | What it does | Values for Qwen4 on Vulkan |
|---|---|---|
| `MODEL` | The model file | a Qwen4 GGUF |
| `MMPROJ` | The picture projector file; empty: no pictures | a Qwen4 projector GGUF (Vulkan only) |
| `CTX` | Context length in tokens | 1 to the model's 262,144, as memory allows |
| `CACHE_TYPE_K`, `CACHE_TYPE_V` | Precision of the attention cache (keys, values) | see **Cache types** |
| `KV_VULKAN_DTYPE` | One cache precision for both, on the card; when set it takes the place of the two above | empty (use `CACHE_TYPE_K` and `CACHE_TYPE_V`), `F16`, `Q8_0`, `Q6_0`, `Q4_1`, `Q4_0H`, `Q4_0` |
| `SPEC_TYPE` | Speculation (drafting) | `none` or `mtp` (the model's own draft head) |
| `SPEC_DRAFT_MAX` | Tokens drafted ahead per round | `0` (the engine's default, one), `1` or `2` |
| `REASONING_EFFORT` | Default thinking level when a request names none | empty (the template's default), `xhigh`, `high`, `low`, `off` |
| `TEMP`, `TOP_P`, `TOP_K` | Default sampling | empty: the engine default; the model profile fills in the file's own values |
| `PARALLEL` | Conversations served at once | `1` on Vulkan |

Not used by Qwen4 on Vulkan, and shown under **Not used by this model** with the reason: LoRA adapters
(`LORA_ADAPTER`, `LORA_SCALE`), typed decisions (`LE_DECISIONS` and its settings), `THREADS`, a separate draft model
(`SPEC_DRAFT_MODEL`, `INKLING_DRAFT`), `MTP_ADAPTIVE` and `IMAGE_MIN_TOKENS`. On the processor also `MMPROJ`
(no pictures) and speculation (`SPEC_TYPE` `none` only).

### Cache types

The attention cache holds what the model has read so far. Its precision decides how much context fits in memory and
how closely the model follows a long text:

| Type | Bits per value | Note |
|---|---|---|
| `f16` | 16 | full precision, the most memory |
| `q8_0` | 8 | about half of `f16` |
| `q6_0` | 6 | |
| `q4_1` | 4 | 4-bit with an offset |
| `q4_0h` | 4 | 4-bit after a rotation that spreads each row's values first; of the 4-bit types the closest to `f16` |
| `q4_0` | 4 | the smallest; the default of a new Vulkan instance |

Keys and values use the same type, or 8-bit keys (`q8_0`) with 4-bit values (`q4_0`, `q4_1`, `q4_0h` or `iq4_nl`).
Any other pair is refused at start with the pairs that work.

### Speculation

Set `SPEC_TYPE` to `mtp` and `SPEC_DRAFT_MAX` to `1` or `2`. The answer is the same as without drafting; only the
speed changes. Since `f13f84e` this holds exactly on long prompts too: a verify chunk is never skipped, and the verify rows use the decode step's own arithmetic. On the integration build of December 9, 2026, whose engine code `f13f84e` carries, plain decoding and drafting one to three tokens ahead gave the same text on three test prompts (code, prose, a summary). Models whose expert mix uses Q6_K matrices can draft as well.

The draft head scores the first 65,536 token ids by default; `LEXI_QWEN4EXP_MTP_HEAD_ROWS=0` makes it score all of them. After a reduced head it also scores up to 4,096 of the sequence's own rare tokens (`LEXI_QWEN4EXP_MTP_HEAD_EXTRA`, a row count), so words the text keeps using can still be drafted.

On `ad31b74`, with the draft head on, it writes 134.9 tok/s after a 45-token prompt and 117.7 tok/s after a 57,550-token prompt, against 99.5 and 89.8 tok/s without it (LexiEngine `ad31b74` on December 6, 2026, Qwen4-35B-A3B UD-Q4_K_M at a 65,536-token context on one Radeon RX 7900 XTX capped at 291 W, 256 tokens written after each prompt, temperature 0, thinking off).

### Recovery adapter (new in `f13f84e`)

The Vulkan runtime can load one recovery adapter at start: a GGUF LoRA adapter made for this model file. Set `LORA_ADAPTER` to its absolute path and, if needed, `LORA_SCALE` (greater than 0, at most 100; 1 is as trained). The runtime admits only an adapter that fits every projection of the loaded model, and an adapter needs tensor parallel off. The Panel shows `LORA_ADAPTER` only when the engine build reports that it supports recovery adapters on Vulkan.

## Measure and tune it

- **Bench** measures the instance: speed at several conversation depths with a margin of error, an A/B comparison of
  two settings, and how many conversations at once it serves within a time target. See
  [Benchmarks and Evals](Panel-Benchmarks-and-Evals).
- **Optimize** takes its list of things to try from the engine: the draft head (off, one or two tokens ahead), the
  context, the cache type (checked for quality beside speed, never chosen on speed alone), reasoning effort and
  sampling. It puts the saved settings back afterwards. See [Optimizer](Panel-Optimizer).
- **Fit** makes a smaller model file with the suite's own quantizer and plans it against the card. See
  [Fit Lab](Panel-Fit-Lab).

Version `5b5d65a` gives the same Qwen4 answers as `780bccb`: 151 of 151 test answers identical, December 23, 2026, on the same card and model file. It reads and writes faster. Qwen4-35B-A3B UD-IQ4_XS on one Radeon RX 7900 XTX capped at 291 W, a prompt of 30,105 tokens, 200 tokens written, the same file and settings on both versions, `5b5d65a` measured on an engine built from the engine source of this version, the rotated 4-bit cache q4_0h, in tokens a second:

| Context and mode | Reads, `780bccb` | Reads, `5b5d65a` | Writes, `780bccb` | Writes, `5b5d65a` |
|---|---:|---:|---:|---:|
| 262,144, plain (mean of two runs) | 1,616 | **2,165** | 130 | **137** |
| 131,072, plain (one run) | 1,817 | **2,276** | 131 | **137** |
| 131,072, drafting one token (one run) | 1,618 | **2,259** | 168 | **177** |

The figures below were measured on `d85535a` and keep that label.

Speed on version `d85535a` (LexiEngine `d85535a` on December 14, 2026; llama.cpp b13335 on December 15, 2026; Qwen4-35B-A3B UD-IQ4_XS at a 65,536-token context on one Radeon RX 7900 XTX capped at 291 W, the same file on each, 256 tokens written after each prompt, medians of 3 runs; LexiEngine and llama.cpp draft one token ahead with the model's draft head):

| What | LexiEngine, drafting | plain | llama.cpp b13335, drafting | plain |
|---|---:|---:|---:|---:|
| Writes after a 45-token prompt | **198.7 tok/s** | **162.7 tok/s** | 115.9 tok/s | 101.8 tok/s |
| Writes after a 3,659-token prompt | **189.4 tok/s** | **155.0 tok/s** | 114.6 tok/s | 100.6 tok/s |
| Writes after a 14,339-token prompt | **188.3 tok/s** | **151.5 tok/s** | 112.0 tok/s | 98.5 tok/s |
| Writes after a 57,549-token prompt | **181.1 tok/s** | **145.7 tok/s** | 103.6 tok/s | 91.7 tok/s |

LexiEngine `d85535a` reads prompts of 3,659, 14,339 and 57,549 tokens at 2,783, 2,851 and 2,796 tok/s (llama.cpp b13335: 2,561, 2,726 and 2,527).

At a 262,144-token context with a 4-bit cache on each, after a 250,348-token prompt and drafting on each, LexiEngine writes 150.0 tok/s against 88.0 on llama.cpp b13335; the first token comes after 115.1 s on LexiEngine and 115.2 s on llama.cpp (December 15, 2026, one after another). All results are on [Benchmarks](Benchmarks).

**Steady prompt times.** On Vulkan the runtime lends spare cache memory to the experts while it reads a prompt and
takes it back afterwards. A prompt that borrowed nothing goes straight on. On a Radeon RX 7900 XTX, none of 45 prompts in a repeated run
paused, with the same seeded text written in every run.

## Engine command line

The Panel builds the command for you. To run the engine by hand:

```sh
lexi-engine --backend vulkan --model Qwen4-35B-A3B.gguf --ctx-size 32768 \
  --cache-type-k q8_0 --cache-type-v q4_0 \
  --mmproj Qwen4-35B-A3B-mmproj.gguf --spec-type draft-mtp --spec-draft-n-max 1
```

The file names are examples. The engine refuses by name any speculation option this runtime does not support.
[Engine API](Engine-API) lists the options.
