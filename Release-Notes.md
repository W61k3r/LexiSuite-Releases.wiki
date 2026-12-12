# Release notes

## `f13f84e` · December 12, 2026 · Testing Image 29

**421 changes since Testing Image 28 (`4431349`, December 10). Qwen4 drafting keeps the answers: with its own draft head the engine solved the same 23 of 24 agent coding tasks as without it, and all 120 of its tool calls were valid. Structured requests: 90 of 90 came back as the right tool call with valid JSON that matches its schema, on the engine as shipped. LexiEngine now trains adapters on packed model files with its own code. Tool calls and the chat, Messages and Responses APIs hold up through long agent sessions, and the engine picks its graphics-card kernels by what the card can do. The Linux boot entry is Linux 7.4-rc6.**

The complete list of changes is on [Every change in f13f84e](Changes-f13f84e).

#### Drafting

Qwen4-35B-A3B drafts a token ahead with the model's own draft head, and the main model checks it.

- **Drafting.** Measured on December 12, 2026 on the engine as shipped in `f13f84e`, with Qwen4-35B-A3B UD-IQ4_XS: 24 agent coding sessions (4 tools, up to 12 turns, 65,536-token context), once plain and once with the model's own draft head one token ahead. Both ways 23 of 24 tasks were solved and every tool call was valid against its schema (121 of 121 plain, 120 of 120 drafting); 21 of the 24 sessions were word for word the same on every turn.
- Gemma 4 and Maxwell drafting follow the same rule.
- `/health` and `/v1/models` say whether drafting is on, and `--spec-type none` turns it off.

#### Structured requests

- Measured on December 12, 2026 on the engine as shipped in `f13f84e`, with Qwen4-35B-A3B UD-IQ4_XS (65,536-token context, one request at a time): 90 requests that each need one tool call with arguments matching a JSON schema came back with 90 of 90 calls to the right tool, once, with valid JSON that matches the schema and the expected values; 10 of 10 plain questions were answered without a tool call.

#### Training adapters in the engine's own code

- LexiEngine's own Rust code now trains low-rank adapters (LoRA) directly on packed model files: the IQ4_XS and Q6_K base weights stay packed while the adapter's gradients run through them, including the grouped products of a mixture-of-experts model. The backward passes of the routed-expert and attention blocks and the AdamW optimizer are part of it, checked end to end on a small model in the same mixed layout.
- It is in the engine's source as a library with its tests (`lexi-ml-train`, `lexi-engine-train-kernels`): 98 tests passed, none failed, on `f13f84e`.

#### Speed

Measured on version `f13f84e` (December 12, 2026) on one Radeon RX 7900 XTX, with Qwen4-35B-A3B UD-IQ4_XS at a 65,536-token context (3 runs a cell, medians): 162.4 tokens a second writing after a 45-token prompt and 147.0 after 57,549 tokens, 199.1 and 178.6 with the model's own draft head, and 2,432 to 2,462 reading a prompt. llama.cpp b13132, measured on December 10 on the same file and card, wrote 85.0 to 98.0 tokens a second, and 100.2 to 110.9 with its own draft mode at depth 1. At long context, with the rotated 4-bit cache (q4_0h) and one run a cell: after a 250,348-token prompt LexiEngine gave the first token in 129.1 seconds and wrote 125.3 tokens a second (llama.cpp b13132 with q4_0 on December 10: 429.0 seconds and 67.9); after 129,877 tokens, 63.8 seconds and 136.9 (llama.cpp: 164.6 and 78.4); after 503,973 tokens at a 524,288-token context, 291.5 seconds and 102.4. Qwen3.8 Flash-Next (94 GB, on the same 24 GB card, 262,144-token context) gave the first token 27.2 to 27.5, 43.6 to 45.0 and 81.7 to 87.7 seconds after prompts of 16k, 32k and 64k tokens (two runs each). MedGemma 2 E4B wrote 152.1 tokens a second after a 31-token prompt and 87.2 after 56,123 tokens.

[Benchmarks](Benchmarks) has the method and the tables.

#### Tool calls and the APIs

- **Tool calls.** Argument text may spell a call marker, a closing tag or `[TOOL_CALLS]` without cutting the call. Several calls in one reply keep their written order, text between and after calls is kept, and a streamed call only grows. This covers the Qwen, Mistral, Harmony, GLM and Gemma 4 call styles.
- **Schemas.** Strict schemas refuse values that could hold undeclared fields, a required tool is prompted one way, members come in the order the schema declares, and a reference to a reference is followed.
- **Messages API.** A reply with calls stops with `tool_use`, the final stream event carries the whole usage, and a stream that fails ends with an error.
- **Responses API.** Tool history reaches the model's own template, the model's thought stays out of the answer on every path, and a timeout ends with a failed response.
- **Chat and completions.** Streams show prompt progress while a long prompt is read, and a timeout is closed with `[DONE]`.
- **Chat templates.** More of the template language is read as the reference renderer reads it: `for` with `else`, mapping literals, float and exponent literals, `lstrip_blocks`.

#### Graphics cards

- **Kernels by capability.** A Vulkan device is chosen on its capabilities, never on its name. Each compute kernel is admitted on what it needs from the device; where a device cannot run one, the engine takes another kernel or refuses the model by name at load.
- **Card memory.** When the card's preferred memory heap is full, a new block may go to another heap the card can use, instead of failing.
- **Qwen4 on a slow drive.** The n-gram table goes to host memory by itself when it fits or when the model file is on a slow drive, and gives the memory back to the routed experts when they need it.

#### The Panel

- **Chat.** Chat keeps following the instance through a model or engine switch, also for a model split over several files. One model listed under two names is one model. A running engine that lists no model yet is shown as loading.
- **Models.** A model that is a link to a file elsewhere is refused when it is saved or started, with the advice to copy or hard-link it, in the page's language.
- **Languages.** Language menus give the English name first, then the language's own name.
- **Remote control.** `lexi-ctl` drives a Panel on another machine over https, trusting it by its certificate fingerprint, and never sends its token over plain http to another machine.
- **Virtual machines.** A guest reaches the host's own loopback services only when they are named on the VM page's new "Guest may reach" list. A forced stop reports the machine stopped once it has really ended.
- **NVIDIA readings.** NVML is opened when `LEXI_HWINFO_NVML=1` is set, and one session is kept for the life of the Panel.

#### Linux 7.4-rc6

The **2 LexiOS on Linux 7.4** boot entry runs the unmodified upstream tag `v7.4-rc6`. The image names its Linux entry from the kernel it was built with.

#### Tested

421 changes since Testing Image 28. 2.60 million lines of Rust. 23,732 tests passed on this version, none failed:

| Workspace | Passed | Failed |
|---|---|---|
| LexiEngine | 8,199 | 0 |
| Panel | 6,545 | 0 |
| LexiOS with LexiKernel | 8,988 | 0 |

The image passed all nine boot checks, Secure Boot included.

#### Download

- `LexiSuite-f13f84e-secureboot-dev.img.xz`, 1012 MiB, SHA-256 `78483dbd365aa2dcd1249d03fa09327771a74ea9516975e2aaed3dcb7f6b04f8`. It is on the [download page](https://lexipanel.com/download/), on [Hugging Face](https://huggingface.co/Wa1k3r/LexiSuite) and on the [Releases page](https://github.com/W61k3r/LexiSuite-Releases/releases).
- Secure Boot: the image is signed with the same development certificate as the earlier testing images, so a PC that started one of those with Secure Boot on starts this one as it is.
