# LexiSuite: a complete local AI platform, in Rust, from the kernel up

**Current version: `d484004`, November 27, 2026.** The USB image, these pages, the README and the site describe this version. These pages, the README and [lexipanel.com](https://lexipanel.com/) share the November 18–19 benchmark results and the Inkling-2-Mini results of November 27–28, 2026.

**LexiSuite is everything needed to run AI models on hardware you own, built as one system:** an operating system that boots into a control panel, an inference engine that runs the models on your GPU, a kernel designed around inference, and the Panel that operates all of it. It boots from one USB image and nothing in it depends on a cloud service.

It is not a front end for someone else's engine and not a wrapper around llama.cpp. The engine, its GPU kernels and the Panel are original Rust code, 2.06 million lines in one codebase, developed daily by its author as their own primary AI platform.

**It also runs the engines and front ends you already use.** From the same GUI the Panel downloads, builds, starts, benchmarks and tunes llama.cpp, vLLM, Camelid, audio.cpp, stable-diffusion.cpp and ComfyUI next to LexiEngine, checks an instance for Hermes agents, gives Open WebUI and other chat front ends one gateway address for every running instance, and attaches to Ollama, LM Studio, KoboldCpp and any OpenAI-compatible server. See [Builds and engines](Panel-Builds-and-Engines) and [Compatible endpoints](Reference-Compatible-Endpoints). What comes from outside the project is listed in [Third-party credits](Third-Party-Credits).

| Component | What it does |
|---|---|
| **LexiEngine** | Runs GGUF models on Vulkan (AMD, Intel, NVIDIA), CUDA and CPU, behind OpenAI-compatible and Anthropic Messages-compatible APIs |
| **LexiPanel** | One browser GUI for models, instances, chat, benchmarks, tuning, training, users, storage, fleets and virtual machines |
| **LexiOS** | Bootable appliance OS: startup, network, firewall, disk growth, recovery and signed updates |
| **LexiKernel** | A Rust kernel with a Linux application interface, built around inference; the second boot choice on the same stick |

## Why nothing else is like it

Local AI is usually assembled from separate projects: a Linux distribution, an inference server, a chat front end, a hypervisor, quantization and training scripts, monitoring. LexiSuite is all of those layers as one product, written to one set of rules and tested together.

- **An engine measured against other engines.** On version `d484004` (November 27–28, 2026) Inkling-2-Mini after a 16,384-token prompt: LexiEngine reads the prompt at 2,244 tok/s and generates at 64.6 tok/s (131.1 with the draft head); llama.cpp b12722 1,060 and 42.9; Strata 0.2.23 2,075 and 53.9. The comparisons that follow are of version `0a5222f` and have not been repeated on `d484004`. On November 18–19, 2026, LexiEngine generated faster than llama.cpp b12531 and reached the first token sooner at every shared depth on Qwen3.8 27B at a 262,144-token context. Qwythos 9B at a 524,288-token context and Gemma 4 31B and E4B at default settings also generated faster on the Radeon RX 7900 XTX. On Qwen3.8 Flash-Next, LexiEngine reached the first token sooner than Strata 0.2.16 from 16k through 256k and generated faster from 16k through 128k. On Inkling-2-Mini (November 27–28, 2026, against llama.cpp b12722 and Strata 0.2.23 the same day, one RX 7900 XTX): after a 16,384-token prompt LexiEngine processed the prompt at 2,244 tok/s and generated at 64.6 (131.1 with the model's draft head), llama.cpp 1,060 and 42.9, Strata 2,075 and 53.9; at a 524,288-token context LexiEngine processed 523,264 tokens at 766 tok/s and then generated at 39.5 (46.8 with the draft head). LexiEngine is ahead in every one of the 13 comparisons both engines finished, at every prompt length measured. llama.cpp leads on the RTX 2060 (CUDA) in generation and prompt processing and on the Nemotron E4B without a draft model on the XTX; on Maxwell-V1-Flash a third-party llama.cpp port that replaces the model's attention is faster than LexiEngine without drafts. The tables are on the [Benchmarks](Benchmarks) page.
- **One GUI for the whole machine.** 1,165 features and 59 guided tasks in one Panel, from "serve your first model" to "boot an installer with GPU passthrough".
- **Local by design.** Prompts, models and data stay on the machine.
- **One image, two kernels.** The development USB image carries LexiOS on Linux 7.4 and LexiKernel side by side, with Secure Boot.
- **Security that is tested.** About 3,800 tests (counted on `3a376f8`; 17,806 tests in all on `d484004`) exist to prove that something is refused.
- **Honest status.** It is in active development, not a general release; every page says what has been proven and what has not.

## Flash-Next against Strata

Qwen3.8 Flash-Next (94 GB mixture of experts) at a 262,144-token context with a q4_1 K/V cache, measured November 18–19, 2026, on version `0a5222f`. Strata 0.2.16 ran the same prompt token IDs. First token is from the request to the first generated token on both. Radeon RX 7900 XTX capped at 291 W, Intel i7-9700, host kernel Linux 7.3, one slot, nothing else running. Every table and the method are in [Benchmarks](Benchmarks).

| Prompt tokens | First token, LexiEngine | First token, Strata | Prompt rate, LexiEngine | Prompt rate, Strata | Generation, LexiEngine | Generation, Strata |
|---:|---:|---:|---:|---:|---:|---:|
| 16k | **41.9 s** | 66.7 s | **382 tok/s** | 281 tok/s | **3.82 tok/s** | 2.75 tok/s |
| 32k | **73.7 s** | 127.4 s | **434 tok/s** | 272 tok/s | **11.30 tok/s** | 4.54 tok/s |
| 64k | **149.6 s** | 226.8 s | **428 tok/s** | 298 tok/s | **7.72 tok/s** | 4.26 tok/s |
| 128k | **314.6 s** | 414.9 s | **407 tok/s** | 316 tok/s | **5.22 tok/s** | 4.25 tok/s |
| 256k | **710 s** | 848 s | **360 tok/s** | 306 tok/s | No generation (ended immediately) | 7.14 tok/s |

LexiEngine reached the first token sooner and processed prompts faster at every shared depth. It also generated faster from 16k through 128k, with rates varying by prompt. At 256k, Strata generated at 7.14 tok/s. LexiEngine's model ended its answer immediately, so there is no generation rate to compare.

## Start here

1. [Getting Started](Getting-Started): download the development image, verify it and choose a boot path.
2. [Install from USB](Install-From-USB): flash with a graphical writer or `dd`, without overwriting the wrong drive.
3. [Secure Boot](Secure-Boot): enroll the development certificate **by appending** to the firmware allow-list.
4. [First Boot](First-Boot): locate the Panel and create the administrator account immediately.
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

## Development status (version `d484004`)

This is a **development/testing image**, not a generally available or production-qualified release. What is proven and what is not, each with the date it was last tested:

- **LexiEngine and the Panel on Linux** are the daily-use path: every version passes the full test gate, and the engine is measured against llama.cpp b12531 on the Radeon RX 7900 XTX and the GeForce RTX 2060 (CUDA) (see the November 18–19, 2026 run in [Benchmarks](Benchmarks)). Inkling-2-Mini was measured on this version on the Radeon RX 7900 XTX on November 27–28, 2026, against llama.cpp b12722 and Strata 0.2.23 on the same card the same day, and takes pictures since `8f6f542`; Maxwell-V1-Flash was measured on November 21, 2026.
- **Secure Boot** was qualified in a virtual machine. A boot verified by a physical PC's firmware has not been done yet.
- **LexiKernel on real machines:** it has booted an Intel ThinkPad P71 (November 3, 2026) and a Ryzen desktop (November 12, 2026) and served the Panel from both. By default it still runs all threads of a process on one CPU, and its CPU-usage and storage-usage reporting are incomplete. Since `d484004` boot switches (off by default) spread user threads, kernel work and timers over every CPU; with every switch on it booted in a virtual machine at 2, 4 and 8 CPUs on November 27, 2026 with no fault and no failed request. They have not been run on a physical machine yet, and most system calls still share one machine-wide lock ([LexiKernel on many CPUs](LexiKernel-Many-CPUs)).
- **LexiKernel's own GPU drivers** are in bring-up: the RDNA3 driver starts a physical RX 7900 XTX up to a command buffer that completes with an interrupt (November 11, 2026), and the Turing driver runs a copy job on a physical RTX 2060 (November 12, 2026, bring-up builds only). Neither runs a shader yet; GPU work under LexiKernel uses a Linux driver-domain guest. In `d484004` the native AMD, NVIDIA (GSP and nouveau interface) and Intel Xe drivers and a DRM core are linked into the kernel behind switches; none of them has run on a card yet. (evidence from an older version; not repeated on `d484004`)
- **Open, not re-tested:** in the last recorded series (November 7, 2026) one of five LexiKernel browser boots froze after its console appeared. It has not been re-tested since, and the cause is not known.

The USB image contains **no models**. It needs at least an **8 GB** USB device; writing it erases that device. For installation and release changes, consult [Release Notes](Release-Notes); for the license terms (free for public, private, personal and educational use; US$100 per instance per year for commercial use), read [License](License).

## Reference controls

| Control or choice | What it does |
|---|---|
| **Boot menu: 1 LexiKernel** | Starts the experimental kernel; requires supported IOMMU, USB and networking. |
| **Boot menu: 2 LexiOS on Linux 7.4** | Starts the current development image's Linux 7.4-rc4 entry; use it for broader hardware support. |
| **First-boot setup → Complete first-boot setup** | Creates the administrator account and records setup; do this before exposing the appliance to an untrusted network. |
| **Models / Instances** | Imports models and configures a running inference service; the image itself ships no model weights. |

[Home](Home) · [Getting Started](Getting-Started) · [Security](Security) · [FAQ](FAQ)
