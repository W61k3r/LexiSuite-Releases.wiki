# Benchmarks: LexiEngine against llama.cpp, and how to reproduce it

**LexiEngine is measured against the newest llama.cpp release on the same card, with the same model file and the same settings, every time the engine changes.** This page has the current results, the cases where llama.cpp is still ahead, the older results, and the method.

## Current results (November 16, 2026)

The newest version is `0a5222f` (November 18, 2026). **The tables on this page were measured on `ae24156` and have not been measured again on `0a5222f`**, whose engine has changes (a draft-model option, security repairs). On `00e4654`, whose inference code was the same as `ae24156`, a spot check on November 17 gave the same output and speed (27B Qwen on the RX 7900 XTX: 76.4 against 76.7 tok/s; Qwythos 9B on the RTX 2060: 47.6 against 47.6).

All tables: LexiEngine version `ae24156` against **llama.cpp 1.0.0**, both measured on November 16, 2026 (build b12359, released November 13, 2026; Vulkan, flash attention on the RX 7900 XTX; CUDA on the RTX 2060). One **Radeon RX 7900 XTX** (24 GB) capped at **291 W** and one **RTX 2060** (6 GB) in an **Intel i7-9700** desktop, host kernel **Linux 7.3** (the image itself ships **Linux 7.4-rc2**), nothing else running beside any run, one slot, greedy. Generation is tokens per second after the first token.

### Qwen3.8 27B Q4_K_M, 262,144-token context, 4-bit K/V cache, draft-head speculation on both engines

This is one fixed configuration, the one the model is served with every day (batch 2048/512, at most 2 drafted tokens). Every engine change is measured in this table before and after.

| Prompt tokens | Generation, LexiEngine | Generation, llama.cpp 1.0.0 | Prompt processing, LexiEngine | Prompt processing, llama.cpp 1.0.0 |
|---:|---:|---:|---:|---:|
| 62 | **76.6 tok/s** | 64.1 tok/s | **308 tok/s** | 160 tok/s |
| 76 (256-token answer) | **74.9 tok/s** | 63.0 tok/s | **432 tok/s** | 190 tok/s |
| 3,631 | **71.3 tok/s** | 56.8 tok/s | **914 tok/s** | 724 tok/s |
| 33,002 | **69.8 tok/s** | 55.8 tok/s | **824 tok/s** | 605 tok/s |
| 133,561 | **50.3 tok/s** | no result | **603 tok/s** |  |
| 253,291 | **40.0 tok/s** | not run | **455 tok/s** |  |
| 261,896 (the full window) | **39.7 tok/s** | not run | **447 tok/s** |  |

One request per row. llama.cpp 1.0.0 returned nothing for the 133,561-token prompt: its server stopped answering while reading it, as on every earlier attempt at this configuration, where its Vulkan device was lost (`vk::Queue::submit: ErrorDeviceLost`). The two deeper rows were therefore not run on it this time. LexiEngine answered all three.

### An agentic coding session on the same configuration

32 turns on one conversation, about 2,400 new tokens a turn on a cached history that grows to about 71,500 tokens.

| | LexiEngine | llama.cpp 1.0.0 |
|---|---:|---:|
| Whole session | **197 s** | 310 s |
| Time to first token, turn 1 | **2.5 s** | 3.4 s |
| Time to first token, turn 32 | **4.0 s** | 8.1 s |
| Generation at turn 32 | **57.2 tok/s** | 41.9 tok/s |

### A 9B Qwen-family model (Qwythos 9B Q4_K_M), 524,288-token context, no speculation

4-bit K/V cache, batch 2048/512, on both engines.

| Prompt tokens | Generation, LexiEngine | Generation, llama.cpp 1.0.0 | Prompt processing, LexiEngine | Prompt processing, llama.cpp 1.0.0 |
|---:|---:|---:|---:|---:|
| 50 | **126.2 tok/s** | 106.9 tok/s | **544 tok/s** | 431 tok/s |
| 3,619 | **121.5 tok/s** | 102.9 tok/s | **2,786 tok/s** | 2,697 tok/s |
| 32,990 | **110.5 tok/s** | 93.0 tok/s | **2,528 tok/s** | 2,191 tok/s |
| 133,549 | **90.0 tok/s** | 67.4 tok/s | **1,820 tok/s** | 1,059 tok/s |
| 253,279 | **73.5 tok/s** | 50.8 tok/s | **1,363 tok/s** | 624 tok/s |

One request per row, greedy. LexiEngine is ahead at every depth and the lead grows with depth: 18% in generation on a short prompt, 45% at 253,000 tokens, where it also reads the prompt more than twice as fast (first token after 3 min 06 s against 6 min 46 s).

### Gemma 4 31B Q4_K_M at a long context, 4-bit K/V cache

Gemma 4 runs with the 4-bit K/V cache at contexts up to the model's 262,144 tokens. On a 24 GB card the 31B's weights (18.7 GB) leave room for a window of about 205,000 tokens; the engine computes that limit from the card and refuses a larger one with the figure. Measured at a 204,800-token context, batch 2048/512, with llama.cpp 1.0.0 started the same way (all layers on the GPU), each LexiEngine prompt on a freshly started server:

| Prompt tokens | Generation, LexiEngine | Generation, llama.cpp 1.0.0 | Prompt processing, LexiEngine | Prompt processing, llama.cpp 1.0.0 |
|---:|---:|---:|---:|---:|
| 3,595 | **36.2 tok/s** | 33.2 tok/s | **818 tok/s** | 662 tok/s |
| 32,966 | **31.4 tok/s** | 29.9 tok/s | **547 tok/s** | 446 tok/s |
| 133,525 | **24.3 tok/s** | 21.5 tok/s | **246 tok/s** | 180 tok/s |
| 201,371 | **21.2 tok/s** | 18.2 tok/s | **172 tok/s** | 126 tok/s |

The engine is ahead in every cell: prompts are read 23% to 37% faster and generation is 5% to 17% faster. The 201,371-token prompt finishes in 19 min 29 s against 26 min 38 s. **Known fault in this version:** at these contexts the card is planned almost full, and a later prompt on the same server can be refused with an out-of-memory error when it needs a working buffer of a different size: on this version the 32,966-, 133,525- and 201,371-token prompts were refused after a 3,595-token one on the same server at 204,800 tokens, and each ran on a freshly started server. The server stays up and reports the refusal; the first prompt after a start always ran. This affects Gemma 4 31B at its largest contexts only: the 27B session of 32 turns above and every default-context run are not affected.

Gemma 4 E4B at its full 131,072-token context with the same cache: generation 116.2 tok/s after 32,966 tokens (llama.cpp 1.0.0: 104.9) and 135.4 tok/s after 3,595 tokens (llama.cpp 1.0.0: 118.0); prompt processing 5,366 and 4,254 tok/s (llama.cpp 1.0.0: 5,761 and 4,309).

### Qwen3.8 Flash-Next (94 GB mixture of experts) on one 24 GB card

Qwen3.8 Flash-Next (architecture `qwen4exp`, the file as shipped at UD-IQ4_XS, 94 GB) does not fit a 24 GB card: its routed experts are cached in video memory, then in system memory, and the rest are read from the drive. Measured on 11/16/2026 through LexiEngine's server on the RX 7900 XTX at a 262,144-token context, batch 2048/512, 4-bit K/V cache, one long source-code prompt per freshly started server and a 32-token greedy answer. **Strata** 0.2.13 (engine 0.1.59, its RX 7900 package on the HIP runtime) ran the same token ids the same day on the same card and files, with its recommended settings: 4-bit K/V cache, its expert profile and its draft-head speculation. First token is the same clock for both: from the request to the first generated token. The prompt rate is prompt tokens divided by that time; Strata's own printed prefill rate, which leaves out part of its setup, is in brackets.

| Prompt tokens | First token, LexiEngine | First token, Strata | Prompt rate, LexiEngine | Prompt rate, Strata (its own figure) | Generation, LexiEngine | Generation, Strata |
|---:|---:|---:|---:|---:|---:|---:|
| 15,998 | **39.3 s** | 65.4 s | **407 tok/s** | 245 tok/s (286) | **4.68 tok/s** | 2.43 tok/s |
| 31,997 | **74.2 s** | 111.8 s | **431 tok/s** | 286 tok/s (313) | **11.36 tok/s** | 5.75 tok/s |
| 63,988 | **151.2 s** | 215.4 s | **423 tok/s** | 297 tok/s (311) | **3.03 tok/s** | 2.96 tok/s |
| 127,988 | **322.2 s** | 409.9 s | **397 tok/s** | 312 tok/s (320) | **5.26 tok/s** | 3.06 tok/s |
| 255,999 | **711.7 s** | 804.1 s | **360 tok/s** | 318 tok/s (322) | see below | 4.30 tok/s |

LexiEngine reaches the first token sooner at 15,998, 31,997, 63,988, 127,988 and 255,999 tokens: in 11% to 40% less time. Generation after the prompt is faster on LexiEngine at 15,998, 31,997, 63,988, 127,988 tokens. Strata generates with a draft head; LexiEngine does not use the model's draft head in serving yet, so its figures are plain one-token-at-a-time generation. Single runs.

At 255,999 tokens the model's first token through the completion route is its end-of-text token, so the served run has a first-token time and no generation rate. The engine's runner, on the same code, which keeps generating past it, measured 3.76 tok/s after that prompt (Strata: 4.30, which is ahead there).

llama.cpp (the build that implements this architecture, Vulkan, 4-bit K/V cache) cannot hold this model on a 24 GB card: its fastest setting here puts 18 of the 48 blocks on the GPU and computes the rest on the CPU. On the same prompts:

| Prompt tokens | Prompt processing, LexiEngine | Prompt processing, llama.cpp | Generation, LexiEngine | Generation, llama.cpp |
|---:|---:|---:|---:|---:|
| 15,998 | **407 tok/s** (39.3 s) | 14.7 tok/s (18 min 06 s) | **4.68 tok/s** | 2.80 tok/s |
| 31,997 | **431 tok/s** (74.2 s) | 14.3 tok/s (37 min 15 s) | **11.36 tok/s** | 3.72 tok/s |

Deeper prompts were not run on llama.cpp: at its measured rate a 64,000-token prompt takes over an hour.

Past the model's declared window: at a 524,288-token context a 499,999-token prompt reached its first token in 29 min 22 s (284 tok/s) and then generated at 5.31 tok/s. At a 1,048,576-token context, the largest the engine accepts, a 993,287-token prompt reached its first token in 81 min 17 s (204 tok/s) and then generated at 3.04 tok/s. Both were measured with the engine's runner: in this version the server's request size limit on this model stays at 1 MiB, which holds about 250,000 tokens of source code; a larger prompt is cut off at the connection.

### Default settings, both cards

4,096-token context, each engine's defaults, no speculation; prompts of about 50, 580 and 3,600 tokens.

| Card, model | Measure | LexiEngine | llama.cpp 1.0.0 |
|---|---|---:|---:|
| RX 7900 XTX, Qwythos 9B Q4_K_M | Generation | **124 / 118 / 114 tok/s** | 108 / 106 / 104 |
| | Prompt processing, 580 / 3,619 tokens | **2,427 / 2,881 tok/s** | 1,736 / 2,740 |
| RX 7900 XTX, Gemma 4 E4B Q4_K_M | Generation | **159 / 151 / 146 tok/s** | 137 / 132 / 127 |
| | Prompt processing, 556 / 3,595 tokens | **3,916** / 5,715 tok/s | 3,252 / **5,962** |
| | Peak video memory | 5.2 GB | 3.1 GB |
| RX 7900 XTX, Gemma 4 31B Q4_K_M | Generation | **38.9 / 37.9 / 36.9 tok/s** | 37.3 / 36.3 / 34.9 |
| | Prompt processing, 556 / 3,595 tokens | **578 / 690 tok/s** | 473 / 603 |
| | Peak video memory | 20.6 GB | 19.2 GB |
| RTX 2060, Qwythos 9B Q4_K_M | Generation | 47.5 / 46.9 / 42.4 tok/s | **50.1 / 49.7 / 48.7** |
| | Prompt processing, 580 / 3,619 tokens | 375 / 349 tok/s | **1,019 / 1,215** |
| RTX 2060, Gemma 4 E4B Q4_K_M | Generation | 67.8 / 64.5 / 63.3 tok/s | **71.0 / 69.7 / 67.2** |
| | Prompt processing, 556 / 3,595 tokens | 1,168 / 1,250 tok/s | **2,504 / 2,862** |

**Where llama.cpp 1.0.0 is ahead:** the RTX 2060, by 4% to 15% in generation and 2.1 to 3.4 times in prompt processing (this version changed nothing there). On the RX 7900 XTX LexiEngine generates faster on all three models: 10% to 16% on Qwythos 9B, 14% to 16% on Gemma 4 E4B and 4% to 6% on Gemma 4 31B.

## Method to reproduce a fair measurement

1. **Record provenance first.** Save model identity and content hash, GGUF quantization, engine build, backend and driver, kernel, CPU/GPU, power cap, free memory, KV-cache type, context, batch/slot count, sampling, MTP state and installed settings. If any differ, treat it as a different experiment.
2. **Keep the machine idle** and let thermal conditions stabilize. Close other GPU or CPU loads; note power and thermal policy. Do not mix benchmarks during maintenance, updates or background model downloads.
3. **Use identical requests** and generated-token limits. Test short, approximately 3.6k, 21k and — if memory supports it — 68k-context inputs. Use a new random prompt prefix for each request to prevent cache reuse; label approximate lengths with their **actual token counts**. Align draft-head speculation on both sides before comparison.
4. **Repeat** at least three times per routine test and record each run. Use the **median**, not the best result. For a one-run long-context measurement, label the result single-run instead of implying statistical confidence.
5. **Separate metrics:** (a) time to first token in seconds, (b) prompt processing in tok/s, (c) generation in tok/s **excluding** the first-token delay. Never compare incompatible denominators.
6. **Assess noise and stability.** Track per-run values, warm/cold behavior, variance, memory/power state and failure count. Calculate noise bands/confidence intervals from replicates where possible; do not claim statistical significance with three or fewer observations by default. Reproduce any changed result before accepting an optimization.
7. **Check output quality** with matched prompts, held-out evaluations, perplexity/KLD where supported, and deterministic sampling where possible. Speed gained by changing output or truncating work is not a like-for-like win.
8. Export a complete evidence record and compare through **Bench** and **Evaluate**, including device/context depth curves and quality gates; never substitute self-reported peaks for representative median trials.

## Bench/Panel workflow

- Open [Panel Benchmarks and Evals](Panel-Benchmarks-and-Evals) to inspect run results, context-depth curves, comparisons, histograms and evaluation history.
- Review [Optimizer](Panel-Optimizer) for noise-aware search, [Fit Lab](Panel-Fit-Lab) for quantization and KLD checks, and [Power and Hardware](Panel-Power-and-Hardware) for power cap/thermal conditions.
- The engine exposes `lexi-engine bench`, `topology`, `lexify-plan`, `quantize` and `capture-activations` operations; check the installed build's help before selecting flags. A command existing in the engine does not imply a corresponding Panel form is available on every kernel.

## Controls and interpretation

| Control / measurement | What it does |
|---|---|
| **Bench / Evaluate** | Runs or reviews performance and held-out quality checks; compare only matching model and hardware conditions. |
| **Optimizer** | Searches parameters with measured noise margins; candidate improvements require repeatability. |
| **Power cap** | Limits device power; altering it invalidates direct comparison with results recorded under another cap. |
| **MTP on/off** | Enables/disables draft-head token proposals; changing it changes the workload and measurement. |
| **KV-cache / context / slots** | Changes memory use and compute depth; keep all three fixed when comparing engines. |
| **TTFT / prefill / decode rates** | Measure distinct phases; do not combine or conflate their units. |

See [Hardware](Hardware), [Security](Security) and [Release Notes](Release-Notes).
