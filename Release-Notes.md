# Release notes and development image history

**Outcome:** Find what changed, which build the instructions describe and what has actually been tested. LexiSuite is in **active development**, not a generally available, production-qualified release. Versioned Panel changelog entries and USB image revisions are **different release streams**; an image name should not be mistaken for a Panel package version.

## USB images described in the supplied release context

### `f13f84e` · December 12, 2026 · Testing Image 29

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

#### The work behind this version

- **Size of the change.** 465 commits since `4431349` (421 changes and 44 merges) touch 505 files and add 55,493 lines. By kind: 34 new or changed behaviour, 117 fixes, 235 hardening changes, 35 internal (tests, tools, work tried and taken out again).
- **The source now.** 2,604,286 lines of Rust in 6,122 files and 553 crates, with 23,684 test functions, 529 more than `4431349` (research code under `experimental/` is not counted).

#### How this version was tested

- **Full test sweeps of `f13f84e`, December 12, 2026.** Each workspace is built from scratch, and its test programs run three or four at a time; a program that fails beside others is run again alone:

  | Workspace | Passed | Failed |
  |---|---|---|
  | LexiEngine | 8,199 (697 test programs) | 0 |
  | Panel | 6,545 (467 programs) | 0 |
  | LexiOS with LexiKernel | 8,988 (434 programs) | 0 |

  No test program failed, neither beside others nor alone.
- **Integration suites.** The integration suites ran on `f13f84e` on December 11, 2026 and every one passed with none failed: 939 server tests, 812 tests of the Vulkan build and 331 on the graphics card, 3,301 tests of the engine library, 1,793 LexiOS tests, 790 LexiKernel tests, 422 tests of the virtual-machine interface, 320 of the HTTP layer, 290 of the installer, 274 of the quantization code, 255 of the chat templates, 212 of LexiAgent, 126 of the virtual-machine monitor and 98 of the training code.
- **Image.** The image passed its virtual-machine qualification on December 12, 2026: nine of nine checks, six starts with Secure Boot on (LexiKernel and the Linux entry) and three refusals (no enrolled certificate, a tampered kernel, a tampered rollback update), and LexiKernel also started under the AMD IOMMU.

#### Download

- `LexiSuite-f13f84e-secureboot-dev.img.xz`, 1012 MiB, SHA-256 `78483dbd365aa2dcd1249d03fa09327771a74ea9516975e2aaed3dcb7f6b04f8`. It is on the [download page](https://lexipanel.com/download/), on [Hugging Face](https://huggingface.co/Wa1k3r/LexiSuite) and on the Releases page.
- `LexiSuite-f13f84e-qwen4-secureboot-dev.img.xz`, 36.0 GB, with Qwen4-35B-A3B and the speech models inside, SHA-256 `092fbe2d3edf97b8dd31f75a1592ac98d704e03d73e1d86027c8c756e61b2957`: [Hugging Face](https://huggingface.co/Wa1k3r/Qwen4-35B-A3B-LexiSuite-AIO-Image). The model in this image was tested on the card with the image's own engine: 62 of 62 test requests answered on the chat, responses and messages routes, 6 of 6 tool calls returned as structured calls, and prompts of up to 51,244 tokens answered, with the full 262,144-token context.
- `LexiSuite-f13f84e-medgemma26-secureboot-dev.img.xz`, 18.8 GB, with MedGemma 2 26B-A4B, its picture encoder and the speech models inside, SHA-256 `4cd0ca634bc780f2a8ccc5e7fcdf1dcb11794f12d1dc8642eeeff410904ca886`: [Hugging Face](https://huggingface.co/Wa1k3r/MedGemma-2-26B-A4B-it-LexiSuite-AIO-Image). The model in this image was tested on an RX 7900 XTX (24 GB) with the image's own engine binary and the same model files, byte for byte, as recorded when the image was built: 62 of 62 test requests were answered, 62 of 62 of them word for word as by the image of version `ad31b74`; prompts of up to 48,372 tokens were answered; tool calls came back as structured calls on the chat, responses and messages routes (6 of 6); with pictures switched on the model answered the four picture questions correctly (colors and a shape, 4 of 4) (encoder on the card). MedGemma is not for clinical use; Google's Health AI Developer Foundations terms apply to the model.
- `LexiSuite-f13f84e-inkling-secureboot-dev.img.xz`, 19.4 GB, with Inkling-2-Mini, its image tower and the speech models inside, SHA-256 `c910a6897ecac8baa3335806e518bfc70febe68916eb05702914dd9fad65a741`: [Hugging Face](https://huggingface.co/Wa1k3r/Inkling-2-Mini-NVFP4exp-Q8-draft-LexiSuite-AIO-for-AMD-RDNA). The model in this image was tested on an RX 7900 XTX (24 GB) with the image's own engine binary and the same model file, byte for byte, as recorded when the image was built: served with a context of 65,536 tokens (20.6 GB of card memory in use after loading); 3 of 3 short text questions were answered and the model answered the four picture questions correctly (colors and a shape, 4 of 4) (PNG pictures through the chat route); prompts of up to 55,096 tokens were answered.
- `LexiSuite-f13f84e-medgemma-secureboot-dev.img.xz`, 6.9 GB, with MedGemma 2 E4B, its picture encoder and the speech models inside, SHA-256 `7fe923c3b3aa9c22522c50592da23786b063565c52d516b640097316ba020ea4`: [Hugging Face](https://huggingface.co/Wa1k3r/medgemma-2-E4B-it-LexiSuite-AIO-Image). The model in this image was tested on an RX 7900 XTX (24 GB) with the image's own engine binary and the same model files, byte for byte, as recorded when the image was built: 62 of 62 test requests were answered, 59 of 62 of them word for word as by the image of version `ad31b74`; prompts of up to 48,368 tokens were answered; tool calls came back as structured calls on the chat, responses and messages routes (4 of 4); with pictures switched on the model answered the four picture questions correctly (colors and a shape, 4 of 4) (encoder on the card). MedGemma is not for clinical use; Google's Health AI Developer Foundations terms apply to the model.
- Secure Boot: the image is signed with the same development certificate as `ad31b74` (SHA-256 `292771943AD940C7F02F9DB8D69C47BFE6F88F8B6C42E7BCD38E6EDF4D483D8C`), so a PC that started that image with Secure Boot on starts this one as it is.

### `4431349` · December 10, 2026 · Testing Image 28

**450 changes since `ad31b74` of December 6. The Panel serves HTTPS on its own, with no setup. It has a System monitor, and Chat follows the instance you pick. Qwen4's draft head writes exactly the text that plain decoding writes, and the way Qwen4 runs on the graphics card was reworked from prompt reading to the draft head. The quantizer gains a measured remake pipeline with resumable calibration. 256 reviews of the code, each of one area, came back and were read, and 182 changes in this version came from them. One USB image, no cloud; our own code is all Rust.**

The image `6eb9366` of December 9 was an interim development image of this line, not a numbered release; it went out with a short notice only. These notes cover everything since `ad31b74`, including what `6eb9366` already carried. The complete list of changes is on [Every change in 4431349](Changes-4431349).

#### The Panel speaks HTTPS by default

On the **2 LexiOS on Linux 7.4** boot entry and on an internal-disk installation, the Panel now runs its own TLS 1.3 front end on port 8090. You don't need a reverse proxy, and there is no certificate step before the first login.

- **The console tells you what to trust.** The status screen shows `LexiPanel setup: https://<address>:8090/setup` (after enrollment, `LexiPanel: https://<address>:8090/`). Below it is the line `Certificate SHA-256 (compare with the browser's warning):` and the fingerprint in two rows of colon-separated pairs, as browsers print it. The certificate is one the Panel made itself, so the browser warns once. Compare the two fingerprints before you accept it.
- **Clear text stays on the machine.** A clear-text request from the machine itself is still answered (health checks, the console, local tools). A clear-text request from any other host gets only a redirect to `https://`, and nothing of it reaches the Panel.
- **Browsers are told to stay on HTTPS.** Every answer over TLS carries `Strict-Transport-Security: max-age=86400` (one day).
- **The certificate follows the address.** If the machine has an IPv4 address that the Panel's own certificate does not name, the Panel makes a new certificate at its next start. The new certificate keeps the addresses the old one named, and the console shows the new fingerprint. A certificate you supply yourself with `LEXI_TLS_CERT` and `LEXI_TLS_KEY` is never replaced, and if its file carries intermediate certificates the Panel presents the whole chain.

The **1 LexiKernel** entry still serves the Panel in clear text on the local network in this version. Use it on a network you trust.

#### A System monitor in the Panel

**System → System monitor** is a new page and the first entry of the System menu. It shows the machine the way a task manager does, from the Panel's own readers:

- **Tiles at the top**: processors, memory, every GPU, drives, network and the hottest temperature sensor. Each tile has the value now, a line of detail and a chart of the last two minutes, and refreshes every two seconds. A pause control stops the refresh.
- **Details below**: each logical CPU with its use and clock, the memory breakdown, each GPU (use, memory, clocks, power and cap, fan, temperatures, PCIe link), drives with read, write and busy rates and their filesystems, network links, and every hardware sensor.
- **Temperatures against their limits**: a reading turns amber within 15 degrees of its sensor's own limit and red within 5 (80 and 90 degrees for a sensor that states none), in colour and in words.
- **Processes**: the busiest 30, with **Show all**, sortable by every column and with a filter. A process that belongs to a model instance carries the instance's name. Command lines are shown to administrators only.
- **The same data over the API**: `GET /api/system/monitor` and `GET /api/system/processes`.

AMD cards are read from the driver's own files, NVIDIA cards through the sampler when NVML is on. Drive health and network filesystems are not measured in this version. The monitor reads; it has no control to end a process. The **Power and hardware** page now links to the monitor and offers its raw readings as a download instead of printing them.

#### Chat follows the instance

Chat used to hold on to one model name. It now holds on to the **instance**: when you change the instance's model or engine, the conversation keeps working with what that instance serves now.

- The header line of a chat names its instance, engine, model and context, and says **loading model…** or **stopped** when that is the state.
- While a model loads, the list refreshes by itself; you no longer reload the page.
- **Open chat** on an instance card opens a chat with that instance, also while it is still loading.
- If the instance now serves another model, Chat offers to continue with it, as a button. Choosing another model inside a conversation is saved again when the thinking level is "Engine default".

A continuation of a half-written answer still needs the exact model that began it.

#### Drafting gives the same text as plain decoding

Qwen4-35B-A3B drafts tokens ahead with the model's own draft head, and the main model checks them. In this version that check reproduces plain decoding exactly:

- Long prompts no longer skip a verify chunk.
- Verify rows use the same arithmetic as the normal decode step.

On the integration build of December 9, plain decoding and drafting one, two and three tokens ahead gave the same text on all three test prompts (code, prose and a summary). The Panel offers one or two tokens ahead. The later changes to the verify pass in `4431349` are each checked bit for bit against the form they replace. Models whose expert mix uses Q6_K matrices can now draft as well.

The draft head now scores the first 65,536 token ids by default (`LEXI_QWEN4EXP_MTP_HEAD_ROWS=0` scores them all). It also scores the sequence's own rare tokens, so a reduced head still finds the words the text keeps using.

#### Qwen4 on the graphics card, reworked

About a hundred and twenty changes rework how Qwen4-35B-A3B runs on Vulkan. They cover the route and the experts, the fused expert glue, the stream mix, attention, the delta rule, the indexer, prompt tiles for Q5_K, Q6_K and Q8_0, the verify pass of drafted tokens, and the greedy pick across many workgroups. Most of them are on by default. The ones marked "behind a switch" in the change list stay off, and a few that measured slower were taken out again.

Measured on December 10, 2026 on `0cb62e8` on one Radeon RX 7900 XTX (Qwen4-35B-A3B UD-IQ4_XS, 65,536-token context, 3 runs a cell, medians): 158.9 tokens a second writing after a 45-token prompt and 146.1 after 57,549 tokens; 194.3 and 176.7 with the model's own draft head; reading a prompt at 2,426 to 2,452 tokens a second. `ad31b74`, measured again the same day on this file, wrote 19.2 to 19.6 and read 701 to 757 tokens a second. This table uses the UD-IQ4_XS file of the model. It is not comparable with the table published for `ad31b74`, which used UD-Q4_K_M; `ad31b74` was measured again here, on the same UD-IQ4_XS file, the same day. The figures were measured on `0cb62e8`; `4431349` differs from it only in how prompts are read for models wider than 2,048 values, which this model is not. Measured again on `4431349` the same day, the Qwen4-35B-A3B figures are within 2% of those of `0cb62e8`: 158.7 and 145.8 tokens a second writing, 193.4 and 174.4 with the draft head, 2,423 to 2,457 reading. Qwen3.8 Flash-Next (94 GB, on the same 24 GB card, 262,144-token context) was measured on `4431349` on December 10, 2026: the first token came 26.2, 43.0 and 80.9 seconds after prompts of 16k, 32k and 64k tokens (`ad31b74`, measured on another day, December 6: 36.3, 70.1 and 136.4 seconds), and it read those prompts at 610, 744 and 791 tokens a second (441, 456 and 469). With drafting on both engines at depth 1 on `4431349`, LexiEngine wrote 174.4 to 193.4 tokens a second and llama.cpp b13132, with its own draft mode, 100.2 to 110.9. At long context on `4431349`, with a 4-bit cache of the same size on both engines (rotated q4_0h on LexiEngine, q4_0 on llama.cpp) and one run a cell: after a 250,348-token prompt LexiEngine gave the first token in 130.1 seconds and wrote 122.9 tokens a second, llama.cpp b13132 429.0 seconds and 67.9; after 129,877 tokens, 64.2 seconds and 133.2 against 164.6 and 78.4; after 503,973 tokens at a 524,288-token context LexiEngine gave the first token in 287.6 seconds and wrote 102.0 tokens a second.

[Benchmarks](Benchmarks) has the method and the tables.

#### The quantizer: a measured remake of Qwen4

`lexi-engine-quantize` is in the image. Its new `qremake` commands rebuild a Qwen4 checkpoint at a chosen size from measurements instead of rules of thumb. The pipeline:

- **Plan the build.** `plan` and `prepare-fixed` decide the build and keep a store of candidate encodings for each tensor.
- **Calibrate.** `grams` collects the calibration statistics block by block through the CPU reference. It can stop and resume between blocks, so a long calibration spans several sittings, and `fast=1` runs a batched forward on all cores.
- **Fit the candidates.** `fit` fits candidates with GPTQ, weighted round-to-nearest and GSQ, optionally against statistics shrunk toward their diagonal (`shrink=`), stored under a tag of their own (`tag=`).
- **Score the builds.** `teacher`, `query` and `summarize` score finished builds against the full model's own answers.
- **Spend the bit budget.** `propose` spends the budget where the scores say it matters.
- **Write the result.** `stitch` writes the result as split GGUF files and checks every stored piece against its recorded checksum while it copies. `assign-iq4` and `stitch` build IQ4_XS models from pinned per-tensor fits.

**A tag belongs to one calibration corpus.** The first `fit` under a tag records the corpus it was given; a later `fit` under the same tag with another corpus is refused, so results measured under one corpus are never mixed with another. Use a new tag for a new corpus. A store written by an earlier build takes the first corpus fitted into it.

The same release adds the Qwen4 checkpoint import and Gemma 4 mixture-of-experts layers in GSQ-RCO jobs. **No new model file is published with this version.** This release ships the tool, not a new quant. It is a command-line tool, not a Panel function.

#### Also new

- **Launch recommendations.** Creating a new Lexi Engine instance through the Panel API can ask for one. Send `"launch_recommendation": "preview"` to see it, or `"apply"` to use it. The Panel then suggests context, cache, slots, expert placement and memory reserves from the model and the device, gives its reasons, and states which measured benchmark the figures come from. It works only for a fresh instance and only through the API in this version.
- **Recovery adapters for Qwen4.** The Qwen4 Vulkan runtime loads one validated recovery adapter at start (`--lora`, tensor parallel off). The Panel offers `LORA_ADAPTER` only when the runtime reports that it supports it.
- **Steadier tuning and backups.** GPU tuning and the optimizer put the saved device settings back when a run fails late or loses its temperature sensor. Backup retention cleans up after archives that are gone. Closing a terminal no longer waits behind a stalled write.
- **`lexios-trustctl` on the path.** The image places `lexios-trustctl` at `/usr/bin/lexios-trustctl`, so the trust commands of the documentation run as written.
- **LexiAgent can inspect files (off as installed).** Five new tools, `re_identify`, `re_read`, `re_page`, `re_member` and `re_walk`, and the command `lexi-agent re` say what a file is and read inside it without running it. 22 format readers are built in: archives and compression (zip, tar, cpio, ar, gzip, bzip2, xz, zstd, LZ4, 7z, CAB, xar), disk and system images (partition tables, FAT, exFAT, ext2/3/4, SquashFS, cramfs, ISO 9660, UDF), packages and extensions (deb, rpm, MSI, CRX, XPI, VSIX, NuGet), SQLite databases, network captures, certificates and keys (keys by kind only), firmware hex files, system logs, and text and configuration files. The capability is the optional part `reverse-engineering`: turn it on in the owner's `features.json` or with `--enable reverse-engineering` for one run; `lexi-agent doctor` shows its state and its readers. It reads files of the workspace only, through the same gate as `read_file`, and writes nothing. Limits: compressed content inside SquashFS, xar, journal logs, CAB, 7z, and the payload of deb and rpm packages, is listed but not decoded yet; container images are recognised but cannot be inspected yet, and a container image packed as tar is identified as tar unless the format is named; an xz stream that uses a branch-conversion filter is refused by name; comparing two folders on the host is not offered. In the Panel, **System > Software > LexiAgent** shows a **File inspection** row and a read-only **File inspection tools** panel: whether the capability is on and in which file to turn it on, the five tools with what each reads, and the 22 formats. The LexiAgent page of the documentation has the details.

#### The work behind this version

- **Size of the change.** 492 commits since `ad31b74` (450 changes and 42 merges) touch 541 files and add 87,103 lines. By kind: 131 new or changed behaviour, 47 fixes, 178 security, 94 internal (tests, tools, switches that are off by default, work tried and taken out again). By product: LexiEngine 153, LexiPanel 110, LexiOS and LexiKernel 60, the quantizer 63, LexiAgent 35, installers 11, build, tests and documentation 18.
- **1,000 hours.** As of December 10, 2026, its author has put 1,000 hours of direct work into this project.
- **The source now.** 2,569,682 lines of Rust in 6,063 files and 552 crates, with 23,155 test functions, 677 more than `ad31b74` (research code under `experimental/` is not counted).
- **Reviews.** The code was sent out for review in two rounds, each review covering one area: 284 areas went out and 256 reviews came back and were read against the code. 182 changes in this version came from them: 39 were already in the interim build `6eb9366`, 120 more followed from the first round, 23 from the second. 30 further changes close work left from the rounds of November. A new round over the whole tree is running; its results belong to a later version.
- **Format readers.** 24 new crates (`lexi-agent-re-*`), 26,128 lines with 301 tests, hold the readers behind LexiAgent's file inspection tools. Every one was read a second time by another reviewer before it was merged.
- **Replaces `0cb62e8`: Qwen3.8 Flash-Next answers again.** The first build of this image, `0cb62e8` (published on December 10, 2026 and replaced the same day), could not answer on the Vulkan backend with a model of the Qwen4 family wider than 2,048 values: Qwen3.8 Flash-Next (2,560 wide) loaded, and every request ended with "inference failed". `4431349` is `0cb62e8` plus that one correction and its tests; nothing else differs. Anyone who installed `0cb62e8` can either take this image or start the engine with `LEXI_QWEN4EXP_INJECT_NORM=0`. Checked on `4431349` on December 10, 2026: Flash-Next answered four of four requests on the engine binary taken from the image itself (arithmetic, code, a three-turn conversation and a tool call), and it reads a 64k-token prompt at 791 tokens a second (December 10, 2026); `ad31b74` read the same prompt at 469 on December 6, 2026, a different day (the Benchmarks page of the wiki has the table).

#### How this version was tested

- **Full test sweeps of `4431349`, December 10, 2026.** Each workspace is built from scratch, and its test programs run three or four at a time; a program that fails beside others is run again alone:

  | Workspace | Passed | Failed |
  |---|---|---|
  | LexiEngine | 7,936 (670 test programs) | 0 |
  | Panel | 6,392 (463 programs) | 0 |
  | LexiOS with LexiKernel | 8,895 (434 programs) | 0 |

  In the Panel sweep one test program (the Panel library's own tests) failed while it ran beside others and passed when run again alone; it is counted as passed. No other program failed. Three Panel tests that build large files are not part of the sweep; they ran and passed in the large-disk step of merge gate B on this head.
- **Merge gates.** The engine gate and merge gates A and B ran on `4431349` on December 10, 2026: 5,979 engine tests and 756 server tests passed, none failed; gates A and B: exit 0 (10 steps).
- **Image.** The image passed its virtual-machine qualification on December 10, 2026: nine of nine checks, five starts (four of LexiKernel, one of the Linux entry), a check that the loader created its rollback variable, and three refusals (no enrolled certificate, a tampered kernel, a tampered rollback update), and LexiKernel also started under the AMD IOMMU.

#### Not in this version

These are in progress and not in `4431349`:

- the Panel form for launch recommendations (the recommendation is in the API);
- the measured-quantization workflow as a Panel function (it is a command-line tool);
- rotated 4-bit model weights;
- a remade Qwen4 model file;
- decoders for compressed content inside SquashFS, xar, journal logs, CAB, 7z, deb and rpm packages, inspection of container images, and the xz branch-conversion filters;
- the reworked page layout of the Panel (pages as panels, folded pages).

#### Download

- `LexiSuite-4431349-secureboot-dev.img.xz`, 990 MiB, SHA-256 `6b241b9487860369fca0e1a2775017973fe938953cbb23b4b95e414819b29dbf`. It is on the [download page](https://lexipanel.com/download/), on [Hugging Face](https://huggingface.co/Wa1k3r/LexiSuite) and on the Releases page.
- `LexiSuite-4431349-medgemma-secureboot-dev.img.xz`, 6.7 GB, with MedGemma 2 E4B, its picture encoder and the speech models inside, SHA-256 `c93c09259e494da053a6aa65935303d94fdc3e438fcabdfa5aba21c70d9fa0c8`: [Hugging Face](https://huggingface.co/Wa1k3r/medgemma-2-E4B-it-LexiSuite-AIO-Image). The model in this image was tested on the card with the image's own engine: it answered 62 of 62 test requests, word for word as the image of `ad31b74` did, and with pictures on it answered four picture questions correctly. MedGemma is not for clinical use; Google's Health AI Developer Foundations terms apply to the model.
- The all-in-one image with Inkling-2-Mini on [Hugging Face](https://huggingface.co/Wa1k3r/Inkling-2-Mini-NVFP4exp-Q8-draft-LexiSuite-AIO-for-AMD-RDNA) is that of the earlier version `ad31b74`.
- Secure Boot: the image is signed with the same development certificate as `ad31b74` (SHA-256 `292771943AD940C7F02F9DB8D69C47BFE6F88F8B6C42E7BCD38E6EDF4D483D8C`), so a PC that started that image with Secure Boot on starts this one as it is.

*Corrected December 10, 2026: the long-context rows now compare 4-bit caches of the same size, rotated q4_0h on LexiEngine against q4_0 on llama.cpp, and q4_1 on both engines in a second table (LexiEngine had first been shown with q4_1 against llama.cpp's q4_0); the license terms now read as the license states them; the reviews came in two rounds, not three; llama.cpp's drafting range is 100.2 to 110.9 tokens a second.*

### `ad31b74` · December 6, 2026

This version and `990f5c8` (December 5, 2026, published on the site only) together.

**The largest LexiSuite release so far: 711 changes in five days, and 394,000 new lines of Rust. LexiSuite is now 2.51 million lines in 528 crates, up from 2.12 million in 354 at `996260c`. It brings LexiAgent, a complete AI agent written from scratch (55 crates, 81,000 lines, 989 tests). It rebuilds the suite's cryptography so that no single broken math problem opens anything. Qwen4 runs on the graphics card ahead of llama.cpp b13023 when writing, with its own draft head and picture input. MedGemma 2 and Gemma 4 arrive, the engine gains video, voice and sound paths, and the Panel now speaks 45 languages. As always: one USB image, all Rust, our own code, no cloud.**

#### LexiAgent: an AI agent of our own, from the first line

Coding agents are the way many people now work with models. Until now, using one meant handing a project and a shell to a program written by someone else, usually tied to a cloud model. LexiAgent is ours, end to end. It is written in Rust like the rest of the suite, uses no third-party crates, and talks to the model you run yourself on LexiEngine. That model can be on this machine, on another machine on your network, or reached through the Panel.

What it does:

- **Carries a task from request to done.** The loop plans, keeps a task list for longer work, calls tools in order, and can be stopped at any moment. Ctrl-C ends the session and every command it started. Helpers can take sub-tasks, inside limits they cannot escape.
- **Reads and understands a project.** It searches files, folders, patterns and text quickly and within limits. It knows the code itself (symbols, definitions, references) without needing a language server. Project memory files and a digest of the project file keep context across a long session, and history is cut sensibly when the window fills.
- **Changes files safely.** It makes exact edits, new files and patches across many files, applied as one transaction, and each change can be undone. It reads the edit formats models already write, including patch envelopes and their variants, the way GNU patch reads them.
- **Runs commands.** It has a shell tool with a real terminal, background jobs, and a read-only fast lane for harmless commands. On Linux every command runs in a kernel-enforced sandbox: it sees only what the session allows, it has fixed environment values, it can reach the network only through a proxy, and it dies with the session. macOS confinement is built in; Windows confinement is built and waits for its qualification there.
- **Uses Git the careful way.** It gets status, diffs, commits and branches with fixed argument lists and no shell. It works on packed and cloned repositories and was qualified against a real repository, including amend, forced reset, clean and branch delete. It is off unless switched on.
- **Fetches from the web as data, not orders.** Pages and files come through our own HTTP client with an allow list.
- **Connects to outside tool servers.** It is a Model Context Protocol client, and every outside tool sits behind the same gate as the built-in ones. Tool servers that a project already lists are imported for approval and never started unasked.
- **Works with the ecosystem people already have.** It picks up skills (folders of instructions and scripts), a project's slash commands and specialist definitions, hooks that run a project's own checks at the right moments, and plug-ins installed into a private store pinned by digest, from an archive or a marketplace listing.

What makes it trustworthy:

- **One gate decides every call.** Modes, the person's rules and their answers decide each action. A project's settings can only narrow what the person allows, never widen it. A declined call is not asked again. Approvals in the terminal are typed, so a model cannot approve its own request.
- **A shield against text that tries to give orders.** Whatever tools bring back is marked and contained, and so is what outside tool servers return. That text is treated as data, never as approval. A red-team corpus of attacks is run against the assembled session parts.
- **Secrets stay secret.** Secrets are found before a file is read and removed before the model sees them. Keys live in the system's key store.
- **A record that proves itself.** Every decision and every action goes into an append-only, chained log that a reader can verify. The record also keeps the source of every answer.
- **Supervised from the Panel.** The new LexiAgent page under System, Software starts a session against a model instance you choose, answers its questions and stops it. An answer needs an administrator and same-origin proof. The agent pairs with the Panel over the suite's own two-signature TLS, signs its update requests, and needs the owner's own file before pairing, updates or LexiOS change proposals are enabled.
- **`lexi-agent doctor`** probes the sandbox with the confinement commands really get, names any failed check, and tells you what Git still lacks.

It runs sessions on Linux and macOS. The Windows build ships in the Windows installer, and its sessions open once the Windows confinement is qualified there. Desktop control is in the tree with its own tests and joins the program next: screen pictures through a privacy boundary, the native accessibility tree, input, and remote consoles.

#### Built for the day the math breaks ("P=NP hardening")

Nearly all security on the internet rests on a few math problems being hard: factoring large numbers (RSA) and elliptic curves. If quantum computers, or a shortcut found by AI toward the old P versus NP question, make those problems easy, everything signed or encrypted with them opens. This release rebuilds LexiSuite so that no single broken assumption opens anything:

- **New standards, implemented by us in Rust.** These are ML-KEM (FIPS 203), the lattice signature ML-DSA (FIPS 204) and SLH-DSA (FIPS 205), all with every parameter set. LMS with HSS (SP 800-208) is a hash signature small enough for tiny verifiers. SHA-3 and Shamir secret sharing complete the set. Every set is checked against the official test files and against an independent implementation.
- **Everything is signed twice.** Each signature from a classical algorithm has a second one beside it from a different family: a lattice signature, or a hash-based one that rests only on a hash function. Both must verify. This covers system updates (with a rollback that cannot be argued with), the trust store, provenance records, device enrollment, image identity, licenses, evidence and attestation records, release decisions, fleet remote actions, and the Panel's certificates.
- **Key exchange combines unrelated methods.** Our own TLS 1.3 uses the hybrid group with a pre-shared secret mixed in. One session key is made from several exchanges that share no math, so all of them would have to fall. LexiOS's SSH runs the hybrid exchange first, and its host keys carry a second proof. TLS 1.2 remains only for outside peers we do not control.
- **The kernel's own boot chain.** LexiKernel now requires both the RSA signature and an SLH-DSA-SHA2-256s signature on every owner-signed boot object once the owner's key is pinned. PC firmware itself can check only RSA on the very first loader, and that is the one link we cannot change.
- **Secrets at rest.** Vault and password-store keys are wrapped so that one broken algorithm opens nothing. Key backup produces printed shares (3 of 5 by default) that are checked before use. Remote access tokens are authenticated with a secret, not a curve.
- **A channel that rests on no math at all.** For the owner's approvals there is a one-time-pad channel, which stays safe even if P equals NP. It is generated from a hardware randomness source with health tests and written to two sticks. The pad store was killed with SIGKILL at every step of reserve-then-use and never moved backwards. Generator, store, channel and Panel approvals are bound together end to end.
- **It cannot drift back.** The release gate now refuses any new use of RSA or a curve alone, and the Panel reports every algorithm in force.

#### Qwen4 on the graphics card

- **Faster than llama.cpp when writing.** Qwen4-35B-A3B runs at 99.5 tokens a second after a short prompt against 92.5 on llama.cpp b13023, and 89.8 against 80.8 after a 57,550-token prompt.
- **The model's own draft head.** We built the verify pass for the draft head stored in the model file, which raises writing to 117.7 to 134.9 tokens a second. The full model checks every drafted token, so the text is the same token for token, only faster.
- **Pictures on the card.** The picture projector loads beside the model on the same card. On five test pictures the card wrote exactly the words the processor path wrote.
- **Tools and thinking done properly.** The model's own template renders by its own rules. Reasoning effort reaches it by the template's own level names. Required and named tool choices are enforced, by a grammar on the processor and a device allow-list on the card. The thought is kept separate from the answer on every API route.
- **More cache choices.** The attention cache can be F16, Q8_0, Q6_0, Q4_1, Q4_0, the rotated 4-bit form, or IQ4_NL, and keys and values can use different formats.
- **It keeps its speed** (fixed in `ad31b74`). The previous version fell from about 100 to 46 tokens a second after some 30 requests. With the whole model on the card the engine now leaves the experts where they are, and 70 requests in a row all ran at 102 to 104. The draft head's block is now counted in the memory plan, so it works at a 65,536-token context from the first answer.

#### MedGemma 2 and Gemma 4

- **Straight from the checkpoint.** The BF16 shards become a quantized model file in one pass, with our own quantizer.
- **The 26B-A4B mixture-of-experts layout on the card**, with pictures attended both ways in its sliding-window layers.
- **Picture input for Gemma 4 and MedGemma 2.** The vision tower is converted, encoded on the card and placed into the prompt.
- **Tool calls in Gemma 4's own format** (MedGemma 2 E4B writes them) now come back as normal structured tool calls (fixed in `ad31b74`).
- **Faster than llama.cpp at short and medium prompts.** MedGemma 2 E4B writes 148.8 / 140.9 / 125.1 tokens a second against llama.cpp's 130.5 / 125.2 / 118.0, up to about 14,000 tokens of prompt.

#### Pictures, video, voice and sound in the engine

- **Pictures.** Image diffusion runs from a checkpoint (conditioner, DiT backbone, VAE and scheduler on the selected device), with image editing from reference pictures and rank adapters merged per request. Qwen-Image 2.1 can run on a Radeon card (a build option). Pictures can be upscaled.
- **Video.** Generation runs through the LTX stage family, with frames encoded to a real container and optional interpolation and upscaling. Chat can also understand video: H.264 decoding and frame sampling go straight into the model's prompt.
- **Voice.** There is speech from codebooks, Kokoro text to speech running on our own LexiML graph, and Moonshine streaming recognition that cuts long recordings at pauses. Live voice sessions hold one two-way connection for recognition, text and speech.
- **Sound in chat.** An audio encoder and projector are bound at startup.
- **On the Panel.** Pictures made by LexiEngine itself, speech in and out, and a media model library that shows what to get, what is here and what is missing.

#### More models and more ways to run them

- **New model families on the processor:** GPT-OSS (with its Harmony channels), Mistral and Phi dense models, and the diffusion text models LLaDA and diffusion Gemma.
- **Experts read from an SSD** through a signed expert manifest, for models larger than memory.
- **Our own quantizer as a Panel tool,** with recipes, a per-tensor table, progress and cancel. It reports the working memory a build needs and hashes the source on every core beside the conversion.
- **Training.** Diffusion masked-token training and Inkling adapters in `lexi-train`, and unmerged LoRA adapters on the card, chosen per request.
- **New number formats.** NVFP4, MXFP4 and FP8 products on Vulkan, exact import of NVFP4 and MXFP4 checkpoints, and 4-bit weights with 8-bit inputs on RDNA 3's integer dot products.
- **Plan before loading.** `lexi-engine plan` prints a model's memory plan without loading it. The engine measures its prompt and generation phases in timings, `/metrics` and `/slots`, and writes one timings line per answer.
- **A model server for other agent programs,** speaking both HTTP styles they send. The Panel gateway now serves `/v1/responses` and `/v1/messages` with routing, quotas, usage and streams.

#### Exact arithmetic on the processor

The processor path no longer rounds its inputs to 8 bits before multiplying, so a model gives the same answer on the processor as on the card. New fused AVX2 decode-and-dot kernels for Q4_K, Q5_K, Q6_K, Q8_0 and IQ4_XS do it with less work, bit for bit the same.

#### Chat templates, tool calls and tokenizers

The template engine received 21 fixes:

- exact integers in ranges;
- nested expressions and escapes;
- comparisons by value and chained comparisons;
- split limits and sorting;
- adjacent string literals;
- Python's separators in `tojson`.

Tokenizers now track byte ranges through subwords, keep real leading spaces and split words by Unicode letter categories. Tool calls in the Hermes convention and its relatives are read and written by the engine. Forced tool calls finish faster, with the grammar mask computed once per terminal class. All 14 bundled templates still render byte for byte as before.

#### LexiOS

- **A change authority** with signed replies: the build, test, canary, disk, media, review and execute verbs. Each change checkpoint is committed through a TPM 2.0 anchor that cannot be rolled back. It is held off until the owner provisions it.
- **The control socket.** A credential-bound listener publishes node, placement and accelerator documents. The engine reads it at startup and places itself on the right processors and memory.
- **Crash evidence that means something:** pstore is mounted by PID 1, and a clean shutdown leaves an authenticated marker.
- **Diagnostics.** The hardware inventory, crash evidence, topology, memory locality and accelerator fabric reports appear in the diagnostics program.
- **Pinned runtimes.** The runtime libraries for llama.cpp builds are built for each image and checked against pinned digests.

#### LexiKernel

- **The boot chain** described above: RSA plus a hash-based signature, both required.
- **Broader hardware.** This version adds:
  - qualified Radeon inference inventory, with Radeon faults and fences observed;
  - native NVMe recovery observations;
  - native xHCI, AHCI and USB4;
  - TPM2 table interfaces;
  - Intel and AMD chipset identity;
  - SMBIOS board identity;
  - Intel Mac ACPI policy and T2 storage;
  - ARM boot command lines;
  - discovery of CDNA, next-generation NVIDIA, Intel accelerator, Ascend, Cambricon, Kunlun and ConnectX RDMA hardware.
- **Boot services.** A modulation registry starts at boot with the CPU's energy setting as its first control, and a telemetry bus starts with the committed GPU as its first source.

#### Our own GPU compute stack

- **An AMD code-object writer of our own:** AMDHSA v5 code objects on our own RDNA 3 instruction encoder.
- **Our own transport to the card,** KFD with AQL dispatch, and a device-resident executor for our kernel IR. The kernel language reached version 2 with every caller migrated.
- **Strict code generators.** The NVIDIA and AMD code generators refuse any rounding or exactness they would drop.

#### The Panel

- **45 languages,** with 24 more European languages added this time, chosen on first run or from the browser's preference. Every new phrase is in every pack.
- **Every tab read on a live engine,** with its wording, controls and numbers corrected (52 points).
- **Engine settings per model family:** each family is offered only the controls its runtime takes, and a setting the selected model does not use says why. Qwen4 offers its draft head, the picture projector and every cache type, and Qwen4 profiles come from the file's own sampling values.
- **LexiChat** gains a thinking level per conversation, tool descriptions that reach the model, and a context limit counted in tokens.
- **Security.** The Panel has its own TLS authority with two signatures. Fleet actions carry two signatures. The paired listener sits behind the TPM anchor. Bearer tokens are checked by HMAC under the Panel's 256-bit key.

#### Windows

The installer carries the Panel, the engine, the agent and six helper programs. An all-users install registers the Panel and the engine as services.

#### Measured on this version

One Radeon RX 7900 XTX capped at 291 W, one request at a time, nothing else running. The comparisons use the newest builds of the other engines, run on the same card with the same model files. Full tables are in "The numbers".

| Model | LexiEngine | Other engine |
|---|---|---|
| Qwen4-35B-A3B, writing after a short prompt | 99.5 tok/s, 134.9 with its draft head | llama.cpp b13023: 92.5 |
| Qwen4-35B-A3B, writing after 57,550 tokens | 89.8 tok/s, 117.7 with its draft head | llama.cpp b13023: 80.8 |
| MedGemma 2 E4B, writing after a short prompt | 148.8 tok/s | llama.cpp b13023: 130.5 |
| Inkling-2-Mini, writing after a 261,632-token prompt | 57.9 tok/s | Strata 0.2.28: 12.7 |
| Inkling-2-Mini, reading a 261,632-token prompt | 1,228 tok/s | Strata 0.2.28: 828 |

Where the others are ahead, it is shown too:

- llama.cpp reads long Qwen4 prompts 1.5 to 3 times as fast.
- llama.cpp is ahead on MedGemma 2 26B-A4B, because our engine still computes that model's experts one token at a time while reading a prompt.
- Both are the next pieces of work, and the IQ4_XS expert kernels for that model are already under way.

#### Tested

- **22,536 tests passed** in the full run: LexiOS with LexiKernel 8,822, the engine 7,757 (with its device tests on the 7900 XTX), and the Panel 5,957.
- **Image checks:** nine Secure Boot checks and an 18-step install to a disk, in a virtual machine.
- **Not yet on real hardware:** no physical machine has booted this version yet, and the Windows installer is built and tested on Linux but has not yet run on a Windows PC.

Every change, one line each: [all 4 of `ad31b74`](Changes-ad31b74) and [all 707 of `990f5c8`](Changes-990f5c8).

**Download:**

- `LexiSuite-ad31b74-secureboot-dev.img.xz`, 1.03 GB, SHA-256 `dd67eb69f59b29c03deabf8d5c8447e763838d8a4efd283eb9307405798c2fe9`: [download page](https://lexipanel.com/download/)
- `LexiSuite-ad31b74-inkling-secureboot-dev.img.xz`, 19.0 GB, with Inkling-2-Mini and its image tower inside, SHA-256 `4c6441ca99dfa15c6d357e1ce3078d8a6450d2a206e900f22d122f5d65964826`: [Hugging Face](https://huggingface.co/Wa1k3r/Inkling-2-Mini-NVFP4exp-Q8-draft-LexiSuite-AIO-for-AMD-RDNA)
- `LexiSuite-ad31b74-medgemma-secureboot-dev.img.xz`, 6.7 GB, with MedGemma 2 E4B and its image tower inside, SHA-256 `d16d1ea7f4140e9e31e49f7d14802282fb6d12dfb5a139f5b113610296775ab9`: [Hugging Face](https://huggingface.co/Wa1k3r/medgemma-2-E4B-it-LexiSuite-AIO-Image). Its model was tested on the card with the image's own engine (52 test answers word for word those of the release run; colors and shapes of four test pictures named correctly). Not for clinical use; Google's Health AI Developer Foundations terms apply to the model.

### `990f5c8` · December 5, 2026

**707 changes. Qwen4 models now read pictures on the graphics card, the chat-template and tokenizer code gets 21 fixes, the processor path computes exactly by default, and the Windows installer is complete with its helper programs and services.** The measurements of this version are running; until they are published, the speed tables on these pages are those of version `996260c` (12/1/2026) and say so.

**Secure Boot:** the same development certificate as `996260c` (SHA-256 `292771943AD940C7F02F9DB8D69C47BFE6F88F8B6C42E7BCD38E6EDF4D483D8C`): a PC that started `996260c` with Secure Boot on starts this image as it is.

#### Pictures on the graphics card for Qwen4

- **What it does:** a Qwen4 model served by LexiEngine on a Vulkan card (tested on the Radeon RX 7900 XTX) answers chat requests that carry one or more pictures, including a picture that has to be resized and a picture that leads to a tool call.
- **How we know it is right:** the picture is prepared exactly as the model's reference does (the same resizing filter, full-precision projector weights, the same activation function), and on five test pictures the card produced exactly the same words, token for token, as the engine's own processor path.
- **What was not yet measured on the card:** the half-precision projector file and very long conversations with pictures.

#### Exact arithmetic on the processor

- The processor path used to round its inputs to 8-bit integers before multiplying, a shortcut that changes the words a model writes. It now multiplies in full precision by default, like the graphics card path, so a model gives the same answer on both. The old shortcut stays available as an option.
- A new combined kernel for the most common weight formats (Q4_K, Q5_K, Q6_K, Q8_0, IQ4_XS) gives the same result bit for bit while doing less work.
- Qwen 3.x models now start on the processor path (the start-up memory check had never worked there).

#### Chat templates, tool calls and tokenizers (21 fixes)

- **Templates:** more of the template language that model files use is understood (escapes, chained comparisons, sorting options, string and number filters); all 14 bundled templates render byte for byte as before.
- **Tool calls:** a reply that is plain JSON stays a reply, a marker inside a quoted argument no longer ends a call, and a call is taken only once it is complete.
- **Tokenizers:** Gemma 4 and older SentencePiece models keep a real leading space when text is turned back into words; token numbers are unchanged for every model family checked.

#### Windows

- The Windows payload now carries the Panel, LexiEngine, LexiAgent and the six helper programs the Panel starts (launcher, terminal, MCP, quantizer, trainer, utility), and the Panel finds them beside itself.
- An all-users install registers the Panel and the engine as Windows services that start, report that they are running and stop cleanly.
- The Windows build is compiled and tested on Linux; it has not yet run on a Windows PC.

#### The Panel and the rest

- Every tab was read on a live LexiEngine instance and its wording, controls and numbers corrected (52 points, on the page and on the server).
- All 45 language packs carry the new Panel phrases, translated.
- Large picture requests wait up to 15 minutes for their answer instead of 2.
- Named llama.cpp versions on the Builds page.

Every change, one line each: [all 707](Changes-990f5c8).

### `996260c` · December 1, 2026

**378 changes. LexiKernel gets its own GPU drivers for Radeon, NVIDIA and Intel (groundwork: on the Radeon RX 7900 XTX our own driver now runs jobs and publishes a render node); a long run of review fixes across the Panel, LexiOS, the installer and the engine; Inkling 2 is 3 to 4% faster.**

**Secure Boot:** the same development certificate as `2922c5c` (SHA-256 `292771943AD940C7F02F9DB8D69C47BFE6F88F8B6C42E7BCD38E6EDF4D483D8C`): a PC that started `2922c5c` with Secure Boot on starts this image as it is.

#### LexiKernel's own GPU drivers (groundwork)

- **Radeon (RDNA 2, RDNA 3, RDNA 4 and the APUs):** firmware loaded through the card's security processor, video memory and GPU page tables, compute queues, the copy engine, power and fans, and reset of a hung card without losing the machine. On the RX 7900 XTX itself (passed through to a virtual machine) the LexiKernel driver maps the card's memory, runs its self-test jobs with each fence arriving by interrupt in about 100 microseconds, and publishes a render node whose device-information answer matches the Linux driver's record byte for byte (checked against a capture from the same card).
- **NVIDIA (Turing, Ampere, Ada, Blackwell):** start-up paths, the interface Mesa's NVK driver opens, and compute launches. **Intel (Arc and Xe, and the HD/UHD 630 class):** the interfaces Mesa's ANV driver uses.
- **Around them:** the DRM core (buffers, sync objects, fences), the files and system calls Mesa and the engine use, the Vulkan loader and Mesa drivers in the image, interrupt remapping per GPU, peer copies card to card and drive to card, and GPU admission (priorities and per-process limits).
- **What this is today:** the drivers are tested against recorded register traces of real cards with no card attached, and the Radeon driver also on the XTX as above. Mesa has not opened the render node yet, so inference under LexiKernel still runs through the Linux guest path, as in `2922c5c`; Mesa and then the engine on these drivers are the next steps.

#### Fixed in the Panel, LexiOS, the installer and the engine (a selection)

- **Access:** stopping Auto-fit and clearing a start lockout need the caller's assignment to the instance; a model's web UI asks the Panel for the caller's login first; wrong passwords at root-only routes count toward the address wait; each account sees only its own images, audio and uploads; a private file stays private in a downloaded archive.
- **Keys and secrets:** an API key for a remote endpoint goes over plain http only to this machine or a private network; a fleet member's token is never sent to a different primary; the password store has its own key, wrapped by the account password; a backup sealed with a passphrase opens on another machine; the audit log rotates with its hash chain carried across files.
- **LexiOS:** an installed disk whose state partition is damaged stops in recovery instead of starting on defaults; the updater rebuilds a damaged release from its verified backup; an interrupted install to a blank disk can be run again; the stick writer opens its target exclusively, follows btrfs and other device-named mounts to their disks, and refuses an image laid out for another sector size; the boot event is measured into the TPM once per boot.
- **Installer:** a first install is journalled and undone if it is cut short; a failed first install can be retried with the same signed release; rollback of a root file needs its own approval line.
- **Engine:** full text normalization for BERT, SentencePiece and unigram tokenizers; the text a model writes before its tool calls reaches the client; one CUDA or Vulkan device that fails its probe no longer hides the others; request limits follow the served context; TLS, certificate and HTTP request handling are bounded throughout.

Every change, one line each: [all 378](Changes-996260c).

#### Speed on this version

One Radeon RX 7900 XTX, one run each, December 1, 2026, version `996260c`. The right column is the same run on version `2922c5c` (November 30).

| | `996260c` | `2922c5c` |
|---|---:|---:|
| Inkling-2-Mini, 4-bit cache: reads a 16,384-token prompt | 2,572.3 tok/s | 2,471.4 tok/s |
| Same, generates after it (with the draft head) | 65.4 tok/s (141.7) | 62.9 tok/s (137.0) |
| Same, reads a 261,632-token prompt | 1,568.4 tok/s | 1,525.7 tok/s |
| Same, generates after it (with the draft head) | 52.0 tok/s (67.4) | 50.1 tok/s (64.9) |
| Inkling-2-Mini, 8-bit cache: reads a 16,384-token prompt, then generates (with the draft head) | 2,538.9 tok/s, 63.6 tok/s (139.9) | 2,436.8 tok/s, 61.0 tok/s (135.2) |
| Same, a 261,632-token prompt | 1,554.0 tok/s, 45.4 tok/s | 1,483.8 tok/s, 43.7 tok/s |
| Qwen3.8 Flash-Next, 262,144-token context: generates after a 16k / 64k / 128k prompt | 7.39 / 12.54 / 9.46 tok/s | 6.90 / 12.73 / 9.54 tok/s |
| Same, time to the first token at 16k / 64k / 128k | 36.5 / 135.2 / 279.0 s | 37.5 / 132.2 / 266.7 s |
| Same, a 256k prompt (255,999 tokens): time to the first token, prompt rate | 574.2 s, 446 tok/s | 559.6 s, 457 tok/s |

Drafted output was identical to plain output in every Inkling run. Every Inkling row is 3 to 4% faster than on `2922c5c`; which of this version's engine changes did it was not measured separately. Flash-Next is level within the about 3% this machine drifts between runs, except the first token after the 128k prompt, 4.6% later in this run; neither version was run twice. At 256k the prompt fills the context and the reply ends at its first token, as before.

#### Tested and download

Every test in the tree ran on this version: 18,502 tests, none failed (engine 6,055, LexiOS with LexiKernel 7,941, Panel 4,506). Gate with Rust 1.100.1: engine 4,569 passed, server 633, LexiKernel 961, LexiOS 415, none failed. Both images passed nine boot checks in a virtual machine, and the plain image passed the 18-step install to a disk.

- `LexiSuite-996260c-secureboot-dev.img.xz`, 962 MB, SHA-256 `84c1049b838db078e1cc9ca80fc6fc0e85c87033e3f3777b0a531b1239eeab38`: [download page](https://lexipanel.com/download/)
- The all-in-one image of this version (Inkling-2-Mini inside) is not published; its [Hugging Face page](https://huggingface.co/Wa1k3r/Inkling-2-Mini-NVFP4exp-Q8-draft-LexiSuite-AIO-for-AMD-RDNA) holds the one of `2922c5c`.

### `2922c5c` · November 30, 2026

**An audit release: 92 changes. Two audit rounds were read against the code and their confirmed findings fixed; long prompts read faster on Qwen3.8 Flash-Next and Inkling 2; tensor parallel arrives as an experimental switch.**

**Secure Boot:** the same development certificate as `45f8ce5` (SHA-256 `292771943AD940C7F02F9DB8D69C47BFE6F88F8B6C42E7BCD38E6EDF4D483D8C`): a PC that started `45f8ce5` with Secure Boot on starts this image as it is. The Panel's Secure Boot page now accepts the certificate: the fault named in the last notes is fixed.

#### A more stable platform

- **Installer:** the firmware fallback boot file is written last, after the state partition is staged; a failed unmount no longer leads to deleting what was installed; two disks installed from one stick get different identifiers.
- **LexiOS:** the first process kept running but stopped supervising when a lease release failed; a 32 KiB audit-log limit would eventually have refused every install, update and diagnostics run. Both fixed.
- **Engine:** a model load that cannot fit no longer evicts an idle model first; a fused normalization kernel no longer shares storage between groups of threads; three CUDA kernel checks no longer accept NaN as a pass.
- **Uninstall:** purge refuses a folder with a disk mounted under it (it deleted files on a model disk mounted under `models/`). **Agents:** an answer cut off by the token limit while tools are offered returns "length" instead of a server error. **Wi-Fi under LexiKernel:** every scan and join failed on a wrong socket family; fixed.
- **Desktop installers:** rollback restores root files with root ownership; the Windows media writer's embedded code compiles; the WSL installer's script parses.

#### Faster

- **Qwen3.8 Flash-Next reads long prompts faster,** identical output (logits byte for byte at 128k and 256k): time to the first token through the server 132.2 s after a 64k prompt (`45f8ce5`: 145.3) and 559.6 s after a 256k prompt (an earlier build of 11/29: 681.4, one run). Three runs each on the work branch: 130.8 to 146.8 s and 549.5 to 571.8 s.
- **Inkling 2 reads long prompts faster:** 32% at 262K and 36% (three runs on the work branch, 750 to 1,020 tok/s) at 524K, from a new attention kernel that keeps each query's sums in registers, and controllers that run eight tokens at a time. The new kernel sums in another order, so its output is not bit for bit that of `45f8ce5`: the two pick the same top token on 98.8% of 510 positions, and against the vendor's reference the new one measures better with the 4-bit cache and about the same with the 8-bit cache (mean KL 0.00307 against 0.00377 with the 4-bit cache, 0.00191 against 0.00165 with the 8-bit cache; same top token 99.2% and 99.4%). `LEXI_INKLING_ATTN_FLASH=0` selects the old kernel.

#### Tensor parallel (experimental, off by default)

- **Inkling 2 can split its routed experts across several ranks** (Vulkan devices, or several ranks on one card). New instance has "Tensor parallel (experimental)"; the engine takes `--tensor-parallel N --tensor-parallel-devices LIST`.
- With it off, output is bit for bit as before. With it on, the result is deterministic and was checked against one device (Flash-Next: bit for bit with two and three ranks on one card. Inkling 2: same top token on 512 of 512 positions with unrounded caches, KL 0.00008; from one near-tie between two experts on, the two can pick a different expert, measured).
- It is tested for correctness with several ranks on one card and across two different devices. It has not been benchmarked on a machine with two fast cards: none was available. On one card it is slower than one rank (1,006 to 1,018 against 2,171 to 2,192 tok/s reading at 16K), because rows cross through system memory; that is expected and is not what it is for.
- Not yet split: attention (on Inkling 2 the routed experts are split, on Flash-Next the experts; attention stays on the first rank. A Radeon RX 7900 XTX with an RTX 2060 as second rank ran Flash-Next with uneven shares (same top token on 32 of 32 positions, not bit for bit across the two makes of card). The Qwen3.8 27B is not covered yet).

#### Speed on this version

One Radeon RX 7900 XTX, one run each, November 30, 2026, version `2922c5c`. The right column is the same run on version `45f8ce5` (November 29).

| | `2922c5c` | `45f8ce5` |
|---|---:|---:|
| Inkling-2-Mini, 4-bit cache: reads a 16,384-token prompt | 2,471.4 tok/s | 2,177.6 tok/s |
| Same, generates after it (with the draft head) | 62.9 tok/s (137.0) | 61.2 tok/s (132.6) |
| Same, reads a 261,632-token prompt | 1,525.7 tok/s | 1,152.7 tok/s |
| Same, generates after it (with the draft head) | 50.1 tok/s (64.9) | 50.0 tok/s (68.1) |
| Inkling-2-Mini, 8-bit cache: reads a 16,384-token prompt, then generates (with the draft head) | 2,436.8 tok/s, 61.0 tok/s (135.2) | 2,155.7 tok/s, 61.0 tok/s (131.6) |
| Same, a 261,632-token prompt | 1,483.8 tok/s, 43.7 tok/s | 1,140.4 tok/s, 43.4 tok/s |
| Qwen3.8 Flash-Next, 262,144-token context: generates after a 16k / 64k / 128k prompt | 6.90 / 12.73 / 9.54 tok/s | 7.64 / 12.49 / 9.56 tok/s |
| Same, time to the first token at 16k / 64k / 128k | 37.5 / 132.2 / 266.7 s | 36.4 / 145.3 / 295.8 s |
| Same, a 256k prompt (255,999 tokens): time to the first token, prompt rate | 559.6 s, 457 tok/s | not measured |

Drafted output was identical to plain output in every Inkling run. Drafted generation after the 261,632-token prompt was 64.9 tok/s in this run against 68.1 on `45f8ce5`; drafted speed follows how many proposals the text accepts, and neither run was repeated. These are single runs on a machine that drifts about 3% between runs. Flash-Next after the 16k prompt generated at 6.90 tok/s in this run against 7.64 on `45f8ce5`, and its first token came 1.1 s later; the generation code did not change between the versions, and the cause was not separated from run-to-run drift. At 256k the prompt fills the context and the reply ends at its first token, as before.

#### Tested and download

Every test in the tree ran on this version: 17,997 tests, none failed (engine 5,982, LexiOS with LexiKernel 7,648, Panel 4,367). Gate with Rust 1.100.1: engine 4,500 passed, server 630, LexiKernel 938, LexiOS 392, none failed. Both images passed nine boot checks in a virtual machine, and the plain image passed the 18-step install to a disk, the first run with this version's installer changes.

Three tests fail when the machine is under load or short of free disk and pass alone; they are named on [Home](Home). The first image built for this release (`02a3cd6`) failed its LexiKernel boot checks and was not published. The change that caused it was taken back out, and the commit was gated again in full.

- `LexiSuite-2922c5c-secureboot-dev.img.xz`, 960 MB, SHA-256 `9082beef835e343084ef6e035dd8a0097f041473d7eef35e4d1920a8f510e98e`: [download page](https://lexipanel.com/download/)
- `LexiSuite-2922c5c-inkling-secureboot-dev.img.xz`, 18.7 GB, SHA-256 `ad2892fea1312029a86b642e80adae87213f3de76b2aee66b46a98f82ae05555`: [Hugging Face](https://huggingface.co/Wa1k3r/Inkling-2-Mini-NVFP4exp-Q8-draft-LexiSuite-AIO-for-AMD-RDNA)

Every change, one line each: [all 92](Changes-2922c5c).

### `45f8ce5` · November 29, 2026

**One day of work, 16 changes. The stick can now install LexiOS to an internal disk, Inkling 2 stores its cache at 4, 5, 6 or 8 bits, and Qwen3.8 Flash-Next generates faster.**

**Read this first if you used an earlier stick with Secure Boot on:** this image is signed with a new development certificate (the earlier one expires on December 5, 2026). A PC that enrolled the earlier certificate refuses this image until the new certificate is added to its firmware's `db` once, the same way as the first time. Take the certificate from [lexipanel.com/download/LexiSuite-Development-SecureBoot.der](https://lexipanel.com/download/LexiSuite-Development-SecureBoot.der) or from `EFI/LEXIOS/OWNER.DER` on the stick; its SHA-256 is `292771943AD940C7F02F9DB8D69C47BFE6F88F8B6C42E7BCD38E6EDF4D483D8C`. **Known fault in this image:** the Panel's Secure Boot page still compares against the earlier certificate, so its **Download development certificate** button refuses the new file. The fix is written and comes with the next image.

#### Install to an internal disk (8 changes)

- **The image carries the installer.** Boot the stick, open **Storage**, pick an internal disk, read the plan, type the disk's serial, install. The image grew from 381 MB to 960 MB for it.
- **Own code does the disk work:** partition table, FAT32 and ext3 formatting, mounting and signature checks are LexiOS code. No outside disk tool is on the image.
- **The installed system keeps its data on the disk,** uses the whole disk for it, and carries GPU firmware in its boot files.
- **Refusals:** the stick itself, USB and removable disks, disks under 8 GiB, a disk whose partition table is damaged. Only the root account can install.
- Tested in a virtual machine on this image: install through the Panel, power off, start from the installed disk alone, data kept, second start. Not yet tested on a physical machine. An installed disk starts LexiOS on Linux only and has no updater configuration yet.

#### LexiEngine (2 changes)

- **Inkling 2: cache precision of 4, 5, 6 or 8 bits.** 8-bit rows fit a 262,144-token context on a 24 GB card. Against the vendor's reference, 8-bit rows agree on the top token 99.41% of the time (4-bit: 98.63%). 5- and 6-bit rows pass their device tests; their accuracy and speed are not measured yet.
- **Qwen3.8 Flash-Next generates 1.3x to 1.45x faster** through the server after 16k, 64k and 128k prompts, with identical output: expert weights reach the card on eight threads while the drive is still reading. Time to the first token is unchanged.
- Generation on Inkling 2 at a 262,144-token context is a few percent faster, with identical output. Reading a long prompt is not faster in this version on either model.

#### The Panel (3 changes)

- **New instance** asks for the context size, the cache precision and whether to start the instance at once, and says which precisions Inkling 2 stores.
- **Installers & USB** rewritten in plain words.
- **Storage** shows the install card on a booted stick.

#### Speed on this version

One Radeon RX 7900 XTX, one run each, November 29, 2026, version `45f8ce5`. The column on the right is version `d484004` (November 27–28).

| | `45f8ce5` | `d484004` |
|---|---:|---:|
| Inkling-2-Mini, 4-bit cache: reads a 16,384-token prompt | 2,177.6 tok/s | 2,244 tok/s |
| Same, generates after it (with the draft head) | 61.2 tok/s (132.6) | 64.6 tok/s (131.1) |
| Same, reads a 261,632-token prompt | 1,152.7 tok/s | 1,157 tok/s |
| Same, generates after it (with the draft head) | 50.0 tok/s (68.1) | 48.7 tok/s (63.2) |
| Inkling-2-Mini, 8-bit cache: reads a 16,384-token prompt, then generates (with the draft head) | 2,155.7 tok/s, 61.0 tok/s (131.6) | not available |
| Same, a 261,632-token prompt | 1,140.4 tok/s, 43.4 tok/s | not available |
| Qwen3.8 Flash-Next, 262,144-token context: generates after a 16k prompt | 7.64 tok/s | 5.31 tok/s |
| Same, after a 64k prompt | 12.49 tok/s | 9.43 tok/s |
| Same, after a 128k prompt | 9.56 tok/s | 6.58 tok/s |
| Same, time to the first token at 16k / 64k / 128k | 36.4 / 145.3 / 295.8 s | 37.4 / 143.6 / 295.7 s |

At 4,096 and 16,384 tokens the 4-bit Inkling figures of this run are a few percent under those of `d484004`; both are single runs on a box that drifts about 3% between runs, and the cause was not separated from that drift. The 8-bit Inkling runs, the 4-bit run at 261,632 tokens and the Flash-Next runs at 64k and 128k shared the machine with a large file upload, which can only have lowered them. Drafted output was identical to plain output in every Inkling run. The comparison with llama.cpp and Strata was not repeated on this version: those tables are of version `d484004` and are labeled so.

#### Next

- A boot and an install of this version on a physical machine.
- Faster reading of long prompts on Flash-Next and Inkling 2 (the work is written, not yet measured).
- The full release benchmark list on the next version, three runs each.
- The Windows installer run on Windows; a macOS installer.

#### Tested and download

Every test in the tree ran on this version: 17,952 tests, none failed. Both images passed nine boot checks in a virtual machine, and the plain image passed the 18-step install to a disk.

- `LexiSuite-45f8ce5-secureboot-dev.img.xz`, 960 MB, SHA-256 `431eaf991755d2b465d8a1243f305265ece48977663d3cf1ee4482f64f21abcc`: [download page](https://lexipanel.com/download/)
- `LexiSuite-45f8ce5-inkling-secureboot-dev.img.xz`, 18.7 GB, SHA-256 `9628f009ba0290d50439a3582c9800a74def32edde11163d7f5e8e0d0d0149c4`: [Hugging Face](https://huggingface.co/Wa1k3r/Inkling-2-Mini-NVFP4exp-Q8-draft-LexiSuite-AIO-for-AMD-RDNA)

Every change, one line each: [all 16](Changes-45f8ce5).

### `d484004` · November 27, 2026

**Two days of work, 206 changes. The Panel was rebuilt page by page, LexiKernel went from one CPU core to all of them, and the first pieces for running GPUs without Linux went in.**

#### The Panel, rebuilt by hand (66 changes)

The Panel worked, but it read like an engineering console: raw data on screen, fields without names, boxes inside boxes. Every page was gone through.

- **One header and one navigation** in place of five stacked bars, and twelve themes.
- **Nothing has to be typed that can be picked:** a file and folder picker on every path field, a chooser for an instance's cards, right-click menus on instances, files and table cells.
- **Parameters in the order you set them,** and a switch between Lexi Engine and llama.cpp for each instance on one page.
- **Pages in plain words:** Hardware shows what the machine reports in units a person reads, Diagnostics lists what needs attention first, Power options and GPU tuning say what each control does.
- **Abliteration lab:** pick models with toggles, pick the drive to write to, check the plan before anything is written. The original model is never changed.
- **Layout is your choice:** top tabs (the default) or a side tree.

#### LexiKernel on every core (99 changes)

Until this version LexiKernel ran all threads of a program on one CPU, which was its largest gap to Linux. Three rounds of work closed it: timers and scheduling on every CPU, threads that move between cores with their full vector state, memory handled per NUMA node, huge pages, and cross-CPU signals that a core answers even inside a long system call. With the new boot switches on, LexiKernel booted at 2, 4 and 8 CPUs in a virtual machine and served the Panel to 8 clients with no failed request. The switches are off by default in this image.

LexiKernel's own GPU drivers for AMD, NVIDIA and Intel are now part of the build. Their first runs on real cards are the next milestone; until then GPU work under LexiKernel goes through a Linux guest, and the image's Linux 7.4 entry is the one for daily use.

#### LexiEngine (27 changes)

- Groundwork for running one model across several cards.
- New draft options for Inkling 2, off by default until they are measured.
- A quantizer that trains with the rounding in the loop, for better 4-bit files.
- The whole tree moved to Rust 1.100.1.

#### On the stick

- The Windows installer and stick writer are on the image for the first time. They are built and checked on Linux; a run on a Windows PC comes next.
- An all-in-one image with Inkling-2-Mini inside (18.1 GB download, 32 GB stick).

#### Speed on this version

Inkling-2-Mini on one Radeon RX 7900 XTX, after a 16,384-token prompt, November 27–28:

| | Reads the prompt | Generates |
|---|---:|---:|
| LexiEngine `d484004` | 2,244 tok/s | 64.6 tok/s, 131.1 with the draft head |
| llama.cpp b12722 | 1,060 | 42.9 |
| Strata 0.2.23 (8-bit cache) | 2,075 | 53.9 |

At a 261,632-token prompt LexiEngine reads at 1,157 tok/s and generates at 48.7 (63.2 with the draft head). The llama.cpp row is its build of November 25, because its build of November 28 ran this model at 7.6 tok/s on this card. The other models are being measured on this version now. Tables and method: [Benchmarks](Benchmarks).

#### Next

- First runs of LexiKernel's GPU drivers on real cards, and a boot of this version on a physical machine.
- Installing LexiOS from the stick to an internal disk (not in this image).
- The Windows installer run on Windows; a macOS installer.
- Serving one model across several cards.

#### Tested and download

Every test in the tree ran on this version: 17,932 tests, none failed. Both images passed nine boot checks in a virtual machine.

- `LexiSuite-d484004-secureboot-dev.img.xz`, 381 MB, SHA-256 `992ab9a8b2be6e5b60823211e04bd2524170c7ee4f4c472ed86a59e9cc1e6a08`: [download page](https://lexipanel.com/download/)
- `LexiSuite-d484004-inkling-secureboot-dev.img.xz`, 18.1 GB, SHA-256 `b3d691539d0ad3f65ff5ed09e87724440e4ba09e32bcabe3fec4054853218193`: [Hugging Face](https://huggingface.co/Wa1k3r/Inkling-2-Mini-NVFP4exp-Q8-draft-LexiSuite-AIO-for-AMD-RDNA)

Every change, one line each: [all 206](Changes-d484004).

*Corrected November 28: the site's front page showed an old version label, and the README claimed every benchmark in it was recent while its lead tables were nine days old. Both are fixed, and tables from older versions are labeled as such.*

### `8f6f542` — Secure Boot development image of November 25 (November 25, 2026)

- File: **`LexiSuite-8f6f542-secureboot-dev.img.xz`** (353,694,452 bytes), with its **`.img.xz.sha256`** (`f9df7e3bece268cbc808f278b21948feeac9b609de5da62285220f37b0abc2af`) and the decompressed **`.img.sha256`** (`def8e2d57cf48b6f3aa2f9431c9152f44b1d2bf8f2a15a81c7b95120013c69bb`).
- **Inkling-2-Mini takes pictures.** The server encodes each picture with the model's own image tower and projector on the processor (an encoder on the card is a later step: an 80 x 80 picture takes 0.29 s, a 1000 x 700 one 13.9 s on an i7-9700); chat requests and the Panel chat accept PNG and JPEG pictures for any model that reports image input, within that model's own limits. The server's encoder gives rows bit for bit equal to the reference implementation on six test pictures, and on the 7900 XTX the next-token distributions after a picture match the CPU reference (mean KL 0.00000). A conversation that holds pictures continues only with models that take them. Model file with the image tower: `Inkling-2-Mini-NVFP4exp-Q8-draft-vision.gguf` (18,900,312,800 bytes). See [Inkling 2](LexiEngine-Inkling-2).
- **Speed, measured on this version** (7900 XTX, all three engines on November 25, 2026, the newest build of each that morning; 4-bit caches in LexiEngine and llama.cpp, 8-bit in Strata, which refuses its 4-bit cache on this card): after a 16,384-token prompt LexiEngine processes the prompt at 2,248 tok/s and generates at 64.7 (131.6 with the draft head); llama.cpp b12722 1,050 and 42.4; Strata 0.2.21 2,099 and 54.7 (47.9 with its drafter). LexiEngine leads every measure at every depth measured. These figures are 1 to 4% below the table of `cce75e0`; the `cce75e0` build, run again that morning, measured the same as this version, so the difference is not in the code; the test machine's memory was changed between the two dates (32 GB to 48 GB, modules of different speeds), the likely cause. Full tables: [Benchmarks](Benchmarks).
- **An all-in-one image with Inkling-2-Mini inside** (`LexiSuite-8f6f542-inkling-secureboot-dev.img.xz`, 18,090,268,264 bytes, 23.5 GB when written: a 32 GB stick or larger; the model file carries the image tower) and the model files are on [Hugging Face](https://huggingface.co/Wa1k3r/Inkling-2-Mini-NVFP4exp-Q8-draft-LexiSuite-AIO-for-AMD-RDNA). It passed the same nine virtual-machine Secure Boot checks, and the model was read back from the image by its checksum.
- **Groundwork for more than one card:** the tensor-parallel shard plan with its memory accounting, the all-reduce, and Inkling 2's CPU reference split across N ranks. Serving across several cards is **not** in this image.
- **Security repairs** across the Panel (fleet, uploads, engines, decisions, depth curves), the installer (root restores need reviewed digests, engine installs an independent digest, macOS rollback no longer trusts files the service account could change, the ELF check reads what the loader reads), the engine (system calls, TLS, parsers, importers, staging; bounds and ownership in the vendor back ends, kernel IR, CPU experts and VM records), LexiKernel and LexiOS (Multiboot memory map, `execveat`, RDNA3 queue setup, ACPI limits, release and qualification tooling).
- **Crash, power-loss and hung-device safety:** Panel writes (power and GPU-cap policy, uploads, inference profiles, fleet witnesses, decisions, depth curves, maintenance history) are synced and survive a cut mid-write; installer upgrades, rollbacks and legacy restores never leave a half-replaced set; engine deadlines on vendor stream sync, sockets and source scans, with failed steps releasing what they held; in LexiKernel, ACPI embedded-controller and GPE handling, AML evaluation, the audit journal, the block queue, exec security, process and firmware platform code and RDNA3 bring-up fail cleanly and keep consistent state when a device hangs or a step fails part way; in LexiOS, network bring-up (DHCP, LAN, offline) and hardware qualification bound their waits, publish atomically and recover half-written state at start.
- **Test coverage:** every test in the tree was run on this version (LexiOS with LexiKernel 7,158 passed, LexiEngine 5,882 passed, Panel 4,266 passed plus its two large-disk tests in the gate, 0 failed), not only the release gates.
- **Spelling:** license, not licence, in the Panel, the README, the wiki, the site and its live demo, and the Hugging Face cards (the wiki page is now [License](License)).
- **Not in this image:** serving across several cards; an image encoder on the card; WebP pictures and picture URLs; pictures in `/v1/responses`.
- Gate on this version: LexiEngine workspace 4,433 passed, 0 failed; server 608 passed, 0 failed; LexiKernel 846 passed, 0 failed; LexiOS 381 passed, 0 failed; the Panel gate 2,592 passed, 0 failed; the image passed all nine checks of its virtual-machine Secure Boot qualification (first and second LexiKernel start, LexiOS start on Linux, the loader creating its rollback variable, Ryzen 5000 processor and bridged-PCIe starts, and refusing to start without key enrollment, with a tampered rollback update or with a tampered kernel).

### `cce75e0` — Secure Boot development image of November 23 (November 23, 2026)

- File: **`LexiSuite-cce75e0-secureboot-dev.img.xz`** (352,984,188 bytes), with its **`.img.xz.sha256`** (`df86700b985ca66b657b52a168da9ee67482e5592c6e9b6cb3fcfa8765df147a`) and the decompressed **`.img.sha256`** (`a176db1891da49384a4ab864922896e1b0dbbadab4e785974a1e0bee7715e2db`). Linux entry **7.4-rc4** (`3a376f8` had 7.4-rc3).
- **An all-in-one image with Inkling-2-Mini inside** (`LexiSuite-cce75e0-inkling-secureboot-dev.img.xz`, 17,638,065,732 bytes, 23 GB when written; the same nine boot checks passed) and the model file by itself are on [Hugging Face](https://huggingface.co/Wa1k3r/Inkling-2-Mini-NVFP4exp-Q8-draft-LexiSuite-AIO-for-AMD-RDNA).
- **Inkling-2-Mini generates faster with its draft head:** 136.4 tok/s after a 4,096-token prompt and 134.8 after 16,384 (110.7 and 109.5 in `3a376f8`); 159.0 on JSON, 121.3 on source code, 94.7 on prose. Plain generation 66.5 and 65.8. llama.cpp's newest build, measured the same day: 40.4 and 39.2: [Benchmarks](Benchmarks).
- **Inkling 2 experts of layers 20 to 23 in 4 bits:** read by the engine and written by `merge-lora --experts-nvfp4` (2.0 GB smaller, same speed, slightly lower accuracy): [fitting and adapters](LexiEngine-Inkling-2-Fit-And-LoRA).
- **Quant Forge repairs:** a resume counts what the run has already written toward the space it needs; a 4-bit expert fit is kept only when it lowers the held-out score; the final score is taken with 4-bit caches, as the runtime keeps them.
- **The adapter trainer can learn from a full-precision teacher's distributions.** No trained adapter is published: the one trained here did not improve held-out text.
- **Not in this image:** Inkling's image input; Quant Forge formats below 8 bits for Inkling 2's attention matrices.
- Gate on this version: LexiEngine workspace 4,274 passed, 0 failed; server 588 passed, 0 failed; LexiKernel 841 passed, 0 failed; LexiOS 381 passed, 0 failed; the image passed its virtual-machine Secure Boot qualification on November 23.

### `3a376f8` — Secure Boot development image of November 22 (November 22, 2026)

- File: **`LexiSuite-3a376f8-secureboot-dev.img.xz`** (352,538,844 bytes), with its **`.img.xz.sha256`** (`03d84be55792329b72ee0495e23a88e8beb62b747e77be3544f6cf266ffb5890`) and the decompressed **`.img.sha256`** (`b90c8ebda54922de2232aacf4de0c0949c87c447d93533881419df722713184e`). Linux entry **7.4-rc3**, as in `b753bf3`.
- **Inkling-2-Mini generates faster:** with its draft head 110.7 tok/s after a 4,096-token prompt and 109.5 after 16,384 (81.7 and 80.4 in `b753bf3`); without it 66.2 and 65.2 (52.4 and 50.9); at a 524,288-token context 47.0 and 40.3 (32.1 and 33.7): [Benchmarks](Benchmarks), [runtime page](LexiEngine-Inkling-2).
- **The draft head is read from the model file and is on by default,** for greedy and for sampled requests. The instance setting that pointed at the checkpoint folder is now optional. Tool `inkling-draft-pack` packs the draft head into a model file.
- **Quant Forge runs on Inkling-2-Mini** (calibration, GPTQ fits, size search, build, held-out evaluation); the file it made is published as [Inkling-2-Mini-8Q-RCO-GPTQ](https://huggingface.co/Wa1k3r/Inkling-2-Mini-8Q-RCO-GPTQ): [fitting and adapters](LexiEngine-Inkling-2-Fit-And-LoRA).
- **A LoRA trainer for the last layers of Inkling 2** (CPU) and **`merge-lora`**, which merges an adapter into a model file. No trained adapter is published: the one trained here did not improve held-out text measurably.
- The Fit lab names the vendor's 4-bit expert format (NVFP4).
- **Not in this image:** Inkling's image input; Quant Forge formats below 8 bits for Inkling 2.
- Gate on this version: LexiEngine workspace 4,271 passed, 0 failed; server 588 passed, 0 failed; LexiKernel 841 passed, 0 failed; LexiOS 381 passed, 0 failed; the image passed its virtual-machine Secure Boot qualification on November 22.

### `b753bf3` — Secure Boot development image of November 21, second image (November 21, 2026)

- File: **`LexiSuite-b753bf3-secureboot-dev.img.xz`** (351,331,648 bytes), with its **`.img.xz.sha256`** (`04948766653a152b17fa770fed8dde08a75ca60ab30754e90c365a7a7d018014`) and the decompressed **`.img.sha256`** (`169719c85aff81546a2a0791ac61961f9bed8a5db782ac7ec6f865c64b8f104b`). Linux entry **7.4-rc3**, as in `e2184ab`.
- **Inkling-2-Mini at a 524,288-token context on one 24 GB card:** a 523,264-token prompt at 767 tok/s, then 33.7 tok/s, ten of ten planted facts retrieved; at 262,144 the prompt at 1,146 tok/s and generation at 40.2 tok/s: [Benchmarks](Benchmarks), [runtime page](LexiEngine-Inkling-2).
- **Inkling's draft head: 81.7 tok/s after 4,096 tokens and 80.4 after 16,384** (output identical to plain decoding; turn it on with the instance setting `INKLING_DRAFT`), **prompt reuse** between requests, **reasoning separated from the answer**.
- **Typed decisions and LoRA adapters on the Inkling runtime;** Panel settings for the draft head, an adapter and the decision timeout on an Inkling instance.
- **Decisions:** a timed-out operation is cancelled cleanly; a decision bank left locked by a stopped server is taken over at the next start.
- **Not in this image:** Inkling's image input, the draft head for sampled requests, a trained LoRA adapter.
- Gate on this version: LexiEngine workspace 4,264 passed, 0 failed; server 587 passed, 0 failed; LexiKernel 841 passed, 0 failed; LexiOS 381 passed, 0 failed; the image passed its virtual-machine Secure Boot qualification on November 21.

### `e2184ab` — Secure Boot development image of November 21 (November 21, 2026)

- File: **`LexiSuite-e2184ab-secureboot-dev.img.xz`** (351,000,232 bytes), with its **`.img.xz.sha256`** (`1a729a597038010a9a78037f9dd14f1db20d3ed6e08af4e684dc85f306ee996d`) and the decompressed **`.img.sha256`** (`ec12788a3c3496fafcf33c07adf1b5b62b7867ca5f6e338341c5fa09aadf6494`). Linux entry **7.4-rc3**, as in `a30bac8`.
- **Inkling-2-Mini on LexiEngine:** a runtime for the `inkling2_loop` architecture, served at a 262,144-token context on one 24 GB card: a 261,632-token prompt at 791 tok/s, then 33 tok/s; llama.cpp b12600 did not finish that prompt in 55 minutes: [Benchmarks](Benchmarks), [runtime page](LexiEngine-Inkling-2).
- **Maxwell-V1-Flash:** prompts about twice as fast (1,382 / 933 / 772 tok/s at 4,096 / 16,384 / 65,536 tokens), 4-bit caches by default.
- **Engine:** chat templates that print `}}` inside a string literal now parse.
- **Not in this image:** Inkling's draft head, image input, prompt reuse between requests, and the split of its thinking from its answer.
- Gate on this version: LexiEngine workspace 4,259 passed, 0 failed; server 585 passed, 0 failed; LexiKernel 841 passed, 0 failed; LexiOS 381 passed, 0 failed; the image passed its virtual-machine Secure Boot qualification on November 21.

### `a30bac8` — Secure Boot development image of November 20 (November 20, 2026)

- File: **`LexiSuite-a30bac8-secureboot-dev.img.xz`** (350,827,732 bytes), with its **`.img.xz.sha256`** (`98ad211136e0d19e933c76c6a24da26d260f8ed1bf76dcc22e73633046dce448`) and the decompressed **`.img.sha256`** (`9563f4c38eefd2f3f5f8b5596f26aceb19629302c937805693af6fa9c4b42743`). Linux entry **7.4-rc3**, as in `84c95dd`.
- **Maxwell-V1-Flash on LexiEngine:** a runtime for the `maxwell_moe` architecture (block-sparse attention, hyper-connections, draft layer), our own quantizer and reference implementation for it, and its tokenizer. One RX 7900 XTX: 56-59 tok/s, 68-71 tok/s with drafts, up to 65,536 tokens of context: [Benchmarks](Benchmarks).
- **Panel:** LexiEngine instance context up to 1,048,576 tokens (was 262,144); Maxwell models start on Vulkan; LexiEngine instances are chat endpoints in the comparison, gateway and fleet views.
- **Engine:** reasoning streamed live for tool and JSON requests; a Gemma 4 draft model can no longer change the answer; faster exact Q6_K rows.
- Gate on this version: LexiEngine workspace 4,248 passed, 0 failed; server 581 passed, 0 failed; LexiKernel 841 passed, 0 failed; LexiOS 381 passed, 0 failed; the image passed its virtual-machine Secure Boot qualification on November 20.

### `84c95dd` — Secure Boot development image of November 19 (November 19, 2026)

- File: **`LexiSuite-84c95dd-secureboot-dev.img.xz`** (350,662,572 bytes), with its **`.img.xz.sha256`** (`fbc87010c17d95373f022c9a9423074916bf172cf4f56cbfd670180cf6aeabdc`) and the decompressed **`.img.sha256`** (`c91cd27c09eee165fcf6f1fbb1f41ccaea1c81d5905aaabdc4fade2284ef5270`). Linux entry **7.4-rc3**, as in `0a5222f`.
- **Fixes a regression in `0a5222f`:** background jobs and startup recovery could no longer start, stop or restart an instance after the per-user assignment check was added; every request path still checks the live assignment, now including safe restart and Auto-fit apply.
- **More security repairs:** credential fields after bracketed log prefixes and hyphenated names masked to the end of the field, URL fragment routes masked, and twelve further findings from the audit review.
- **Benchmarks measured again** against llama.cpp b12531 and Strata 0.2.16: [Benchmarks](Benchmarks).
- Gate on this version: LexiEngine workspace 4,230 passed, 0 failed; server 579 passed, 0 failed; LexiKernel 841 passed, 0 failed; LexiOS 381 passed, 0 failed; the image passed its virtual-machine Secure Boot qualification on November 19.

### `0a5222f` — Secure Boot development image of November 18 (November 18, 2026)

- File: **`LexiSuite-0a5222f-secureboot-dev.img.xz`** (350,602,448 bytes), with its **`.img.xz.sha256`** (`20f81257f1bdf8a40cbf9a51763e52aa8a427d028b5976d912b677ca4786f7ac`) and the decompressed **`.img.sha256`** (`dd3105fadd5b046d6481013f270b7d516e6841ac34b5f6ba9ea6ee7011023f2e`). Linux entry **7.4-rc3** (unmodified upstream tag `v7.4-rc3`, signature verified, 133 signed modules).
- **Security repairs** from a whole-source audit and two reviews of it: per-user instance assignment enforced on every start, stop and restart path; secrets masked by whole field in logs, support bundles and saved settings, including URL queries and fragments; login admission; SSH strict key exchange; Wi-Fi handshake retries; DHCP renewal; virtual-machine settings.
- **DFlash draft model** for LexiEngine instances in the Panel (`--spec-draft-model`).
- **First runtime for hybrid state-space models with expert layers** (`nemotron_h_moe`). Nemotron 3.5 Bolt results are in [Benchmarks](Benchmarks).
- Gate on this version: LexiEngine 4,227 passed / 0 failed, server 571 / 0, LexiKernel 841 / 0, LexiOS 380 / 0; the image passed its virtual-machine Secure Boot qualification on November 18.
- The November 18–19, 2026 [benchmarks](Benchmarks) were measured on this version.

### `00e4654` — Secure Boot development image of November 17 (November 17, 2026)

- File: **`LexiSuite-00e4654-secureboot-dev.img.xz`** (350,113,596 bytes), with its **`.img.xz.sha256`** (`7034fbbf38d277fb47029f9238607e366028145b9efda6a687c89ff17d695ae3`) and the decompressed **`.img.sha256`** (`63bf2c4c38af47e17011c1a71eff440fb34141472919dae18d2b1e27b5844578`). Linux entry **7.4-rc2**, as in `ae24156`.
- **No registry crate in any shipped program.** The last third-party Rust crates the project depended on are replaced by its own code: gzip (fuzzed with 3.6 million damaged streams), the Rust lexer of the unsafe audit, the Win32 and macOS system declarations and the Objective-C layer of the Metal back end (compiles for both Apple targets; not run on a Mac).
- **The Rust standard library is built without its backtrace code**, so `addr2line`, `gimli`, `object` and `miniz_oxide` are not in the image's programs. The standard library and `hashbrown`, its hash map, remain and are credited.
- **Notices generated from the image itself.** Earlier images carried a license folder from a build of October 30: it listed crates no longer in the image, did not credit the Rust standard library, and its kernel source offer named Linux 7.3 without a contact. The notices are now written at build time from the kernel build record, the toolchain and the source, and the build fails if a program carries code without a notice. Source requests for the kernel: `source@lexipanel.com`. See [Third-party credits](Third-Party-Credits).
- **The Panel's WebAssembly GUI module is built from the current source** (earlier images shipped a build of October 29).
- **Faster builds, a request size limit in the engine server.** The image chain takes 29 minutes, down from 53.
- Benchmarks: the tables were measured on `ae24156` on November 16; this version's engine gave the same output and speed in a spot check on November 17.
- Tests on its source: engine 4,214 passed, 0 failed, GPU server 570, LexiOS 379 and 1,107, LexiKernel 841 and 899, packets 1,090 passed, none failed in those suites; one Panel usability test fails in the combined run and passes alone, as before. The image passed the nine boots of the VM qualification.

### `ae24156` — Secure Boot development image of November 16 (November 16, 2026)

- File: **`LexiSuite-ae24156-secureboot-dev.img.xz`** (352,048,184 bytes), with its **`.img.xz.sha256`** (`e890e6f0818a8a9dbe5f96360d81652cb052661adbeea7627e18e6837de848b0`) and the decompressed **`.img.sha256`** (`cc8649ca0f9717c2a94226a190820cb6b4ce9f90f8b6cd5ec25717b54cbd183f`). Linux entry **7.4-rc2**, as in `92ff3f3`.
- **Superseded by `00e4654` above.**
- **Engine: Qwen3.8 Flash-Next: long prompts are read in chunks, and the first token comes sooner than on Strata.** The previous version processed a prompt one token at a time on this 94 GB mixture-of-experts model. Prompts now run block by block in chunks of up to 16,384 tokens: each block's routed experts are loaded once per chunk, the next block's experts are written into video memory while the card computes the current one, the chunk's memory is lent by the expert cache for the length of the prompt, and the expert picks are counted on the card. The recurrent blocks keep their state in registers and the dense projections use wider tiles. With a 16-bit cache the tokens equal token-by-token processing on the engine's checks. Through the server on one RX 7900 XTX at a 262,144-token context, the first token of a 15,998-token prompt comes after 39.3 s (Strata 0.2.13 on the same card and tokens: 65.4 s) and of a 255,999-token prompt after 11 min 52 s (Strata: 13 min 24 s). The table and the cases where Strata is ahead are in [Benchmarks](Benchmarks).
- **Engine: Qwen3.8 Flash-Next: generation after a long prompt no longer stalls on the prompt's experts.** A long prompt left the routing scores so high that the expert caches kept the prompt's experts while the answer needed others, and most of each generated token was spent reading experts from the drive. The scores are now scaled down before generation, keeping their order, and the promotions that displace a cached expert follow the number of routes chosen. After a 255,999-token prompt generation went from 1.73 to 3.76 tok/s, with the same tokens.
- **Engine: Qwen3.8 Flash-Next in the server: 4-bit caches, prompt reuse, contexts past the declared window.** The server accepts the q4_1 and q4_0 K/V cache types for this model, keeps the state of the last prompt so a request that continues it or starts with it skips those tokens, holds one memory loan across the pieces of a served prompt, and plans and serves contexts longer than the model's declared 262,144 tokens, up to 1,048,576. At a 524,288-token context the engine's runner read a 499,999-token prompt to its first token in 29 min 22 s, and at 1,048,576 a 993,287-token prompt in 81 min 17 s; through the server a prompt is limited to 1 MiB of request in this version (about 250,000 tokens of source code).
- **Panel, LexiOS and LexiKernel: Fixes from a whole-source audit.** Panel: `GET /api/params` no longer returns secrets to a viewer; a request that names an instance more than once is refused; a download whose checksum does not match removes its partial file; the Models tab escapes model file names; imported bcrypt accounts with passwords longer than 72 bytes verify again; API tokens record their last use; the GPU monitor and GPU diagnostics read the instance's own card. LexiOS: the SSH server starts when IPv6 cannot be bound and IPv4 is up; the installer writes static DNS to the resolver file the system reads; rollback installs root files from root-owned copies of what was approved; the media writer refuses to offer disks when a mount cannot be traced to a device. LexiKernel: three locks that an interrupt could deadlock now mask interrupts, a failed address-space retirement can be retried, pages of a closed file can never be served to a new one, and the process view no longer rebuilds under the machine lock after most system calls.
- RTX 2060 numbers are unchanged. Every benchmark table was measured again on this version on November 16, 2026.
- **Known fault:** Gemma 4 31B at its largest contexts (about 196,000 tokens and up on a 24 GB card) can refuse a later prompt on the same server with an out-of-memory error; see [Benchmarks](Benchmarks).
- Tests on its source: engine 4,199 passed, 0 failed, GPU server 570, Panel library 2,354, LexiOS 1,616 and LexiKernel 841 and 899 passed, none failed in those suites; one Panel usability test fails in the combined run and passes alone, as before. The image passed the nine boots of the VM qualification.

### `92ff3f3` — Secure Boot development image of November 14, evening (November 15, 2026)

- File: **`LexiSuite-92ff3f3-secureboot-dev.img.xz`** (351,788,100 bytes), with its **`.img.xz.sha256`** (`2bd0ea504ad451eb01958784ed9ee21f0efe2c5b0b87f9ee83541492d4bff1af`) and the decompressed **`.img.sha256`** (`a726af0dc55596fc331e84169ffe758eaef556f9412fe66bb79ac1cc9933e59f`). Linux entry **7.4-rc2**, as in `14d173b`.
- **Superseded by `00e4654` above.**
- **Engine: Gemma 4 generates faster than llama.cpp 1.0.0.** The fused normalization kernel that the previous version shipped switched off is corrected and on by default. Its add-then-normalize step computed 1/RMS with a separate multiply and add where the kernel it replaces uses one fused operation, so the two differed in the last bit on rows whose mean square is near epsilon. With the fused form written out, output is identical bit for bit: 0 of 262,144 logits differ at every one of 10 steps on Gemma 4 E4B and on Gemma 4 31B, and a kernel test over rows spanning eight orders of magnitude finds no difference. Default settings on the RX 7900 XTX: the 31B generates at 38.9 / 38.0 / 36.9 tok/s against llama.cpp 1.0.0's 37.3 / 36.2 / 34.7, and E4B at 156 / 148 / 146 against 137 / 133 / 129. `LEXI_GEMMA4_NORM_CHAIN=0` switches the kernel off.
- **Engine: Deep prompts on Gemma 4 31B finish.** In the previous version a prompt beyond about 130,000 tokens was read to the end and then refused for memory on its last pass. The plan now counts the driver's and the allocator's overhead as its own term, and the 133,525- and 201,371-token prompts complete, ahead of llama.cpp 1.0.0 in prompt processing and in generation (see [Benchmarks](Benchmarks)). The largest context for the 31B on a 24 GB card is about 205,000 tokens. One fault remains at those contexts and is described there.
- **Engine: Qwen3.8 Flash-Next runs on the GPU.** The engine now serves this 94 GB mixture-of-experts model (architecture `qwen4exp`, file read as shipped at UD-IQ4_XS) on a 24 GB RX 7900 XTX through the Vulkan back end and its OpenAI-compatible routes. Every stage runs on the card; routed experts are kept in video memory, then system memory, then read from the file, with sizes taken from free memory at start, and a built-in routing profile decides what is loaded first. Contexts up to 262,144 tokens are accepted, with a 16-bit or a 4-bit K/V cache. The tokens match the engine's CPU reference on its parity prompts. What it does not do yet: prompts are processed one token at a time, so a long prompt is slow; the model's draft head is not used in serving; a second card does not help; and the Panel has no screen for this path, so it is started with engine flags. Measurements against other engines will be published once prompt processing is batched.
- **Panel: Value shaping in the Abliteration Lab.** The lab's page and its status route now describe two ways to change how a model treats value-laden topics: direction surgery on value-topic prompts, alone or mixed with refusal prompts in one capture corpus, using the lab's existing capture, discovery, plan and apply steps; and the published supervised fine-tuning recipe of Arete-27B (data set, format, optimizer, schedule), with what that training measurably changed in the weights and adapter guidance derived from it. The fine-tune itself is a training run outside the page, and quality is not established for either route.
- **Engine: The engine test that failed in the previous version is corrected.** The VM-memory test identified its mapping by address and raced with other tests; it now identifies it by the backing file. All 4,194 engine tests pass.
- LexiOS and LexiKernel are as in `14d173b`. RTX 2060 numbers are unchanged. Every benchmark table was measured again on this version on November 15, 2026.
- **Known fault:** Gemma 4 31B at its largest contexts (about 196,000 tokens and up on a 24 GB card) can refuse a later prompt on the same server with an out-of-memory error; see [Benchmarks](Benchmarks).
- Tests on its source: engine 4,194 passed, 0 failed, GPU server 570, the CUDA kernel suite on the card 185, Panel library 2,347, LexiOS 1,611 and LexiKernel 836 and 894 passed, none failed in those suites; one Panel usability test fails in the combined run and passes alone, as before. The image passed the nine boots of the VM qualification.

### `14d173b` — Secure Boot development image of November 14 (November 14, 2026)

- File: **`LexiSuite-14d173b-secureboot-dev.img.xz`** (351,058,120 bytes), with its **`.img.xz.sha256`** (`66d1c50878a000cf6949b4dc6f2ea4eeb590fcd07e6e6281f651e2950abf02a0`) and the decompressed **`.img.sha256`** (`1bb47e45fc14dfc4eea1c7a6b64f65650e8a746bd89c1fa92cb71383225f0c0b`). Linux entry **7.4-rc2**, as in `afaf544`.
- **Superseded by `92ff3f3` above.**
- **Engine: Gemma 4 prompts are read about twice as fast.** Layers that reuse another layer's keys and values run only the rows that produce output, attention loads each key/value row once for the query heads that share it, and prompt passes are 512 rows. Output is identical bit for bit. Gemma 4 E4B on the RX 7900 XTX: 556 tokens 1,812 to 3,782 tok/s, 3,595 tokens 2,300 to 5,688 tok/s (llama.cpp 1.0.0: 3,370 and 5,923).
- **Engine: a wrong result on Gemma 4 prompts longer than the sliding window is fixed.** The local key/value ring now holds the window plus one prompt pass; a device test passes with the fix and fails without it.
- **Engine: Gemma 4 31B is supported.** Default settings on the RX 7900 XTX: prompts 561 / 684 tok/s against llama.cpp 1.0.0's 469 / 594, generation 35.4 / 34.7 / 33.7 against 37.2 / 36.2 / 34.8 tok/s.
- **Engine: a 4-bit K/V cache for Gemma 4 and contexts up to 262,144 tokens.** The memory plan prints the largest context that fits the card (about 205,000 tokens for the 31B on 24 GB). At a 210,176-token context the 31B reads a 3,595-token prompt at 817 tok/s and a 32,966-token prompt at 548 tok/s, against 661 and 447 for llama.cpp 1.0.0. **Known fault:** on the 31B a prompt beyond about 130,000 tokens stops with an out-of-memory refusal on its last pass; the correction is in test for the next version.
- **Engine: Gemma 4 generation stores keys and values in 16 bits.** Identical output, half the cache, about 1.5 GB less video memory on the 31B. E4B generation 135 / 129 / 125 to 139 / 134 / 131 tok/s. `LEXI_GEMMA4_NORM_CHAIN=1` (off by default) takes the 31B to 38.9 / 37.9 / 36.8 tok/s.
- **Engine: the Gemma tokenizer is 14 times faster on a long prompt**, same tokens.
- **Rust 1.100.0** is the pinned toolchain; the gates and the image build ran on it.
- LexiOS, LexiKernel and the Panel are as in `afaf544`. RTX 2060 numbers are unchanged.
- Tests on its source: engine 4,164 passed and 1 failed (a timing race inside one VM-memory test; it passed on three reruns and is corrected in the next version), GPU server 570, the CUDA kernel suite on the card 185, LexiOS, LexiKernel and Panel as before. The image passed the nine boots of the VM qualification.

### `afaf544` — Secure Boot development image of November 13, evening (November 13, 2026)

- File: **`LexiSuite-afaf544-secureboot-dev.img.xz`** (350,967,784 bytes), with its **`.img.xz.sha256`** (`ee790fcf10dcf0c26254c9f47229bb1f17ddb4c49c51ce839af63053605d5869`) and the decompressed **`.img.sha256`** (`24aae3d351bb63aed581faf385bfc1c399f21745958924804b8f768209e26676`). Linux entry **7.4-rc2**, as in `5db82d6`.
- **Superseded by `14d173b` above.**
- **Engine: long prompts on the 4-bit cache are read up to 33% faster.** A new prompt attention kernel packs the query heads that share a key/value head so no GPU subgroup idles and stages each key/value tile 24 times instead of 32. Same arithmetic, output identical bit for bit. On a 27B model at a 262,144-token context: 33,000 tokens 765 to 832 tok/s, 134,000 tokens 489 to 604 tok/s, 262,000 tokens 335 to 445 tok/s. `LEXI_VK_Q41_TILE=v1` restores the previous kernel.
- **Engine: a rare wrong result in the previous prompt kernel is fixed** (a key split shorter than one tile could turn a row into NaN).
- **Engine: prompt working memory is released and reused.** Peak video memory during a 3,600-token prompt on the RX 7900 XTX: a 9B model 7.4 to 5.6 GB, Gemma 4 E4B 11.2 to 5.6 GB, same text, same speed. `LEXI_PROMPT_REUSE=0` turns it off.
- **Engine, RTX 2060:** a 9B model's prompt processing went from 245 / 233 to 378 / 352 tok/s and its generation from 45.1 / 44.4 / 40.2 to 47.7 / 47.0 / 42.6 tok/s, same text.
- **Quantizer calibration** runs on every core and accepts recurrent-block projections and projections up to 16,384 wide.
- **Against llama.cpp 1.0.0** (released November 13) on one RX 7900 XTX, 27B Q4_K_M at a 262,144-token context with a 4-bit cache and draft-head speculation on both: generation 76.8 against 65.3 tok/s on a short prompt and 70.0 against 55.8 after 33,000 tokens; prompts read at 916 against 725 tok/s (3,600 tokens) and 832 against 605 (33,000). LexiEngine answered 134,000-token and 262,000-token prompts; llama.cpp 1.0.0 returned nothing on either. See [Benchmarks](Benchmarks).
- LexiOS, LexiKernel and the Panel are as in `5db82d6`.
- The test sets passed on its source (engine 4,155, GPU server 570, the CUDA kernel suite on the card 163, LexiOS, LexiKernel and Panel as before), and the image passed the nine boots of the VM qualification.

### `5db82d6` — Secure Boot development image of November 13, morning (November 13, 2026)

- File: **`LexiSuite-5db82d6-secureboot-dev.img.xz`** (350,878,240 bytes), with its **`.img.xz.sha256`** (`445e314a4e49ffeaa3a807f4b7db05e9410f25f463c85a594e9c2c13b7a68506`) and the decompressed **`.img.sha256`** (`34b836bd20246ecc6c97f37b0e5f8887045fa19c7106f5388351d639511b0836`). Linux entry **7.4-rc2**, as in `3db31f8`.
- **Superseded by `afaf544` above.**
- **Engine: long prompts are read 14% to 37% faster.** Every prompt pass rebuilt the row-index lists of its gathers and found the stored copy by comparing the whole list; they are now found by their short per-token form. On a 27B model at a 262,144-token context a 3,600-token prompt went from 660 to 905 tok/s and a 253,000-token prompt from 293 to 336 tok/s, with the same output.
- **Engine, Vulkan: prompt attention on the default cache loads each key and value once** for the query heads that share it, in three passes whose sums keep their order, so the bytes written are unchanged. The kernel is 9 times faster at 4,096 cached tokens. With default settings a 3,600-token prompt on a 9B model went from 1,400 to 2,877 tok/s.
- **Engine, RTX 2060: prompt processing is about three times faster** (a 9B model: 89 / 68 to 242 / 220 tok/s, same text): integer Q6_K tiles, compact Q4_K tiles, shared attention scores and kept gather bounds, each with an off switch.
- LexiOS, LexiKernel and the Panel are as in `3db31f8`.
- The test sets passed on its source (engine 4,154, GPU server 568, the CUDA kernel suite on the card 149, LexiOS, LexiKernel and Panel as before), and the image passed the nine boots of the VM qualification.

### `3db31f8` — Secure Boot development image of November 12, third build (November 12, 2026)

- File: **`LexiSuite-3db31f8-secureboot-dev.img.xz`** (350,680,412 bytes), with its **`.img.xz.sha256`** (`7fb993e68a2d75fe5633081173f0302c67ddf5d956f2f5bd4688c64139c66a1f`) and the decompressed **`.img.sha256`** (`4689a59c544c4ba739d8a0503967f6aea343425af1a548527063096d511341da`). Linux entry **7.4-rc2**, as in `1123d04`.
- **Superseded by `5db82d6` above.** This file is on [Hugging Face](https://huggingface.co/Wa1k3r/LexiSuite).
- **Boots LexiKernel on a Ryzen desktop** (MSI X570 Tomahawk, Ryzen 9 5900X, 24 CPUs): both NVMe drives and the Realtek RTL8125B 2.5G card bind, the card takes its address over DHCP, serves the Panel to another machine and answers ping, and the USB keyboard works on the local console. Each fix below was found by booting that PC.
- Network card: mapping a device's registers now turns its memory decoding on (firmware leaves it off on devices it did not use, and the card was refused on a garbage revision); the receive ring keeps working past its first 64 frames; a damaged or oversized frame is dropped instead of ending the interface.
- Storage: NVMe 1.2 and 1.3 drives are driven (1.4 was required before). Internal drives stay read-only until approved.
- Local console: USB keyboards and mice are on by default and are read without holding the USB controller; lock LEDs work; typed actions are read (`N`, `U`, `Y`; `R` and `P` with a typed confirmation in any letter case).
- **Setup code:** `Lp1-` and four groups of four instead of 64 digits; either case, with or without the dashes.
- Ping is answered on development media; a refused disk or network card is named on the stop page with its reason; the setup page keeps its hardware-security report for 30 seconds.
- The LexiOS, LexiKernel, Panel and server test sets passed on its source with one test corrected afterwards, and the image passed the VM qualification (the nine boots listed under `1123d04`) and a test that types on the local console. The GPU engine test set was last run on `4b6d0cdb`; no engine code changed since.

### `1123d04` — Secure Boot development image of November 12, second build (November 12, 2026)

- File: **`LexiSuite-1123d04-secureboot-dev.img.xz`** (350,681,260 bytes), with its **`.img.xz.sha256`** (`8ecf1d43eac73264a889f1ee033c3a1c015f535045c301b859fddbecf555d14d`) and the decompressed **`.img.sha256`** (`a05a9d960444ef024abb2abc220838ce4e0dbea1e0a829ad980aea1e95e45335`). Linux entry **7.4-rc2**, as in `4b6d0cd`.
- **Superseded by `3db31f8` above.**
- **For someone using it, it is `4b6d0cd` below:** the Panel, LexiEngine and LexiOS in it are that source plus one corrected Panel test. Everything listed under `4b6d0cd` applies.
- New in the source it is built from, and **switched off in this image**: LexiKernel's own driver takes a physical GeForce RTX 2060 from power-on to a finished job. With the card passed through to LexiKernel in a virtual machine, it runs the card's firmware-security image, the booter and the GSP firmware; the firmware identifies the card (TU106-A, 6 GiB) and lists its ten engines; the instance-memory window works; a GPU address space with host-owned page tables and a command channel on a copy engine are accepted; and a copy-engine job copies a 4 KiB page with all 1,024 words equal. Ten assumptions the synthetic tests had passed were corrected by the card, each with a test. This needs a boot option and a build that carries the vendor's firmware, which release images do not. There is no graphics or compute context yet, so no model runs on this card under LexiKernel.
- The LexiOS, LexiKernel, Panel and server test sets passed on its source, and the image passed the VM qualification: LexiKernel first and second start, the Linux entry, an AMD IOMMU boot, a Ryzen 5000 CPU model, devices behind PCIe ports, and refusal of an unenrolled stick, a tampered rollback file and a tampered kernel. The GPU engine test set was last run on `4b6d0cdb`; no engine code changed since.

### `4b6d0cd` — Secure Boot development image of November 12 (November 12, 2026)

- File: **`LexiSuite-4b6d0cd-secureboot-dev.img.xz`** (350,681,560 bytes), with its **`.img.xz.sha256`** (`459b6e3e1a0bb584f30f116fc641ae80333ad3f20f12637ed749dfa6dd6832d1`) and the decompressed **`.img.sha256`** (`7fa13bee353d1d800338c1e06a12ceb3f64769ede03dcc527b2c4788d65f643b`). Linux entry **7.4-rc2**, as in `795b4a9`.
- **Superseded by `1123d04` above.** It is on the [Releases page](https://github.com/W61k3r/LexiSuite-Releases/releases) as "LexiSuite Testing Image 8"; everything it introduced is in `1123d04`.
- New in LexiEngine: it serves agent applications over the network. Thinking is returned apart from the answer (`reasoning_content`); a reasoning level in the request is accepted; tools and tool history go through the model's own chat template and calls are read in the JSON and the function/parameter form; ordinary tool schemas are served; several model names can be declared; a request can wait for a busy slot (`--queue-wait`); TLS in the engine, or plain HTTP on the network only with an API key. See [LexiEngine launch options and API behavior](Engine-API) and [LexiEngine on the network](Engine-Network-Access). The engine also refuses at start a context that does not fit the card, with the largest that does.
- Faults fixed that were found by running an agent application against it: one request with no possible token made the engine refuse every later request; an apostrophe followed by a multi-byte character crashed the tokenizer; a tool call made from the model's thinking was returned as thinking.
- Measured before and after on an idle Radeon RX 7900 XTX: no slowdown on DeepSeek-V2-Lite, a 9B and a 27B model (prompt processing and generation within 1%, the 27B's generation within its run-to-run range).
- New on the stick: a FAT32 `LEXISUITE` volume that opens on Windows, macOS and Linux, with the Linux installer, the stick writer, portable Linux binaries and the documents. The Windows and macOS folders hold a note: nothing has been linked or run on those systems yet. The stick cannot yet install itself to an internal disk.
- New in the Panel: all 21 languages cover the feature names, tooltips and guided-task text (machine translation, not yet read by native speakers); main can be switched between llama.cpp and LexiEngine; Duplicate copies an instance of any engine. Ternary (1.6-bit) model support is experimental and off unless chosen.
- New in LexiKernel: dynamically linked programs in its ELF loader (tested, not yet used by the booted system); `lk.user_cpus=all`; more of its RTX 2060 driver, which on the physical card reads the whole video BIOS and prepares the first firmware step, without yet running firmware on the card. LexiKernel now admits executables up to 128 MiB: the Panel had grown past the earlier 64 MiB limit, which this image's own boot test caught.
- The full gate set passed on its source, and the image passed the VM qualification: LexiKernel first and second start, the Linux entry, an AMD IOMMU boot, a Ryzen 5000 CPU model, devices behind PCIe ports, and refusal of an unenrolled stick, a tampered rollback file and a tampered kernel.

### `795b4a9` — Secure Boot development image of November 11 (November 11, 2026)

- File: **`LexiSuite-795b4a9-secureboot-dev.img.xz`** (321,342,828 bytes), with its **`.img.xz.sha256`** (`3d2263196b4b7bf391aee3744969b3a488092ba0e1bfb9ac66887f95a43143e1`) and the decompressed **`.img.sha256`** (`ccda3083a7153465cecdcee6424cd1b9dc2f862b3fe0845995563b86675582d3`). Linux entry **7.4-rc2**, as in `5f859a7`.
- **LexiEngine is unchanged from `5f859a7`**, so the [Benchmarks](Benchmarks) apply as measured.
- New in LexiKernel: its own RDNA3 driver starts a physical Radeon RX 7900 XTX as far as running a command buffer from a user address space with an interrupt-delivered fence (tested with the card passed through to LexiKernel in a virtual machine; no shader yet, so GPU work under LexiKernel still uses the Linux driver-domain guest); a first read-only contact with a GeForce RTX 2060; `TCP_NODELAY` in its TCP stack. The GPU bring-up runs only when asked for with the `lk.gpu_probe` boot option.
- The full gate set passed on its source commit, and the image passed the VM qualification: LexiKernel first and second start, the Linux entry, an AMD IOMMU boot, a Ryzen 5000 CPU model, devices behind PCIe ports, and refusal of an unenrolled stick, a tampered rollback file and a tampered kernel.

### `5f859a7` — Secure Boot development image with the November 10 engine (November 10, 2026)

- File: **`LexiSuite-5f859a7-secureboot-dev.img.xz`**, with its **`.img.xz.sha256`** and the decompressed **`.img.sha256`**. Linux entry **7.4-rc2**, as in `0839e30`.
- New in the engine since `0839e30`: draft-head speculation for sampled requests as well as greedy ones; contexts up to 1,048,576 tokens accepted, with admission that charges working memory once; no fixed memory budget (the engine sizes itself from the card); DeepSeek-V2 on Vulkan rebuilt (batched prompt passes, matrix-core attention and experts, 16-bit and latent caches, the previous request's prefix kept).
- The full gate set passed on its source commit, and the image passed the VM qualification: LexiKernel first and second start, rollback variable creation, the Linux entry, an AMD IOMMU boot, a Ryzen 5000 CPU model without PCID, devices behind PCIe ports, and refusal of an unenrolled stick, a tampered rollback file and a tampered kernel.
- Supersedes `0839e30`. Install with `install-to-usb.sh` or an image writer: [Install from USB](Install-From-USB).

### `0839e30` — Secure Boot development image with Linux 7.4-rc2 (November 9, 2026)

- File: **`LexiSuite-0839e30-secureboot-dev.img.xz`**, with its **`.img.xz.sha256`** and the decompressed **`.img.sha256`**. Same LexiSuite code as `c4ce6d8` (the classic Panel with tabs on top, drop-down menus and sub-tabs); the Linux entry moves from 7.4-rc1 to **7.4-rc2** (`7.4.0-rc2-lexios-usb`).
- The kernel is built from the `v7.4-rc2` tag, whose signature by Linus Torvalds was verified, with the same LexiOS configuration as 7.4-rc1 (no setting changed) and all 133 modules signed.
- Passed the VM qualification: LexiKernel first and second start, rollback variable creation, the Linux entry, an AMD IOMMU boot, a Ryzen 5000 CPU model without PCID, devices behind PCIe ports, and refusal of an unenrolled stick, a tampered rollback file and a tampered kernel. Not yet booted on the Ryzen desktop.
- Supersedes `c4ce6d8`.

### `c4ce6d8` — Secure Boot development image (November 8, 2026, evening)

- File: **`LexiSuite-c4ce6d8-secureboot-dev.img.xz`**, with its **`.img.xz.sha256`** and the decompressed **`.img.sha256`**. Passed the VM qualification: LexiKernel first and second start, rollback variable creation, the Linux entry, an AMD IOMMU boot, a Ryzen 5000 CPU model without PCID, devices behind PCIe ports, and refusal of an unenrolled stick, a tampered rollback file and a tampered kernel.
- New since `1c5fa3c`: the classic Panel page is the Panel again, with tabs on top, drop-down menus and sub-tabs ([Panel Navigation and Help](Panel-Navigation-and-Help)). Pages that existed only in the 11/07 interface open inside the classic frame, and old addresses of pages that only repeated a classic tab open the classic tab.
- The full gate set passed on its source commit. Not yet booted on the Ryzen desktop where the earlier images stopped.

### `1c5fa3c` — Secure Boot development test image (November 8, 2026)

- Test image of the 11/08 source, not a published release. Passed the VM qualification: LexiKernel first and second start, rollback variable creation, the Linux entry, an AMD IOMMU boot, a Ryzen 5000 CPU model without PCID, devices behind PCIe ports, and refusal of an unenrolled stick, a tampered rollback file and a tampered kernel.
- New since `051033e`: on a PC that does not verify the stick, a development image asks before starting LexiKernel unverified and says NOT VERIFIED on its status page; LexiKernel runs on CPUs without PCID; devices behind PCIe ports (USB and network on Ryzen desktops) get DMA; a stop page shows its diagnostic lines; IOMMU events of every type are reported; the Panel no longer restarts when it records an event on LexiKernel, and threads of a process stay on one CPU again.
- Not yet booted on the Ryzen desktop where the earlier images stopped.

### `051033e` — Secure Boot development image (status November 7, 2026)

- File: **`LexiSuite-051033e-secureboot-dev.img.xz`**; published under the **`LexiSuitet6`** release entry. Verify with its matching **`.img.xz.sha256`**; decompressed **`.img.sha256`** is separately provided.
- Boot menu: **1 LexiKernel** or **2 LexiOS on Linux 7.4** (actual kernel **7.4-rc1**). Both are development-signed with the LexiSuite owner certificate; Secure Boot requires owner certificate **append** to `db`.
- Verified in a **virtual machine** from unenrolled Secure Boot: both boot paths, LexiKernel first-boot anti-rollback-variable creation and reuse, AMD-IOMMU path and refusals of unenrolled/tampered kernel/tampered rollback material. **Physical Secure Boot boot remains unverified.**
- The `LEXIDATA` partition/filesystem grows to fill the USB stick at first boot; this was later confirmed on a **physical stick** as well as in a VM.
- Browser audits fixed issues in System, storage, model upload, start-at-boot, engine-start errors, chat initialization and Secure Boot status. Known LexiKernel limits include CPU/storage measurement and one intermittent freeze after console appearance.
- Development appliance ships **no models**; CPU/Vulkan upstream runtime on LexiOS passed referenced CPU/GPU text parity tests, with HTTPS downloads validating certificates.
- The native LexiKernel Navi 31 GPU driver remains **software/mock-tested only**; production and physical hardware GPU qualification not claimed. [Read the full status](Hardware).

### Earlier `LexiSuite-testing.img.xz` — Linux 7.3 testing image (context dated November 4, 2026)

- Booted LexiKernel and LexiOS **Linux 7.3** from one image. A 32 GiB virtual disk expanded its data partition successfully on both kernels; at the time physical-stick expansion was **not yet verified** (the later `051033e` status above supersedes this gap).
- Signed with a development owner key; initial instructions warned that an unenrolled key would prevent Secure Boot LexiKernel startup.
- Physical Intel laptop boot brought up networking, the console and Panel. Native AMD GPU remained untested; the driver-domain guest provided GPU access under LexiKernel.
- Performance claims for the earlier engine build were superseded by the later [benchmark record](Benchmarks); do not treat the Linux 7.3 image results as Linux 7.4 image results.
- Legacy checksum label **`SHA256SUMS`** belongs to this earlier image's release entry, not automatically to `051033e`.

## Panel version history from the checked-in changelog

The following are dated **October 4–6, 2026** in the source changelog. They describe changes in Panel/engine and release packaging, **not additional tested USB images**.

### 2.8.0-rc.2 — October 6, 2026 (private testing candidate)

- Integrated 24 performance batches across Panel, engine and OS integration; Responses API composition, GPU residency and scheduling interfaces, benchmark components and capability-guided controls.
- Fixed subset-logits handling, optimizer restoration/promotion safeguards, secret handling and packaging integration.
- Explicit release gates still open: accelerator factories, full GPU graph dispatch and physical-appliance qualification; unavailable operations must fail explicitly.

### 2.8.0-rc.1 — October 6, 2026 (testing candidate)

- Added bundled CPU reference runtime, engine catalog and validated separate-instance launch, with before/after binary backup.
- Added model-share cache, platform planning, runtime capability probes, maintenance windows and guarded integration/test coverage.
- Public qualification remained gated on physical inference, model parity and soak evidence; candidate is not a general-availability declaration.

### 2.7.0 — October 5, 2026

- Notifications, backup/diff and restore, model library integrity and cleanup, fleet model synchronization, maintenance windows, signed LexiOS evidence and network-share storage locations.
- Added scoped expiring/rotatable tokens and route-derived API discovery, observability, measured tests and configuration-transfer tooling.
- Added guarded network/storage operations with rollback planning and explicit privileged controls.

### 2.6.0 — October 5, 2026

- Reworked network changes around reviewed **apply / confirm / revert** workflows; added fleet link measurements and crash evidence.
- Added read-only/native Rust views for Status, Bench, Optimize, GPU/Power, Models, Builds, Files, Access/Fleet and related sections; privileged operations kept their confirmations.
- Added per-instance metrics, bounded telemetry and appliance protocol-v0 integration with explicit Linux fallbacks.

### 2.5.0 — October 5, 2026

- Reunified the classic Panel as the normal UI, retaining advanced native views at `/rust`.
- Exposed alerts, engine capabilities, benchmark comparisons and per-instance engine flag checking in familiar tabs.
- Kept Fleet hidden in the default single-server layout unless enabled in Panel layout; customized UI files remain respected.

### 2.4.0 — October 4, 2026

- Introduced reproducible CPU perplexity/KLD and deterministic compatible-API task evaluation, bootstrap confidence intervals, qualification records and Quant Forge quality gates.
- Added evaluation history/UI and repaired navigation and release-route metadata.

### 2.3.0 — October 4, 2026

- Added inference-fabric streaming with backpressure, disconnect cancellation for streaming, failover and timing metrics.
- Added engine capability catalogs and validation, node telemetry/alerts, the hardware safety governor, measured tuning and Quant Forge changes.
- Expanded native Panel pages, signed update bundles and localized navigation with English fallback; selective localization was **not** full-product translation coverage.

### 2.2.1 — October 4, 2026

- Corrected file/folder download naming, including international filename encoding.

### 2.2.0 and earlier — grouped in the changelog (individual earlier numbers not supplied)

- Added typed decision, scoring, routing and calibration work, including exact model/runtime/candidate binding and later deployment quality gates.
- Added language selection and the earlier inference integration; validation results and restrictions are feature-specific rather than broad guarantees.
- The changelog **does not enumerate separate patch releases inside this grouped section**; no imaginary version history is implied.

### Unreleased — Phase 1 hardening (separate changelog entry)

- Added durable bounded inference-fabric state, failover, quantization integrity checks and transaction recovery.
- Hardened authentication, malformed-request rejection, secret comparison and single-user listener restrictions.
- **Unreleased** does not mean included in every distributed image; inspect the exact build before relying on a capability.

## Benchmarks and tested status cross-reference

- **November 6–7**, newer source benchmark record: 27B RX 7900 XTX on host **Linux 7.3**, **not the USB image**, controlled context and power; see [Benchmarks](Benchmarks). The benchmark-context engine revision and later README revision are not identical; compare only runs with known provenance.
- The source snapshot reports approximately **1.78 million Rust lines / 327 crates / 15,405 test functions**. Source counts do not establish production readiness.
- LexiKernel still has incomplete CPU/storage telemetry and native RDNA3 physical qualification; [Kernels](Kernels), [Hardware](Hardware), [Security](Security) explain boundaries.

## Release and update controls

| Control / artifact | Meaning |
|---|---|
| **Image filename and matching SHA-256** | Binds a specific archive to its published digest; never mix checksum files across releases. |
| **Boot menu 1 / 2** | Chooses LexiKernel or this image's Linux 7.4-rc1 path. |
| **Secure Boot `db` Append** | Adds trust for the *matching* development signing certificate; future keys need separate enrollment. |
| **Storage / Backup / Updates** | Review, sign, stage, confirm and recover appliance changes; do not skip verification or rollback policy. |
| **Panel version/build display** | Helps distinguish changelog claims from the binary actually running. |

[Home](Home) · [Install from USB](Install-From-USB) · [Secure Boot](Secure-Boot) · [Benchmarks](Benchmarks) · [License](License)
