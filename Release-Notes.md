# Release notes

## `5b5d65a` · December 24, 2026 · Testing Image 32

**921 changes since Testing Image 31 (`780bccb`, December 19): 270,893 more lines of Rust and 95 new crates. Qwen4 reads a long prompt 34% faster at a 262,144-token context and writes 5% faster, with the same answers. The Panel opens as a web desktop. Several LexiAgent agents work at once on one engine. Gemma 4 answers on cards it nearly fills. The Linux entry is Linux 7.4.**

The complete list of changes is on [Every change in 5b5d65a](Changes-5b5d65a).

#### Speed

Qwen4-35B-A3B UD-IQ4_XS on one Radeon RX 7900 XTX, a prompt of 30,105 tokens, the same model file and settings on both versions, 4-bit cache, December 23, 2026, `5b5d65a` measured on an engine built from the engine source of this version, in tokens a second:

| | `780bccb` | `5b5d65a` |
|---|---:|---:|
| Reads, 262,144-token context | 1,616 | 2,165 |
| Writes, 262,144-token context | 130 | 137 |
| Reads, 131,072-token context | 1,817 | 2,276 |
| Writes, 131,072-token context | 131 | 137 |
| Reads, 131,072-token context, with the draft head | 1,618 | 2,259 |
| Writes, 131,072-token context, with the draft head | 168 | 177 |

The answers are the same: 151 of 151 test answers identical to `780bccb`, among them 90 of 90 structured requests, 48 of 48 agent coding tasks and all planted facts from prompts of up to 235,009 tokens.

#### Web desktop

- The Panel's pages open as windows on a desktop (`/rust/desktop`) with workspaces, a menu that finds every page, widgets and keys you can choose. On a phone it is a full-screen launcher. The classic Panel stays the start page.
- Windows of its own for Files, Terminal, Chat, Models, Instances and Updates. A notice tells when a model is loaded, a download ends or an answer is complete.
- **Remote screens** shows the screen of another computer that runs a VNC server, and the desktop of this one, in a window.

#### LexiAgent

- `lexi-agent swarm start` and the Swarm page run several agents at once on one engine, each with its own task or its own part of one.
- **Plug-ins** and **Hooks and rules** have Panel pages: every part of a plug-in is shown before it is installed, and **Try a call** says what a session would decide and why.
- **Agent launcher**: define an agent once, start it as a session, and have its answer judged against its own success list.
- On a Raspberry Pi the GPIO tools take header pins, show which pins a bus uses, and list the I2C addresses that answer.

#### Engine and models

- Gemma 4 E4B and MedGemma 2 E4B answer on a 6 GB card, and Gemma 4 31B with a 262,144-token context on a 24 GB card: what does not fit on the card is read from system memory.
- Gemma 4 and MedGemma 2 see tool calls and their results where Google's own chat template puts them, on every API route and in LexiAgent.
- Qwen3.8 Flash-Next and Qwen3.8 27B think as long as the request's effort level asks.
- A request that names no output limit is answered until the model ends or the context is full.
- **Spoken conversations** (`LEXI_VOICE_SESSION=1`): talk with the model on the Speech page and hear its answer.
- **Measured quantization** makes a Qwen4 model smaller on your own text, and 34 offline tools run from the Panel as jobs.
- Training on chat data works for every model the trainer can train.

#### LexiOS and the image

- The Linux entry is Linux 7.4, unmodified.
- The boot menu has a third entry, **3 LexiKernel (GPU)**, the LexiKernel entry for a Radeon RX 7900 series card. Without such a card it runs on the processors.
- **Card test** (GPU menu) checks every graphics card with the image's own programs and compares the result with the last one.
- The `LEXISUITE` volume carries the files of a LexiKernel memory card for the Raspberry Pi 4 and 5 (`raspberry-pi/`).
- Accounts, plug-ins and the approval of an agent's call belong to an administrator who signed in with a password, or to the local user of single-user mode. An API key cannot change them.

#### Tested

921 changes since `780bccb`. 3,405,779 lines of Rust in 863 crates. 30,230 tests passed on this version, none failed:

| Workspace | Passed | Failed |
|---|---|---|
| LexiEngine | 10,059 | 0 |
| Panel | 10,748 | 0 |
| LexiOS with LexiKernel | 9,423 | 0 |

The image passed all ten boot checks, Secure Boot included.

#### Download

- `LexiSuite-5b5d65a-developer.img.xz`, the image, 1,537 MiB, SHA-256 `141dfaaaf32f664af38fb5831fe86c35da279fe3c12181d61f48eb076bbc75f3`. It is on the [download page](https://lexipanel.com/download/) and on [Hugging Face](https://huggingface.co/Wa1k3r/LexiSuite).
- The Qwen4-35B-A3B all-in-one image carries `780bccb`, the other all-in-one images `d85535a` (see below and the [download page](https://lexipanel.com/download/)).
- Secure Boot: the image is signed with the same development certificate as the earlier testing images, so a PC that started one of those with Secure Boot on starts this one as it is.

## `780bccb` · December 19, 2026 · Testing Image 31

**380 changes since Testing Image 30 (`d85535a`, December 14), a security and feature release: 67,078 more lines of Rust and 8 new crates. LexiAgent runs on other Linux machines, reaches an engine on another machine over a pinned link, and uses GPIO, I2C, SPI, serial and PWM. The Panel lists every engine switch and passes every launch parameter on. The engine gives the same answers at the same speed as `d85535a`.**

The complete list of changes is on [Every change in 780bccb](Changes-780bccb).

#### LexiAgent on other Linux machines

- The image's `LEXISUITE` volume carries LexiAgent for 64-bit ARM Linux (`agent/linux-arm64/`) and 64-bit Intel/AMD Linux (`agent/linux-x86_64/`): the program, `install.sh`, an AppArmor profile, a udev rule for PWM, a short guide and checksums.
- `install.sh` installs for one account or for all, and `--uninstall` takes it away again. See [LexiAgent](LexiAgent).

#### An engine on another machine

- `lexi-engine --tls-auto` makes the engine's own identity once, keeps it, and serves TLS 1.3 with hybrid post-quantum key exchange only. The start line prints the pin.
- LexiAgent reaches it with `--endpoint https://HOST:PORT/v1 --endpoint-pin HEX` and reads the engine's key from a file only its owner can read (`--model-key-file`).
- In the Panel, the Model connection section of the LexiAgent page sets it up. See [LexiEngine on the network](Engine-Network-Access).

#### GPIO, I2C, SPI, serial and PWM

- LexiAgent reads and drives the lines, buses and ports that the person's allow-list names, and nothing else. Every output change is asked first and recorded.
- The Panel's LexiAgent page edits the allow-list and reads the lines.

#### Languages

- 4,256 more interface texts translated across 44 languages, so far more of the Panel follows the chosen language. Texts that are not translated yet stay in English.

#### Engine switches and launch parameters

- An **Engine switches** page lists every switch the engine reads, with its help, default and running value, and saves the operator switches; `lexi-ctl parameters switches` does the same from the terminal.
- A launch parameter outside the checked range is passed on with a warning, by the Panel and by the engine, instead of being refused. A short memory estimate is a warning too.

#### Placement in memory and on disk

- `--tensor-placement auto|ram|file` for Qwen4 on the processor and on Vulkan and for Gemma 4 on Vulkan; Qwen4 on Vulkan keeps the experts that do not fit in a packed file.
- `--prefix-archive-mib`: Qwen4 on the processor keeps prompt prefix states in files on disk and restores them exactly.

#### For agent clients

- A request with fields the engine does not use is served, with a notice that names each field.
- A reasoning-loop guard ends a reply that repeats itself, and control tokens inside a message are read as text.

#### The Panel and lexi-ctl

- `lexi-ctl` covers the whole Panel; the [Panel command line](Panel-Command-Line) page lists its topics.
- Development tools pages over the `lexi-dev` kit: Rust projects, objects, shaders and the Loom compiler.
- Crash messages from other machines: a Fleet setting chooses which machines are heard, fleet machines only by default.

#### Speed

The engine gives the same answers and the same speed as `d85535a`: checked December 19, 2026 on the same card and model file, 62 of 62 test answers identical, reading and writing speed within 1%. The figures on [Benchmarks](Benchmarks) stand, labeled `d85535a`.

#### Tested

380 changes since `d85535a`. 3,142,138 lines of Rust in 769 crates. 26,503 tests passed on this version, none failed:

| Workspace | Passed | Failed |
|---|---|---|
| LexiEngine | 9,795 | 0 |
| Panel | 7,682 | 0 |
| LexiOS with LexiKernel | 9,026 | 0 |

The image passed all nine boot checks, Secure Boot included.

#### Download

- The image of this version is replaced by the developer image of `5b5d65a`.
- The Qwen4-35B-A3B all-in-one image carries this version: `LexiSuite-780bccb-qwen4-developer.img.xz`, 36.4 GB, 44.6 GB when written (a 64 GB stick or larger), SHA-256 `25df0dbe69ef90686f289c13012b7160fbae06fd0138daa7aca52beacadcaba8`, in its own repository, [Qwen4-35B-A3B-LexiSuite-AIO-Image](https://huggingface.co/Wa1k3r/Qwen4-35B-A3B-LexiSuite-AIO-Image). The other all-in-one images carry `d85535a` (see below and the [download page](https://lexipanel.com/download/)).
- Secure Boot: the image is signed with the same development certificate as the earlier testing images, so a PC that started one of those with Secure Boot on starts this one as it is.

## `d85535a` · December 14, 2026 · Testing Image 30

**446 changes since Testing Image 29 (`f13f84e`, December 12), the largest release so far: 464,015 more lines of Rust and 207 new crates. The image is the developer image: it carries a complete offline Rust development kit. LexiAgent gains an agent swarm, Knowledge and Tables. Fit and abliteration take a model of any precision. Qwen4 reads long prompts 10 to 16% faster, with the same answers.**

The complete list of changes is on [Every change in d85535a](Changes-d85535a).

#### The developer image

- The image carries a development kit: a Rust toolchain, an offline crate store and the `lexi-dev` tools, 30 command families to build, test, format, lint, search, edit, document, benchmark and version Rust projects on the machine itself, with no network.
- Turn it on in the Panel under LexiAgent; the Terminal and LexiAgent then use it in your own project folders.
- The kit is written in LexiSuite's own Rust: 341,576 lines, including its own version control, HTTP client, regular expressions, linker planning and image tools.

#### Agent swarm

- One lead agent splits a task among workers that run on the same engine, checks their results, retries or gives up by rule, cancels branches and records every decision.
- The Swarm page shows each run as it goes and can cancel it.

#### Knowledge, Tables, Skills and Prompts

- **Knowledge.** LexiAgent searches your documents and answers with the passages it used.
- **Tables.** Questions about a CSV file in the workspace are answered exactly, by computing them, not by guessing from the text.
- **Skills and Prompts.** Pages to see, edit and test the agent's skills and prompts, a prompt builder, and a course on writing prompts.

#### Fit and abliteration from any precision

- A model of any precision can be the source of Fit and of abliteration. Below full precision the Panel says what that means for the result, an 8-bit source a note and a lower one a caution, and goes on.

#### Memory and models

- Switching the main model uses the engine's own memory plan, so a model is admitted at the context it can really hold: Qwen4-35B at a 262,144-token context on a 24 GB card.
- Chat answers straight after a model switch.
- Adapter training on the graphics card (Vulkan) is in the images.

#### Speed

Qwen4-35B-A3B on one Radeon RX 7900 XTX reads prompts 10 to 16% faster than on `f13f84e`: 2,151 tok/s on a 250,348-token prompt (1,947 before), first token after 503,973 tokens in 261.2 s (291.5 before). Writing is the same. [Benchmarks](Benchmarks) has the method.

#### Tested

446 changes since `f13f84e`. 3,075,060 lines of Rust in 761 crates. 25,915 tests passed on this version, none failed:

| Workspace | Passed | Failed |
|---|---|---|
| LexiEngine | 9,688 | 0 |
| Panel | 7,205 | 0 |
| LexiOS with LexiKernel | 9,022 | 0 |

The image passed all nine boot checks, Secure Boot included.

#### Download

- The image of this version is replaced by the developer image of `780bccb`.
- `LexiSuite-d85535a-qwen4-developer.img.xz` (the developer image with Qwen4-35B-A3B in its model folder), 36.3 GB, 44.6 GB when written (a 64 GB stick or larger), SHA-256 `6c35fe7e0c8b21ea4d94ad13ef4289ade02d30e7a9809ff6774204d693468776`.
- It is on [Hugging Face](https://huggingface.co/Wa1k3r/LexiSuite) and in its own repository, [Qwen4-35B-A3B-LexiSuite-AIO-Image](https://huggingface.co/Wa1k3r/Qwen4-35B-A3B-LexiSuite-AIO-Image).
- Secure Boot: the images are signed with the same development certificate as the earlier testing images, so a PC that started one of those with Secure Boot on starts this one as it is.

## `f13f84e` · December 12, 2026 · Testing Image 29

**421 changes since Testing Image 28 (`4431349`, December 10). Qwen4 drafting keeps the answers: with its own draft head the engine writes the same text as without it, and all 120 of its tool calls were valid. Structured requests: 90 of 90 came back as the right tool call with valid JSON that matches its schema, on the engine as shipped. LexiEngine now trains adapters on packed model files with its own code. Tool calls and the chat, Messages and Responses APIs hold up through long agent sessions, and the engine picks its graphics-card kernels by what the card can do. The Linux boot entry is Linux 7.4-rc6.**

The complete list of changes is on [Every change in f13f84e](Changes-f13f84e).

#### Drafting

Qwen4-35B-A3B drafts a token ahead with the model's own draft head, and the main model checks it.

- **Drafting.** Measured on December 12, 2026 on the engine as shipped in `f13f84e`, with Qwen4-35B-A3B UD-IQ4_XS: 24 agent coding sessions (4 tools, up to 12 turns, 65,536-token context), once plain and once with the model's own draft head one token ahead. Every tool call was valid against its schema (121 of 121 plain, 120 of 120 drafting).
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

- The image of this version is replaced by the developer image of `d85535a`.
- Secure Boot: the image is signed with the same development certificate as the earlier testing images, so a PC that started one of those with Secure Boot on starts this one as it is.
