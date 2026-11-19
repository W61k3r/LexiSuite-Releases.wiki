# LexiSuite: a complete local AI platform, in Rust, from the kernel up

**Current version: `0a5222f`, November 18, 2026.** The USB image, these pages, the README and [lexipanel.com](https://lexipanel.com/) all describe this one version.

**LexiSuite is everything needed to run AI models on hardware you own, built as one system:** an operating system that boots into a control panel, an inference engine that runs the models on your GPU, a kernel designed around inference, and the Panel that operates all of it. It boots from one USB image and nothing in it depends on a cloud service.

It is not a front end for someone else's engine and not a wrapper around llama.cpp. The engine, its GPU kernels and the Panel are original Rust code, 1.95 million lines in one codebase, developed daily by its author as their own primary AI platform.

**It also runs the engines and front ends you already use.** From the same GUI the Panel downloads, builds, starts, benchmarks and tunes llama.cpp, vLLM, Camelid, audio.cpp, stable-diffusion.cpp and ComfyUI next to LexiEngine, checks an instance for Hermes agents, gives Open WebUI and other chat front ends one gateway address for every running instance, and attaches to Ollama, LM Studio, KoboldCpp and any OpenAI-compatible server. See [Builds and engines](Panel-Builds-and-Engines) and [Compatible endpoints](Reference-Compatible-Endpoints). What comes from outside the project is listed in [Third-party credits](Third-Party-Credits).

| Component | What it does |
|---|---|
| **LexiEngine** | Runs GGUF models on Vulkan (AMD, Intel, NVIDIA), CUDA and CPU, behind OpenAI-compatible and Anthropic Messages-compatible APIs |
| **LexiPanel** | One browser GUI for models, instances, chat, benchmarks, tuning, training, users, storage, fleets and virtual machines |
| **LexiOS** | Bootable appliance OS: startup, network, firewall, disk growth, recovery and signed updates |
| **LexiKernel** | A Rust kernel with a Linux application interface, built around inference; the second boot choice on the same stick |

## Why nothing else is like it

Local AI is usually assembled from separate projects: a Linux distribution, an inference server, a chat front end, a hypervisor, quantization and training scripts, monitoring. LexiSuite is all of those layers as one product, written to one set of rules and tested together.

- **An engine measured against other engines on every change.** On a Radeon RX 7900 XTX against llama.cpp 1.0.0, both measured on November 16, 2026: a 27B Qwen model at a 262,144-token context generated 19% to 26% faster and read prompts 26% to 36% faster up to 33,000 tokens, and LexiEngine answered 134,000- and 262,000-token prompts where llama.cpp 1.0.0 returned nothing. A 9B model at a 524,288-token context was 18% to 45% faster in generation. Gemma 4 31B and E4B generate 4% to 16% faster at default settings. On Qwen3.8 Flash-Next, a 94 GB mixture-of-experts model served from one 24 GB card, it reaches the first token of a 16,000- to 256,000-token prompt in 11% to 40% less time than Strata on the same card. llama.cpp 1.0.0 is ahead on the RTX 2060. The tables are on the [Benchmarks](Benchmarks) page.
- **One GUI for the whole machine.** 1,162 features and 58 guided tasks in one Panel, from "serve your first model" to "boot an installer with GPU passthrough".
- **Local by design.** Prompts, models and data stay on the machine.
- **One image, two kernels.** The development USB image carries LexiOS on Linux 7.4 and LexiKernel side by side, with Secure Boot.
- **Security that is tested.** About 4,600 of the 15,607 tests exist to prove that something is refused.
- **Honest status.** It is in active development, not a general release; every page says what has been proven and what has not.

## Flash-Next against Strata

Qwen3.8 Flash-Next (94 GB mixture of experts) on one Radeon RX 7900 XTX, 262,144-token context, 4-bit K/V cache, measured 11/16/2026 on version `ae24156`. Strata 0.2.13 ran the same token ids on the same card and files with its recommended settings. First token is from the request to the first generated token on both. At 255,999 tokens the generation figure for LexiEngine is 3.76 tok/s from its runner, where Strata is ahead. Every table and the method are in [Benchmarks](Benchmarks).

| Prompt tokens | First token, LexiEngine | First token, Strata | Prompt rate, LexiEngine | Prompt rate, Strata (its own figure) | Generation, LexiEngine | Generation, Strata |
|---:|---:|---:|---:|---:|---:|---:|
| 15,998 | **39.3 s** | 65.4 s | **407 tok/s** | 245 tok/s (286) | **4.68 tok/s** | 2.43 tok/s |
| 31,997 | **74.2 s** | 111.8 s | **431 tok/s** | 286 tok/s (313) | **11.36 tok/s** | 5.75 tok/s |
| 63,988 | **151.2 s** | 215.4 s | **423 tok/s** | 297 tok/s (311) | **3.03 tok/s** | 2.96 tok/s |
| 127,988 | **322.2 s** | 409.9 s | **397 tok/s** | 312 tok/s (320) | **5.26 tok/s** | 3.06 tok/s |
| 255,999 | **711.7 s** | 804.1 s | **360 tok/s** | 318 tok/s (322) | 3.76 tok/s (runner) | **4.30 tok/s** |

## Start here

1. [Getting Started](Getting-Started): download the development image, verify it and choose a boot path.
2. [Install from USB](Install-From-USB): flash with a graphical writer or `dd`, without overwriting the wrong drive.
3. [Secure Boot](Secure-Boot): enroll the development certificate **by appending** to the firmware allow-list.
4. [First Boot](First-Boot): locate the Panel and create the administrator account immediately.
5. [Hardware](Hardware) and [Kernels](Kernels): select the best-supported environment.

**Also in this image, each with its own status note:** [Write a stick](Write-A-Stick) from Linux, macOS or Windows; [install to an internal disk](Install-To-Disk); native installers for [Linux](Install-On-Linux), [macOS](Install-On-macOS) and [Windows](Install-On-Windows); [updating in place](Updating); [ternary models](Ternary-Models) (experimental).

**Already running?** [Models](Panel-Models) → [Instances](Panel-Instances) → [LexiChat](Panel-LexiChat). Then explore [Benchmarks](Benchmarks), [security](Security), [troubleshooting](Troubleshooting) and the [FAQ](FAQ).

## One Panel interface

After first-boot enrollment, the Panel opens at `/`. Its tabs run across the top (**Status, Models, Run, Optimize, Fleet, Files, System, Help**); each tab opens a drop-down menu of its pages, and the open tab shows them as a row of sub-tabs. Every page opens inside that frame. **Help → Find a feature** searches every control, setting and guided task by name without changing anything. Start with [Panel Overview](Panel-Overview), then [Navigation and Help](Panel-Navigation-and-Help).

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

## Development status (version `0a5222f`)

This is a **development/testing image**, not a generally available or production-qualified release. What is proven and what is not, each with the date it was last tested:

- **LexiEngine and the Panel on Linux** are the daily-use path: every version passes the full test gate, and the engine is measured against llama.cpp 1.0.0 on the Radeon RX 7900 XTX and the GeForce RTX 2060 (last full run November 16, 2026; see [Benchmarks](Benchmarks)).
- **Secure Boot** was qualified in a virtual machine. A boot verified by a physical PC's firmware has not been done yet.
- **LexiKernel on real machines:** it has booted an Intel ThinkPad P71 (November 3, 2026) and a Ryzen desktop (November 12, 2026) and served the Panel from both. It still runs all threads of a process on one CPU, and its CPU-usage and storage-usage reporting are incomplete.
- **LexiKernel's own GPU drivers** are in bring-up: the RDNA3 driver starts a physical RX 7900 XTX up to a command buffer that completes with an interrupt (November 11, 2026), and the Turing driver runs a copy job on a physical RTX 2060 (November 12, 2026, bring-up builds only). Neither runs a shader yet; GPU work under LexiKernel uses a Linux driver-domain guest.
- **Known fault:** in the last recorded series (November 7, 2026) one of five LexiKernel browser boots froze after its console appeared. It has not been re-tested since, and the cause is not known.

The USB image contains **no models**. It needs at least an **8 GB** USB device; writing it erases that device. For installation and release changes, consult [Release Notes](Release-Notes); for the announced terms and an important difference between the published summary and repository licence, read [Licence](Licence).

## Reference controls

| Control or choice | What it does |
|---|---|
| **Boot menu: 1 LexiKernel** | Starts the experimental kernel; requires supported IOMMU, USB and networking. |
| **Boot menu: 2 LexiOS on Linux 7.4** | Starts the current development image's Linux 7.4-rc3 entry; use it for broader hardware support. |
| **First-boot setup → Complete first-boot setup** | Creates the administrator account and records setup; do this before exposing the appliance to an untrusted network. |
| **Models / Instances** | Imports models and configures a running inference service; the image itself ships no model weights. |

[Home](Home) · [Getting Started](Getting-Started) · [Security](Security) · [FAQ](FAQ)
