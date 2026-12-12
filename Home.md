# LexiSuite: a complete local AI platform, in Rust, from the kernel up

**Current version: `f13f84e`, December 12, 2026 (Testing Image 29).** The USB image, the download and the change list are this version. These pages, the README and [lexipanel.com](https://lexipanel.com/) share the same benchmark results: the Qwen4-35B and Flash-Next figures of `f13f84e`, including long context ([Benchmarks](Benchmarks)), the list measured on version `ad31b74` on December 5–6, 2026 against llama.cpp b13023 and Strata 0.2.28, and the full release list measured on version `d484004` on November 27–28, 2026, each labeled with its version.

**If you used a stick older than `45f8ce5` with Secure Boot on:** Version `f13f84e` uses the same certificate as every image since `45f8ce5` (November 29, 2026), so a PC that started one of those needs nothing new. Images from `45f8ce5` on are signed with a new development certificate (valid November 29, 2026 to November 29, 2031; the earlier one expired on December 5, 2026). A PC that enrolled the earlier certificate refuses these images with Secure Boot on (tested in a virtual machine, November 29, 2026) until the new certificate is appended to `db` once, by the same steps. See [Secure Boot](Secure-Boot).

**LexiSuite is everything needed to run AI models on hardware you own, built as one system:** an operating system that boots into a control panel, an inference engine that runs the models on your GPU, a kernel designed around inference, and the Panel that operates all of it. It boots from one USB image and nothing in it depends on a cloud service.

**As of December 10, 2026, its author has put 1,000 hours of direct work into this project.** It is not a front end for someone else's engine and not a wrapper around llama.cpp. The engine, its GPU kernels, the Panel and the agent are original Rust code, 2,604,286 lines in 6,122 files in one codebase (version `f13f84e`, research code under `experimental/` not counted), developed daily by its author as their own primary AI platform.

**It also runs the engines and front ends you already use.** From the same GUI the Panel downloads, builds, starts, benchmarks and tunes llama.cpp, vLLM, Camelid, audio.cpp, stable-diffusion.cpp and ComfyUI next to LexiEngine, checks an instance for Hermes agents, gives Open WebUI and other chat front ends one gateway address for every running instance, and attaches to Ollama, LM Studio, KoboldCpp and any OpenAI-compatible server. See [Builds and engines](Panel-Builds-and-Engines) and [Compatible endpoints](Reference-Compatible-Endpoints). What comes from outside the project is listed in [Third-party credits](Third-Party-Credits).

| Component | What it does |
|---|---|
| **LexiEngine** | Runs GGUF models on Vulkan (AMD, Intel, NVIDIA), CUDA and CPU, behind OpenAI-compatible and Anthropic Messages-compatible APIs |
| **LexiPanel** | One browser GUI for models, instances, chat, benchmarks, tuning, training, users, storage, fleets and virtual machines |
| **LexiAgent** | An AI agent of our own: reads, edits and runs a project with the model you host, every call behind one gate, commands in a kernel-enforced sandbox, supervised from the Panel |
| **LexiOS** | Bootable appliance OS: startup, network, firewall, disk growth, recovery and signed updates |
| **LexiKernel** | A Rust kernel with a Linux application interface, built around inference; the second boot choice on the same stick |

## Why nothing else is like it

Local AI is usually assembled from separate projects: a Linux distribution, an inference server, a chat front end, a hypervisor, quantization and training scripts, monitoring. LexiSuite is all of those layers as one product, written to one set of rules and tested together.

- **New in `f13f84e` (December 12, 2026), 421 changes since `4431349`:**
  - Qwen4 **drafting is exact on every turn** of a conversation: 24 of 24 agent sessions gave the same text with the draft head as without it.
  - **Tool calls and the chat, Messages and Responses APIs** hold up through long agent sessions.
  - The engine picks its **graphics-card kernels by what the card can do**.
  - The Linux boot entry is **Linux 7.4-rc6**.
  - Speed: Measured on `f13f84e` (December 12, 2026, one Radeon RX 7900 XTX), Qwen4-35B-A3B: after a 250,348-token prompt, with the rotated 4-bit cache, the first token in 129 s and 125.3 tok/s writing (llama.cpp b13132 with q4_0 on December 10: 429 s and 67.9); after short prompts 147.0 to 162.4 tok/s, and 178.6 to 199.1 with the draft head (llama.cpp b13132: 85.0 to 98.0, and 100.2 to 110.9 with its draft mode; see [Benchmarks](Benchmarks)).

  [Release notes](Release-Notes), [every change](Changes-f13f84e).

- **New in `4431349` (December 10, 2026), 450 changes since `ad31b74`:**
  - The Panel serves **HTTPS by itself** on the Linux entry and on installed disks. The console shows the certificate's fingerprint to compare with the browser's warning, and clear text is answered only for the machine itself.
  - Qwen4's **draft head now writes the same text as plain decoding**.
  - The Panel has a **System monitor** (processors, memory, GPUs, drives, network, sensors and processes on one page), and **Chat follows the instance** when its model or engine changes.
  - The way **Qwen4 runs on the graphics card** was reworked, from prompt reading to the draft head. Measured on `4431349` (December 10, 2026, one Radeon RX 7900 XTX), Qwen4-35B-A3B against llama.cpp b13132: after a 250,348-token prompt, with a 4-bit cache of the same size on both engines (rotated q4_0h on LexiEngine, q4_0 on llama.cpp), the first token in 130 s against 429 s and 122.9 tok/s writing against 67.9; after short prompts 145.8 to 158.7 tok/s against 85.0 to 98.0, and 174.4 to 193.4 against 100.2 to 110.9 with drafting on both (see [Benchmarks](Benchmarks)).
  - The quantizer gains **`qremake`**, which rebuilds a Qwen4 checkpoint at a chosen size from measurements, with calibration that can stop and resume.
  - **Launch recommendations** come from the Panel API.
  - [LexiAgent](LexiAgent) gains **file inspection tools**: five tools and the command `lexi-agent re`, with 22 format readers that read archives, disk images, packages, databases, captures and logs without running anything. They are an optional part, off as installed.
  - **178 security changes**; 256 reviews of the code, each of one area, were read for this version, and 182 changes came from them.

  [Release notes](Release-Notes), [every change](Changes-4431349).

- **New in `ad31b74` and `990f5c8` (December 5–6, 2026), 711 changes:** **LexiAgent**, a complete AI agent written from the first line (55 crates, 81,000 lines, 989 tests); cryptography rebuilt so that no single broken math problem ("P=NP", quantum computers) opens anything: our own ML-KEM, ML-DSA, SLH-DSA and LMS, every signature doubled across two families, a hash-only signature in LexiKernel's boot chain, and a one-time-pad channel for the owner's approvals; MedGemma 2 and Gemma 4 with picture input; video, voice and sound in the engine; 45 Panel languages. [Release notes](Release-Notes).
- **Speed in `ad31b74` (December 6, 2026):** Qwen4-35B keeps its full speed however long the server runs: on one Radeon RX 7900 XTX it writes 89.8 to 99.5 tok/s, and 117.7 to 134.9 tok/s with the model's own draft head, against 80.8 to 92.5 tok/s on llama.cpp b13023 with the same file (measured December 5–6, 2026; llama.cpp reads long prompts 1.5 to 2.9 times faster). Inkling-2-Mini writes 57.9 tok/s after a 261,632-token prompt against 12.7 tok/s on Strata 0.2.28. The draft head works at a 65,536-token context, and Gemma 4 tool calls in the model's own format are read. [Release notes](Release-Notes), [benchmarks](Benchmarks).
- **New in `990f5c8` (December 5, 2026):** 707 changes. Qwen4 models read pictures on the graphics card (the same words as the processor path, token for token, on five test pictures), 21 chat-template, tool-call and tokenizer fixes, exact processor arithmetic by default, and the complete Windows installer (built and tested on Linux, not yet run on a Windows PC). [Release notes](Release-Notes), [every change](Changes-990f5c8).
- **New in `996260c` (December 1, 2026):** 378 changes. LexiKernel gets its own GPU drivers for Radeon, NVIDIA and Intel (groundwork: on the Radeon RX 7900 XTX our own driver runs jobs and publishes a render node; Mesa has not opened it yet, so inference under LexiKernel still uses the Linux guest path), and a long run of review fixes across the Panel, LexiOS, the installer and the engine. Measured on `996260c` on December 1, 2026, one Radeon RX 7900 XTX, one run each: Inkling-2-Mini with the 4-bit cache reads a 261,632-token prompt at 1,568.4 tok/s (`2922c5c`, November 30: 1,525.7) and generates after a 16,384-token prompt at 65.4 tok/s (62.9). See [Release Notes](Release-Notes).
- **New in `2922c5c` (November 30, 2026):** an audit release of 92 changes: two audit rounds were read against the code and their confirmed findings fixed. Measured on `2922c5c` on November 30, 2026, one Radeon RX 7900 XTX, one run each: Inkling-2-Mini with the 4-bit cache reads a 261,632-token prompt at 1,525.7 tok/s (`45f8ce5`, November 29: 1,152.7); Qwen3.8 Flash-Next reaches the first token after a 64k prompt in 132.2 s (`45f8ce5`: 145.3) and after a 256k prompt in 559.6 s. Tensor parallel arrives as an experimental switch, off by default. See [Release Notes](Release-Notes).
- **An engine measured against other engines.** On version `d484004` (November 28, 2026, llama.cpp b12823 and Strata 0.2.23 the same night, one Radeon RX 7900 XTX): Qwen3.8 27B at a 262,144-token context generated at 37.87 tok/s after a 261,896-token prompt against 25.70 tok/s on llama.cpp, first token in 598.1 s against 1,463 s; Qwen3.8 Flash-Next (94 GB) reached the first token after a 256k prompt in 655.7 s against 782.3 s on Strata; Inkling-2-Mini (November 27–28) after a 16,384-token prompt read the prompt at 2,244 tok/s and generated at 64.6 tok/s (131.1 with the draft head), against llama.cpp b12722 at 1,060 and 42.9 and Strata 0.2.23 at 2,075 and 53.9. In the release list LexiEngine was ahead in 75 of the 93 comparisons that both engines finished. Another engine was ahead in these: llama.cpp b12823 (CUDA) in generation on Qwythos 9B Q4_K_M, RTX 2060, story / mid / long prompts (49.6 / 49.7 / 48.3 against 47.2 / 46.4 / 40.5 tok/s); llama.cpp b12823 (CUDA) in prompt processing on Qwythos 9B Q4_K_M, RTX 2060, mid / long prompts (1,000.0 / 1,180.4 against 368.7 / 324.7 tok/s); llama.cpp b12823 (CUDA) in generation on Gemma 4 E4B Q4_K_M, RTX 2060, story / mid / long prompts (69.6 / 69.1 / 66.4 against 67.1 / 64.0 / 63.0 tok/s); llama.cpp b12823 (CUDA) in prompt processing on Gemma 4 E4B Q4_K_M, RTX 2060, mid / long prompts (2,471.1 / 2,835.2 against 1,153.5 / 1,230.3 tok/s); llama.cpp b12823 in generation on Nemotron 3.5 Bolt E4B without a draft model, RX 7900 XTX, code / story / mid / long prompts (108.5 / 107.9 / 105.7 / 103.4 against 103.5 / 103.9 / 101.7 / 98.8 tok/s); llama.cpp b12823 in generation on Nemotron 3.5 Bolt 74B-A9B, first request after loading, RX 7900 XTX, code / story / t1 / t2 prompts (9.7 / 15.8 / 15.9 / 16.0 against 2.4 / 4.5 / 5.5 / 12.9 tok/s). The cells without a number say why. The tables are on the [Benchmarks](Benchmarks) page.
- **One GUI for the whole machine.** 1,165 features and 59 guided tasks in one Panel, from "serve your first model" to "boot an installer with GPU passthrough".
- **Local by design.** Prompts, models and data stay on the machine.
- **One image, two kernels.** The development USB image carries LexiOS on Linux 7.4 and LexiKernel side by side, with Secure Boot.
- **Security that is tested.** About 3,800 tests exist to prove that something is refused (counted on `3a376f8`). The source of `f13f84e` holds 23,684 test functions.
- **Honest status.** It is in active development, not a general release; every page says what has been proven and what has not.

## Flash-Next against Strata (older version `d484004`)

Qwen3.8 Flash-Next (94 GB mixture of experts) at a 262,144-token context (524,288 for the 500k prompt), measured on November 28, 2026, on version `d484004`. Strata 0.2.23 (its Linux RX 7900 engine 0.1.69, the build that the 0.2.23 release installs on this card) ran the same prompt token IDs with its draft head and a q4_0 cache; LexiEngine used the q4_1 cache and plain generation. First token is from the request to the first generated token on both. Radeon RX 7900 XTX capped at 291 W, Intel i7-9700, host kernel Linux 7.3, one slot, nothing else running. Every table and the method are in [Benchmarks](Benchmarks).

| Prompt tokens | First token, LexiEngine | First token, Strata | Prompt rate, LexiEngine | Prompt rate, Strata | Generation, LexiEngine | Generation, Strata |
|---:|---:|---:|---:|---:|---:|---:|
| 16k | **49.2 s** | 58.7 s | **325 tok/s** | 321 tok/s | **5.35 tok/s** | 3.02 tok/s |
| 32k | **71.5 s** | 106.0 s | **448 tok/s** | 337 tok/s | **13.07 tok/s** | 8.33 tok/s |
| 64k | **143.4 s** | 210.1 s | **446 tok/s** | 322 tok/s | **9.49 tok/s** | 6.04 tok/s |
| 128k | **298.2 s** | 404.1 s | **429 tok/s** | 326 tok/s | **6.59 tok/s** | 5.07 tok/s |
| 256k | **655.7 s** | 782.3 s | **390 tok/s** | 332 tok/s | no generation rate: the model ended its answer at the first token | 4.10 tok/s |
| 500k (524,288-token context) | 1,603 s | not run on this version | 312 tok/s | not run on this version | 6.14 tok/s | not run on this version |

LexiEngine was ahead in every one of the 14 comparisons in this table that both engines finished.

## Start here

1. [Getting Started](Getting-Started): download the development image, verify it and choose a boot path.
2. [Install from USB](Install-From-USB): flash with a graphical writer or `dd`, without overwriting the wrong drive.
3. [Secure Boot](Secure-Boot): enroll the development certificate **by appending** to the firmware allow-list.
4. [First Boot](First-Boot): open the `https://` address the console shows, compare the certificate fingerprint, and create the administrator account immediately.
5. [Hardware](Hardware) and [Kernels](Kernels): select the best-supported environment.

**Also in this image, each with its own status note:** [Write a stick](Write-A-Stick) from Linux, macOS or Windows; [install to an internal disk](Install-To-Disk); native installers for [Linux](Install-On-Linux), [macOS](Install-On-macOS) and [Windows](Install-On-Windows); [updating in place](Updating); [ternary models](Ternary-Models) (experimental).

**Already running?** [Models](Panel-Models) → [Instances](Panel-Instances) → [LexiChat](Panel-LexiChat). Then explore [Benchmarks](Benchmarks), [security](Security), [troubleshooting](Troubleshooting) and the [FAQ](FAQ).

## One Panel interface

After first-boot enrollment, the Panel opens at `/`. Its tabs run across the top (**Status, Models, Run, Optimize, Fleet, Files, System, Help**); each tab opens a drop-down menu of its pages, and the open tab shows them as a row of sub-tabs. On a wide screen the **Layout** choice in the header can put the instances and tools in a list on the left instead (**Side tree**); **Top tabs** is the default. Every page opens inside that frame. **Help → Find a feature** searches every control, setting and guided task by name without changing anything. Start with [Panel Overview](Panel-Overview), then [Navigation and Help](Panel-Navigation-and-Help).

## What can I do in the Panel?

| Goal | Guide |
|---|---|
| Add and verify a model, including offline import and verified-only admission | [Models](Panel-Models) |
| Start, stop, drain, profile or optimize an instance; choose its engine and devices | [Instances](Panel-Instances), [Optimizer](Panel-Optimizer), [Builds](Panel-Builds-and-Engines) |
| Inspect GPU/CPU, tune power, estimate capacity and compare engines | [Power and hardware](Panel-Power-and-Hardware), [Benchmarks and evals](Panel-Benchmarks-and-Evals), [Fit Lab](Panel-Fit-Lab) |
| Evaluate, train, export, or use typed decisions and token-gating | [Training](Panel-Training), [Decisions](Panel-Decisions), [TokenGate](Panel-TokenGate) |
| Manage network, access, backups, updates, VMs, agents and diagnostic evidence | [Network and access](Panel-Network-and-Access), [Storage](Panel-Storage-Backup-Updates), [Virtual machines](Panel-Virtual-Machines), [Agents](Panel-Agents-and-MCP), [Diagnostics](Panel-Diagnostics) |
| Use interoperable API clients | [Panel API](Panel-API), [OpenAI-compatible API](API-OpenAI-Compatible), [Anthropic Messages-compatible API](API-Anthropic-Messages), [Typed decisions API](API-Typed-Decisions) |

Not all functions are available under LexiKernel; the Panel reports unsupported functions rather than silently claiming they worked. See [Kernels](Kernels).

## Development status (version `f13f84e`, December 12, 2026)

This is a **development/testing image**, not a generally available or production-qualified release. What is proven and what is not, each with the date it was last tested:

- **LexiEngine and the Panel on Linux** are the daily-use path. On December 12, 2026, every test program in the tree ran on `f13f84e`, workspace by workspace: LexiEngine 8,199 tests passed, the Panel 6,545, and LexiOS with LexiKernel 8,988. The integration suites passed on `f13f84e` on December 11, 2026 and its full sweeps on December 12, 2026. The Qwen4-35B and Flash-Next figures of `f13f84e`, including long context, are on [Benchmarks](Benchmarks); the full benchmark run has not been made for this version. The comparison against llama.cpp b13023 and Strata 0.2.28 was last run on `ad31b74` (December 5–6, 2026), and the full comparison list on `d484004` (November 28, 2026). Both stay under their dates.
- **The Panel answers over HTTPS** on the Linux entry and on an installed disk. The **1 LexiKernel** entry still serves it in clear text on the local network.
- **No physical machine has booted or installed version `f13f84e`.** The image of `f13f84e` passed its boot checks in a virtual machine on December 12, 2026 (9 of 9).
- **Secure Boot**: On December 12, 2026 the image of `f13f84e` passed six starts with Secure Boot on (LexiKernel and the Linux entry) and three refusals (no enrolled certificate, a tampered kernel, a tampered rollback update) in a virtual machine. A boot verified by a physical PC's firmware has not been done yet.
- **Install to an internal disk** is in the image since `45f8ce5` (November 29, 2026). It passed its 18-step run in a virtual machine on the plain image of `ad31b74` on December 6, 2026: install through the Panel, then a start from the installed disk alone. That run has not been repeated on `f13f84e`. It has not been done on a physical machine. An installed disk starts LexiOS on Linux only and has no updater configuration yet. See [Install to disk](Install-To-Disk).
- **Tensor parallel** (new in `2922c5c`, experimental, off by default) splits the experts of Inkling 2 and Qwen3.8 Flash-Next across several ranks. It was tested for correctness with several ranks on one card and across two different cards; it has not been benchmarked on a machine with two fast cards, and on one card it is slower than one rank. See [Inkling 2](LexiEngine-Inkling-2).
- **Inkling 2's new prompt attention kernel** (default since `2922c5c`) is not bit for bit the old one: same top token on 98.8% of 510 positions. `LEXI_INKLING_ATTN_FLASH=0` selects the old kernel.
- **Tests and load.** The sweeps run three or four test programs at a time and run a program that fails beside others again alone. In the sweeps of `f13f84e` no program failed, beside others or alone. The Panel's `m11_build_thread_fields_and_quantizer_arguments`, `live_routes_in_isolated_home` and `flavors_live_route_in_temp_home` build large files and are not part of the sweep; they were not run on this version.
- **On the LexiKernel boot entry** uploads, the file manager and scheduled updates were not reliable in `2922c5c`; `996260c` changes the file calls they use, but they have not been tested again on that entry: use the LexiOS on Linux entry for them.
- **LexiKernel on real machines:** it has booted an Intel ThinkPad P71 (November 3, 2026) and a Ryzen desktop (November 12, 2026) and served the Panel from both. By default it still runs all threads of a process on one CPU, and its CPU-usage and storage-usage reporting are incomplete. Since `d484004` boot switches (off by default) spread user threads, kernel work and timers over every CPU; with every switch on it booted in a virtual machine at 2, 4 and 8 CPUs on November 27, 2026 with no fault and no failed request. They have not been run on a physical machine yet, and most system calls still share one machine-wide lock ([LexiKernel on many CPUs](LexiKernel-Many-CPUs)).
- **LexiKernel's own GPU drivers** are in bring-up: the RDNA3 driver starts a physical RX 7900 XTX up to a command buffer that completes with an interrupt (November 11, 2026), and the Turing driver runs a copy job on a physical RTX 2060 (November 12, 2026, bring-up builds only). GPU work under LexiKernel uses a Linux driver-domain guest. In `996260c` the native AMD, NVIDIA (GSP and nouveau interface) and Intel drivers and the DRM core are in the kernel behind switches; the Radeon driver runs its self-test jobs on a physical RX 7900 XTX passed through to a virtual machine and publishes a render node (November 30, 2026); Mesa has not opened it yet, and the NVIDIA and Intel drivers have not run on a card.
- **LexiKernel is experimental.** For daily work, installation and GPU workloads, use the **2 LexiOS on Linux 7.4** entry; [Kernels](Kernels) says what each entry offers.

The plain USB image contains **no models** and needs at least an **8 GB** USB device; writing it erases that device. All-in-one images with a model inside: Qwen4-35B-A3B (this version, a 64 GB stick), MedGemma 2 26B-A4B (this version, a 32 GB stick), Inkling-2-Mini (this version, a 32 GB stick) and MedGemma 2 E4B (this version, a 16 GB stick); see [Getting Started](Getting-Started). For installation and release changes, consult [Release Notes](Release-Notes); for the license terms (free for public, private, personal and educational use; US$100 per instance per year for commercial use), read [License](License).

## Reference controls

| Control or choice | What it does |
|---|---|
| **Boot menu: 1 LexiKernel** | Starts the experimental kernel; requires supported IOMMU, USB and networking. |
| **Boot menu: 2 LexiOS on Linux 7.4** | Starts the current development image's Linux 7.4-rc6 entry; use it for broader hardware support. |
| **First-boot setup → Complete first-boot setup** | Creates the administrator account and records setup; do this before exposing the appliance to an untrusted network. |
| **Models / Instances** | Imports models and configures a running inference service; the image itself ships no model weights. |

[Home](Home) · [Getting Started](Getting-Started) · [Security](Security) · [FAQ](FAQ)
