# LexiSuite — your machine, your models, one control panel

**Boot a local inference appliance from USB, open LexiPanel, and put your own models to work.** LexiSuite unites four Rust-first components rather than requiring a separate operating system, service manager, model server and dashboard.

| Component | What it does |
|---|---|
| **LexiOS** | Bootable appliance: startup, network, firewall, disk growth, recovery and updates |
| **LexiKernel** | Experimental Rust kernel with a Linux application interface; an alternative boot choice |
| **LexiEngine** | Local model inference over CPU, Vulkan and CUDA with compatible HTTP interfaces |
| **LexiPanel** | Browser UI for models, instances, chat, benchmarks, access, storage and fleet operations |

## Start here

1. [Getting Started](Getting-Started) — download the development image, verify it and choose a boot path.
2. [Install from USB](Install-From-USB) — flash with a graphical writer or `dd`, without overwriting the wrong drive.
3. [Secure Boot](Secure-Boot) — enroll the development certificate **by appending** to the firmware allow-list.
4. [First Boot](First-Boot) — locate the Panel and create the administrator account immediately.
5. [Hardware](Hardware) and [Kernels](Kernels) — select the best-supported environment.

**Already running?** [Models](Panel-Models) → [Instances](Panel-Instances) → [LexiChat](Panel-LexiChat). Then explore [Benchmarks](Benchmarks), [security](Security), [troubleshooting](Troubleshooting) and the [FAQ](FAQ).

## Why it is different

- **Local control:** prompts and models can remain on the operator's hardware; optional downloads and remote/fleet integrations are separate choices.
- **One image, two kernels:** the development USB includes LexiOS on Linux **7.4-rc1** and LexiKernel. Secure Boot uses an owner development certificate, not a production key.
- **Measured performance, not blanket promises:** on an RX 7900 XTX and a specific 27B configuration, the November 6–7, 2026 benchmark reports LexiEngine ahead by **12–24%** for non-speculative generation and **5–25%** with draft-head speculation. These are workload- and build-specific figures; see the [methods and full tables](Benchmarks).
- **One source family:** the supplied November 2026 census reports approximately **1.78 million Rust lines**, **327 crates**, and **15,405 test functions**. A source count is not a release qualification.
- **Refusal-aware design:** authentication, signed artifacts, input validation and explicit unsupported-hardware states are part of the design, with limitations [documented openly](Security).

## One Panel interface

After first-boot enrollment, Home (`/`) opens the same native **Overview** as `/rust` and `/rust/overview`. Every native page uses one header, one grouped navigation and a page guide. The **Search features, settings and tasks** box finds registered controls, settings and guided procedures without changing configuration. Start with [Panel Overview](Panel-Overview), then follow [Navigation and Help](Panel-Navigation-and-Help). Status and telemetry pages continue to work as static snapshots when browser scripting is disabled.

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

## Development status — November 7, 2026

This is a **development/testing image**, not a generally available or production-qualified release. Secure Boot was qualified in a virtual machine, **not yet on a physical Secure Boot PC**. LexiKernel has booted a real Intel laptop and served the Panel, but its native RDNA3 GPU driver has not been exercised on a physical GPU; GPU operation there relies on a Linux driver-domain guest. CPU and storage-usage reporting on LexiKernel remain incomplete. One of five recent LexiKernel browser boots froze after its console appeared.

The USB image contains **no models**. It needs at least an **8 GB** USB device; writing it erases that device. For installation and release changes, consult [Release Notes](Release-Notes); for the announced terms and an important difference between the published summary and repository licence, read [Licence](Licence).

## Reference controls

| Control or choice | What it does |
|---|---|
| **Boot menu: 1 LexiKernel** | Starts the experimental kernel; requires supported IOMMU, USB and networking. |
| **Boot menu: 2 LexiOS on Linux 7.4** | Starts the current development image's Linux 7.4-rc1 entry; use it for broader hardware support. |
| **First-boot setup → Complete first-boot setup** | Creates the administrator account and records setup; do this before exposing the appliance to an untrusted network. |
| **Models / Instances** | Imports models and configures a running inference service; the image itself ships no model weights. |

[Home](Home) · [Getting Started](Getting-Started) · [Security](Security) · [FAQ](FAQ)
