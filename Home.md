# LexiSuite: a complete local AI platform, in Rust, from the kernel up

**Current version: `14d173b`, November 14, 2026.** The USB image, these pages, the README and [lexipanel.com](https://lexipanel.com/) all describe this one version.

**LexiSuite is everything needed to run AI models on hardware you own, built as one system:** an operating system that boots into a control panel, an inference engine that runs the models on your GPU, a kernel designed around inference, and the Panel that operates all of it. It boots from one USB image and nothing in it depends on a cloud service.

It is not a front end for someone else's engine and not a wrapper around llama.cpp. The engine, its GPU kernels and the Panel are original Rust code, 1.93 million lines in one codebase, developed daily by its author as their own primary AI platform.

| Component | What it does |
|---|---|
| **LexiEngine** | Runs GGUF models on Vulkan (AMD, Intel, NVIDIA), CUDA and CPU, behind OpenAI-compatible and Anthropic Messages-compatible APIs |
| **LexiPanel** | One browser GUI for models, instances, chat, benchmarks, tuning, training, users, storage, fleets and virtual machines |
| **LexiOS** | Bootable appliance OS: startup, network, firewall, disk growth, recovery and signed updates |
| **LexiKernel** | A Rust kernel with a Linux application interface, built around inference; the second boot choice on the same stick |

## Why nothing else is like it

Local AI is usually assembled from separate projects: a Linux distribution, an inference server, a chat front end, a hypervisor, quantization and training scripts, monitoring. LexiSuite is all of those layers as one product, written to one set of rules and tested together.

- **An engine measured against llama.cpp on every change.** On a Radeon RX 7900 XTX against llama.cpp 1.0.0: a 27B Qwen model at a 262,144-token context generated 17% to 25% faster and read prompts 26% to 37% faster up to 33,000 tokens, and LexiEngine answered 134,000-token and 262,000-token prompts where llama.cpp 1.0.0 returned nothing (November 13, 2026). A 32-turn agentic coding session on the same model took 193 s against 305 s. A 9B Qwen-family model at a 524,288-token context was ahead at every depth, 44% in generation at 253,000 tokens. New on November 14: Gemma 4 prompts are read about twice as fast as before, Gemma 4 31B is supported, and at a 210,176-token context the 31B's prompts are read 23% faster than llama.cpp 1.0.0. Full tables, and the cases where llama.cpp 1.0.0 is ahead (generation on Gemma 4 31B, its deepest prompts, and the RTX 2060), are on [Benchmarks](Benchmarks).
- **One GUI for the whole machine.** 1,162 features and 58 guided tasks in one Panel, from "serve your first model" to "boot an installer with GPU passthrough".
- **Local by design.** Prompts, models and data stay on the machine.
- **One image, two kernels.** The development USB image carries LexiOS on Linux 7.4 and LexiKernel side by side, with Secure Boot.
- **Security that is tested.** About 4,600 of the 15,607 tests exist to prove that something is refused.
- **Honest status.** It is in active development, not a general release; every page says what has been proven and what has not.

## Start here

1. [Getting Started](Getting-Started): download the development image, verify it and choose a boot path.
2. [Install from USB](Install-From-USB): flash with a graphical writer or `dd`, without overwriting the wrong drive.
3. [Secure Boot](Secure-Boot): enroll the development certificate **by appending** to the firmware allow-list.
4. [First Boot](First-Boot): locate the Panel and create the administrator account immediately.
5. [Hardware](Hardware) and [Kernels](Kernels): select the best-supported environment.

**New on 11/11/2026, each with its own status note:** [Write a stick](Write-A-Stick) from Linux, macOS or Windows; [install to an internal disk](Install-To-Disk); native installers for [Linux](Install-On-Linux), [macOS](Install-On-macOS) and [Windows](Install-On-Windows); [updating in place](Updating); [ternary models](Ternary-Models) (experimental).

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

## Development status — November 10, 2026

This is a **development/testing image**, not a generally available or production-qualified release. Secure Boot was qualified in a virtual machine, **not yet on a physical Secure Boot PC**. LexiKernel has booted a real Intel laptop and served the Panel, and its own RDNA3 driver now starts a physical RX 7900 XTX up to a command buffer with an interrupt-delivered fence, but runs no shader yet; GPU operation there relies on a Linux driver-domain guest. CPU and storage-usage reporting on LexiKernel remain incomplete. One of five recent LexiKernel browser boots froze after its console appeared.

The USB image contains **no models**. It needs at least an **8 GB** USB device; writing it erases that device. For installation and release changes, consult [Release Notes](Release-Notes); for the announced terms and an important difference between the published summary and repository licence, read [Licence](Licence).

## Reference controls

| Control or choice | What it does |
|---|---|
| **Boot menu: 1 LexiKernel** | Starts the experimental kernel; requires supported IOMMU, USB and networking. |
| **Boot menu: 2 LexiOS on Linux 7.4** | Starts the current development image's Linux 7.4-rc2 entry; use it for broader hardware support. |
| **First-boot setup → Complete first-boot setup** | Creates the administrator account and records setup; do this before exposing the appliance to an untrusted network. |
| **Models / Instances** | Imports models and configures a running inference service; the image itself ships no model weights. |

[Home](Home) · [Getting Started](Getting-Started) · [Security](Security) · [FAQ](FAQ)
