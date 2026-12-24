# Frequently asked questions

**New here?** Start with [Getting Started](Getting-Started) and [Install from USB](Install-From-USB). The answers below distinguish tested behavior from planned capabilities.

## Installation and operating systems

**Is LexiSuite one application or an operating system?**  It is a family: LexiOS is the appliance, LexiKernel the optional kernel, LexiEngine the inference runtime, and LexiPanel the browser control plane. You may run components on a development host without installing the USB appliance.

**Does installation erase my computer?**  Flashing **erases the selected USB drive**. The documented procedure does not install to internal disks. If you select an internal disk as the write destination, that disk will be destroyed; always verify the target before confirming.

**Which image and Linux version?**  The current image is the newest developer image, `LexiSuite-<id>-developer.img.xz`, on the Releases page, with a **Linux 7.4** boot entry and LexiKernel. The third entry of its boot menu, **3 LexiKernel (GPU)**, is the LexiKernel entry for a Radeon RX 7900 series card. Do not mix artifacts or checksums.

**What size stick do I need?**  **8 GB or larger**. The developer image of `5b5d65a` is **6.3 GiB** before `LEXIDATA` expansion; check the current release for its exact download size. The image has no models.

**Can I use a graphical USB image writer?**  Yes. [balenaEtcher and Raspberry Pi Imager](Install-From-USB) accept the `.img.xz` file; a Linux `dd` pipeline is also documented with target and pipe-failure safeguards.

**Does Secure Boot have to be disabled?**  Not if your firmware supports **appending** the development certificate to its allowed-signature `db`. Secure Boot tests passed in a virtual machine (`996260c`: December 1, 2026). Read [Secure Boot](Secure-Boot) and preserve existing keys.

**Will it affect Windows or disk encryption?**  Changing the firmware `db` can trigger BitLocker recovery. Keep the recovery key before enrolling; the guide preserves installed Microsoft keys and does not write the Windows disk.

**Which kernel should I choose?**  **2 LexiOS on Linux 7.4** for broader current hardware and GPU support. **1 LexiKernel** for supported hardware with a functional IOMMU. Where the menu shows it, **3 LexiKernel (GPU)** is the entry for a Radeon RX 7900 series card; without one it runs on the processors. See [Kernels](Kernels) and [Hardware](Hardware).

**Does LexiKernel need an IOMMU?**  **Yes**: active Intel VT-d or AMD-Vi. A missing IOMMU is an intentional boot refusal.

## First boot and accounts

**Where do I open LexiPanel?**  Use the **actual address printed on the local boot status console**. The USB appliance serves it on **port 8090**. Developer build listener defaults differ.

**Why does the browser warn about the Panel's certificate?**  On the Linux entry and on an installed disk, the Panel serves HTTPS with a certificate it made itself, so no public authority vouches for it. The console prints its SHA-256 fingerprint. Compare it with the fingerprint in the browser's certificate details, and continue only if they match. When the machine has an IPv4 address its certificate does not name, the Panel makes a new certificate at its next start, and the console shows the new fingerprint. To use your own certificate, start the Panel with `LEXI_TLS_CERT` and `LEXI_TLS_KEY` (both together); the Panel never replaces a certificate you supply.

**Is a one-time setup code mandatory?**  **Yes, from any other machine.** The machine's own screen shows a code of six words after `Setup code:`; the first-boot form asks for it, in either letter case, with any spacing. A code is valid for 30 minutes, after which the screen shows a new one. (A Panel installed on a computer you already use has a temporary setup password instead, `Lp1-` and four groups of four, shown by its installer.) Only a browser on the machine itself may enroll without it. Enroll promptly on a trusted LAN. See [First Boot](First-Boot).

**Do I need separate root and administrator passwords?**  The current **Secure enrollment** form requests both. The root password has a **12+ character** minimum and the administrator password requires **12+ characters, upper/lowercase and a digit**.

**Can anyone use a protected terminal or system setting?**  No; privileged actions are role-gated on the server. An unauthorized caller should be refused, including when attempting a direct API call. See [Security](Security).

## Models, engines and performance

**Does the USB image include a model?**  **No**. Use [Models](Panel-Models) to download/upload or import a local model, then configure [Instances](Panel-Instances) and open [LexiChat](Panel-LexiChat).

**Which accelerators work?**  LexiEngine has CPU, Vulkan and CUDA lanes; Metal exists on macOS builds. Physical evidence covers an RX 7900 XTX Vulkan target; other GPU support and performance have narrower qualifications. [Hardware](Hardware) explains what was actually tested.

**Is LexiEngine always faster than llama.cpp?**  **No.** On version `d85535a` with Qwen4-35B-A3B on one Radeon RX 7900 XTX, against llama.cpp b13335 (December 15, 2026; [Benchmarks](Benchmarks)), these are the cells where another engine was ahead: llama.cpp b13335 in time to the first token after prompts of 31,093 / 62,383 / 129,877 tokens (11.4 / 24.4 / 54.5 against 12.8 / 26.3 / 56.3 s); llama.cpp b13335 in reading prompts of 31,093 / 62,383 / 129,877 tokens (2,770 / 2,591 / 2,400 against 2,440 / 2,388 / 2,316 tok/s). On version `d484004` (November 28, 2026, against llama.cpp b12823 and, on Flash-Next, Strata 0.2.23), on other models and cards, these were the rows where another engine was ahead: llama.cpp b12823 (CUDA) in generation on Qwythos 9B Q4_K_M, RTX 2060, story / mid / long prompts (49.6 / 49.7 / 48.3 against 47.2 / 46.4 / 40.5 tok/s); llama.cpp b12823 (CUDA) in prompt processing on Qwythos 9B Q4_K_M, RTX 2060, mid / long prompts (1,000.0 / 1,180.4 against 368.7 / 324.7 tok/s); llama.cpp b12823 (CUDA) in generation on Gemma 4 E4B Q4_K_M, RTX 2060, story / mid / long prompts (69.6 / 69.1 / 66.4 against 67.1 / 64.0 / 63.0 tok/s); llama.cpp b12823 (CUDA) in prompt processing on Gemma 4 E4B Q4_K_M, RTX 2060, mid / long prompts (2,471.1 / 2,835.2 against 1,153.5 / 1,230.3 tok/s); llama.cpp b12823 in generation on Nemotron 3.5 Bolt E4B without a draft model, RX 7900 XTX, code / story / mid / long prompts (108.5 / 107.9 / 105.7 / 103.4 against 103.5 / 103.9 / 101.7 / 98.8 tok/s); llama.cpp b12823 in generation on Nemotron 3.5 Bolt 74B-A9B, first request after loading, RX 7900 XTX, code / story / t1 / t2 prompts (9.7 / 15.8 / 15.9 / 16.0 against 2.4 / 4.5 / 5.5 / 12.9 tok/s). On Maxwell-V1-Flash (November 20–21, 2026) a third-party llama.cpp port that runs dense attention is faster than LexiEngine without drafts; on Inkling-2-Mini (November 27–28, 2026, llama.cpp b12722 and Strata 0.2.23): LexiEngine is ahead in every one of the 13 comparisons both engines finished, at every prompt length measured. Results depend on model, quantization, driver, speculation and context. See [Benchmarks](Benchmarks).

**Which models does LexiEngine run?**  Families it has its own runtime for include Qwen4 (such as Qwen4-35B-A3B, see [LexiEngine: Qwen4](LexiEngine-Qwen4)), Qwen3.8 Flash-Next, Qwen3 and Qwen3.5/3.8, Gemma 4, DeepSeek 2, Inkling 2 ([LexiEngine: Inkling 2](LexiEngine-Inkling-2)) and Maxwell. Not every family runs on every backend: **Parameters** says which settings and backends the selected model takes, and a model the engine cannot run on the chosen backend is refused with the reason. Gemma 4 26B files are read on Vulkan and on the CPU whether they store the experts' gate and up weights as two tensors or as one (`ffn_gate_up_exps`).

**My client speaks the Responses or the Messages form, not chat completions. Can it use the Panel?**  Yes. Since version `990f5c8` (December 5, 2026) the Panel's gateway serves `/v1/responses` and `/v1/messages` beside `/v1/chat/completions`, at the same address and with the same key. See [OpenAI-compatible API](API-OpenAI-Compatible) and [Anthropic Messages API](API-Anthropic-Messages).

**What do MTP, prefill, TTFT and decode mean?**  MTP is draft-head speculative token generation; **prefill** processes prompt tokens; **time to first token (TTFT)** measures initial response latency; **decode** speed is tokens produced after the first token. Compare identical settings.

**Can it run with no internet access?**  Models and prompts can be served locally after installation. Downloads, external engines and remote/fleet integrations require their respective dependencies; offline model import is supported in the model-management interface/API. Do not assume automatic cloud access is required for local inference.

**Can I switch between engines?**  Yes, the Panel supports managed engine choices and installation of an upstream llama.cpp build. A missing library or unsupported device should yield an explicit start failure. See [Builds and Engines](Panel-Builds-and-Engines).

**How does LexiKernel run GPU work?**  Through a Linux driver-domain guest. LexiKernel's own GPU drivers are included behind switches, off by default: its AMD RDNA3 driver starts a physical RX 7900 XTX (passed through to LexiKernel in a virtual machine) and runs a command buffer with an interrupt-delivered fence, and in `996260c` it runs its self-test jobs and publishes a render node. Boot entry **3 LexiKernel (GPU)** is the entry for LexiKernel's own Radeon driver.

**Why do some controls say unavailable?**  The Panel surfaces kernel or hardware restrictions explicitly. LexiKernel lacks some Linux services and current CPU/storage telemetry. Use the Linux entry for missing operations; an unavailable result is not success.

**How do I reproduce a claimed benchmark?**  Match hardware, image/kernel, engine build, model hash, cache/context, power cap, sampling and MTP; keep the box idle; use repeated median trials and separate prefill from decode. [Benchmark methodology](Benchmarks).

## Licensing, privacy and support

**Can I use LexiSuite for free?**  Yes, for public, private, personal and educational use. Commercial use costs **US$100 per instance per year**, with support and priority fixes for problems specific to your hardware and setup, on an honor system: there are no license keys or usage checks. The source code remains proprietary. See [License](License).

**Is the source open source?**  **No**. The source is proprietary; publishing source or offering review access is not the same as granting rights to redistribute or commercially deploy it.

**How do I report an issue safely?**  Use [Diagnostics](Panel-Diagnostics) and [Troubleshooting](Troubleshooting), capture exact error text and hardware/build versions, and **redact credentials, setup codes, tokens and private prompts**.

## FAQ controls

| Decision / control | Effect |
|---|---|
| **Boot: 1 LexiKernel / 2 LexiOS on Linux 7.4 / 3 LexiKernel (GPU)** | Changes kernel capability; use Linux for broader first-run support. Entry 3, where the menu shows it, is the entry for a Radeon RX 7900 series card. |
| **Secure Boot `db` → Append** | Trusts this development certificate without replacing existing entries. |
| **Complete first-boot setup** | Claims administrator ownership; urgent on an unconfigured LAN-accessible device. |
| **Models / Instances / LexiChat** | Loads a user model, starts serving and opens the chat client. |
| **Bench / Evaluate** | Measures performance or quality under recorded conditions; not a certification. |

[Home](Home) · [Security](Security) · [Release Notes](Release-Notes) · [License](License)
