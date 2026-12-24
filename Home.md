# LexiSuite: a complete local AI platform, in Rust, from the kernel up

**Current version: `5b5d65a`, December 24, 2026 (Testing Image 32).** The USB image, the download and the change list are this version; the Qwen4-35B-A3B all-in-one image carries `780bccb`, the other all-in-one images `d85535a`. These pages, the README and [lexipanel.com](https://lexipanel.com/) share the same benchmark results, each labeled with its version and date ([Benchmarks](Benchmarks)). `5b5d65a` gives the same Qwen4 answers as `780bccb` (151 of 151 test answers identical, December 23, 2026) and gives them faster.

**If you used a stick older than `45f8ce5` with Secure Boot on:** Version `5b5d65a` uses the same certificate as every image since `45f8ce5` (November 29, 2026), so a PC that started one of those needs nothing new. Images from `45f8ce5` on are signed with a new development certificate (valid November 29, 2026 to November 29, 2031; the earlier one expired on December 5, 2026). A PC that enrolled the earlier certificate refuses these images with Secure Boot on (tested in a virtual machine, November 29, 2026) until the new certificate is appended to `db` once, by the same steps. See [Secure Boot](Secure-Boot).

**LexiSuite is everything needed to run AI models on hardware you own, built as one system:** an operating system that boots into a control panel, an inference engine that runs the models on your GPU, a kernel designed around inference, and the Panel that operates all of it. It boots from one USB image and nothing in it depends on a cloud service.

**As of December 10, 2026, its author has put 1,000 hours of direct work into this project.** It is not a front end for someone else's engine and not a wrapper around llama.cpp.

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

- **New in `5b5d65a` (December 24, 2026), 921 changes since `780bccb`:**
  - **Faster Qwen4, same answers**: a prompt of 30,105 tokens is read at 2,165 tok/s against 1,616 at a 262,144-token context, and the answer is written at 137 tok/s against 130 (Radeon RX 7900 XTX, December 23, 2026).
  - **Web desktop**: the Panel's pages as windows, with windows of its own for Files, Terminal, Chat, Models, Instances and Updates.
  - **Several agents at once**: `lexi-agent swarm start` and the Swarm page run them on one engine ([LexiAgent](LexiAgent)).
  - **Gemma 4 on cards it nearly fills**: E4B on a 6 GB card, 31B with a 262,144-token context on a 24 GB card.
  - **Plug-ins**, **Hooks and rules**, **Agent launcher**, **Card test** and **Remote screens** pages.
  - **Linux 7.4**, and a third boot entry, LexiKernel (GPU).

  [Release notes](Release-Notes), [every change](Changes-5b5d65a).

- **An engine that keeps its speed as the context grows.** On `d85535a`, Qwen4-35B-A3B on one 24 GB card still writes 116.9 tok/s with its draft head after more than half a million tokens of input, and recalls 10 of 10 planted facts from a 467,827-token prompt ([Benchmarks](Benchmarks)).
- **One GUI for the whole machine.** 1,165 features and 59 guided tasks in one Panel, from "serve your first model" to "boot an installer with GPU passthrough".
- **Local by design.** Prompts, models and data stay on the machine.
- **One image, two kernels.** The development USB image carries LexiOS on Linux 7.4 and LexiKernel side by side, with Secure Boot. A third entry, LexiKernel (GPU), is the one for a Radeon RX 7900 series card.
- **Security that is tested.** About 3,800 tests exist to prove that something is refused (counted on `3a376f8`). The source of `5b5d65a` holds 34,614 test functions.

## Flash-Next against Strata (older version `d484004`)

Qwen3.8 Flash-Next (94 GB mixture of experts) at a 262,144-token context (524,288 for the 500k prompt), measured on November 28, 2026, on version `d484004`. Strata 0.2.23 (its Linux RX 7900 engine 0.1.69, the build that the 0.2.23 release installs on this card) ran the same prompt token IDs with its draft head and a q4_0 cache; LexiEngine used the q4_1 cache and plain generation. First token is from the request to the first generated token on both. Radeon RX 7900 XTX capped at 291 W, Intel i7-9700, one slot, nothing else running. Every table and the method are in [Benchmarks](Benchmarks).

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

**Also in this image, each with its own status note:** [Write a stick](Write-A-Stick) from Linux, macOS or Windows; [install to an internal disk](Install-To-Disk); native installers for [Linux](Install-On-Linux), [macOS](Install-On-macOS) and [Windows](Install-On-Windows); [updating in place](Updating); [ternary models](Ternary-Models).

**Already running?** [Models](Panel-Models) → [Instances](Panel-Instances) → [LexiChat](Panel-LexiChat). Then explore [Benchmarks](Benchmarks), [security](Security), [troubleshooting](Troubleshooting) and the [FAQ](FAQ).

## One Panel interface

After first-boot enrollment, the Panel opens at `/`. Its tabs run across the top (**Status, Chat, Models, Parameters, Workload, Engines, Media, Optimize, Bench, Fit, GPU, Fleet, Files, System, Help**); a tab with several pages opens a drop-down menu of them, and the open tab shows them as a row of sub-tabs. On a wide screen the **Layout** choice in the header can put the instances and tools in a list on the left instead (**Side tree**); **Top tabs** is the default. Every page opens inside that frame. **Help → Find a feature** searches every control, setting and guided task by name without changing anything. Start with [Panel Overview](Panel-Overview), then [Navigation and Help](Panel-Navigation-and-Help).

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

## Reference controls

| Control or choice | What it does |
|---|---|
| **Boot menu: 1 LexiKernel** | Starts the kernel; requires supported IOMMU, USB and networking. |
| **Boot menu: 2 LexiOS on Linux 7.4** | Starts the image's Linux 7.4 entry; use it for broader hardware support. |
| **Boot menu: 3 LexiKernel (GPU)** | Where the menu shows it: the entry for a Radeon RX 7900 series card; without one it runs on the processors. |
| **First-boot setup → Complete first-boot setup** | Creates the administrator account and records setup; do this before exposing the appliance to an untrusted network. |
| **Models / Instances** | Imports models and configures a running inference service; the image itself ships no model weights. |

[Home](Home) · [Getting Started](Getting-Started) · [Security](Security) · [FAQ](FAQ)
