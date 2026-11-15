# Benchmarks: LexiEngine against llama.cpp, and how to reproduce it

**LexiEngine is measured against the newest llama.cpp release on the same card, with the same model file and the same settings, every time the engine changes.** This page has the current results, the cases where llama.cpp is still ahead, the older results, and the method.

## Current results (November 15, 2026)

All tables: LexiEngine version `92ff3f3` against **llama.cpp 1.0.0**, both measured on November 15, 2026 (build b12359, released November 13, 2026; Vulkan, flash attention on the RX 7900 XTX; CUDA on the RTX 2060). One **Radeon RX 7900 XTX** (24 GB) capped at **291 W** and one **RTX 2060** (6 GB) in an **Intel i7-9700** desktop on **Linux 7.3**, nothing else running beside any run, one slot, greedy. Generation is tokens per second after the first token.

### Qwen3.8 27B Q4_K_M, 262,144-token context, 4-bit K/V cache, draft-head speculation on both engines

This is one fixed configuration, the one the model is served with every day (batch 2048/512, at most 2 drafted tokens). Every engine change is measured in this table before and after.

| Prompt tokens | Generation, LexiEngine | Generation, llama.cpp 1.0.0 | Prompt processing, LexiEngine | Prompt processing, llama.cpp 1.0.0 |
|---:|---:|---:|---:|---:|
| 62 | **76.9 tok/s** | 64.1 tok/s | **312 tok/s** | 172 tok/s |
| 76 (256-token answer) | **75.0 tok/s** | 62.8 tok/s | **432 tok/s** | 188 tok/s |
| 3,631 | **71.5 tok/s** | 56.6 tok/s | **914 tok/s** | 724 tok/s |
| 33,002 | **69.8 tok/s** | 55.9 tok/s | **827 tok/s** | 606 tok/s |
| 133,561 | **50.2 tok/s** | no result | **601 tok/s** | |
| 253,291 | **40.0 tok/s** | not run | **454 tok/s** | |
| 261,896 (the full window) | **39.8 tok/s** | not run | **446 tok/s** | |

One request per row. llama.cpp 1.0.0 returned nothing for the 133,561-token prompt: its server stopped answering while reading it, as on every earlier attempt at this configuration, where its Vulkan device was lost (`vk::Queue::submit: ErrorDeviceLost`). The two deeper rows were therefore not run on it this time. LexiEngine answered all three.

### An agentic coding session on the same configuration

32 turns on one conversation, about 2,400 new tokens a turn on a cached history that grows to about 71,500 tokens.

| | LexiEngine | llama.cpp 1.0.0 |
|---|---:|---:|
| Whole session | **194 s** | 309 s |
| Time to first token, turn 1 | **2.5 s** | 3.6 s |
| Time to first token, turn 32 | **3.9 s** | 10.6 s |
| Generation at turn 32 | **57.6 tok/s** | 42.0 tok/s |

### A 9B Qwen-family model (Qwythos 9B Q4_K_M), 524,288-token context, no speculation

4-bit K/V cache, batch 2048/512, on both engines.

| Prompt tokens | Generation, LexiEngine | Generation, llama.cpp 1.0.0 | Prompt processing, LexiEngine | Prompt processing, llama.cpp 1.0.0 |
|---:|---:|---:|---:|---:|
| 50 | **125.7 tok/s** | 106.6 tok/s | **532 tok/s** | 427 tok/s |
| 3,619 | **122.5 tok/s** | 102.8 tok/s | **2,775 tok/s** | 2,669 tok/s |
| 32,990 | **112.3 tok/s** | 93.2 tok/s | **2,523 tok/s** | 2,183 tok/s |
| 133,549 | **90.0 tok/s** | 67.4 tok/s | **1,817 tok/s** | 1,052 tok/s |
| 253,279 | **73.5 tok/s** | 50.9 tok/s | **1,359 tok/s** | 622 tok/s |

One request per row, greedy. LexiEngine is ahead at every depth and the lead grows with depth: 18% in generation on a short prompt, 44% at 253,000 tokens, where it also reads the prompt more than twice as fast (first token after 3 min 6 s against 6 min 47 s).

### Gemma 4 31B Q4_K_M at a long context, 4-bit K/V cache

Gemma 4 runs with the 4-bit K/V cache at contexts up to the model's 262,144 tokens. On a 24 GB card the 31B's weights (18.7 GB) leave room for a window of about 205,000 tokens; the engine computes that limit from the card and refuses a larger one with the figure. Measured at a 204,800-token context, batch 2048/512, with llama.cpp 1.0.0 started the same way (all layers on the GPU), each prompt on a freshly started server:

| Prompt tokens | Generation, LexiEngine | Generation, llama.cpp 1.0.0 | Prompt processing, LexiEngine | Prompt processing, llama.cpp 1.0.0 |
|---:|---:|---:|---:|---:|
| 3,595 | **36.2 tok/s** | 33.6 tok/s | **818 tok/s** | 655 tok/s |
| 32,966 | **31.4 tok/s** | 29.9 tok/s | **545 tok/s** | 444 tok/s |
| 133,525 | **24.3 tok/s** | 21.5 tok/s | **246 tok/s** | 178 tok/s |
| 201,371 | **21.2 tok/s** | 18.2 tok/s | **172 tok/s** | 125 tok/s |

The engine is ahead in every cell: prompts are read 23% to 38% faster and generation is 5% to 17% faster. The two deep prompts, which had no result in version `14d173b`, now finish: the 201,371-token prompt in 19 min 29 s against 26 min 47 s. **Known fault in this version:** at these contexts the card is planned almost full, and a later prompt on the same server can be refused with an out-of-memory error when it needs a working buffer of a different size: a 32,966-token prompt after a 3,595-token one at 204,800 tokens, and a 3,595-token prompt after a 32,966-token one at 196,608. The server stays up and reports the refusal; the first prompt after a start always ran. This affects Gemma 4 31B at its largest contexts only: the 27B session of 32 turns above and every default-context run are not affected. The correction is the current engine work.

Gemma 4 E4B at its full 131,072-token context with the same cache: generation 117.6 tok/s after 32,966 tokens (llama.cpp 1.0.0: 104.7), and after 3,595 tokens 135.7 tok/s in one run and 95.2 in another (llama.cpp 1.0.0: 117.9); prompt processing 5,342 and 4,235 tok/s (llama.cpp 1.0.0: 5,715 and 4,285).

### Default settings, both cards

4,096-token context, each engine's defaults, no speculation; prompts of about 50, 580 and 3,600 tokens.

| Card, model | Measure | LexiEngine | llama.cpp 1.0.0 |
|---|---|---:|---:|
| RX 7900 XTX, Qwythos 9B Q4_K_M | Generation | **124 / 117 / 114 tok/s** | 108 / 107 / 104 |
| | Prompt processing, 580 / 3,619 tokens | **2,427 / 2,886 tok/s** | 1,716 / 2,733 |
| RX 7900 XTX, Gemma 4 E4B Q4_K_M | Generation | **156 / 148 / 146 tok/s** | 137 / 133 / 129 |
| | Prompt processing, 556 / 3,595 tokens | **3,943** / 5,715 tok/s | 3,475 / **6,002** |
| | Peak video memory | 5.3 GB | 3.2 GB |
| RX 7900 XTX, Gemma 4 31B Q4_K_M | Generation | **38.9 / 38.0 / 36.9 tok/s** | 37.3 / 36.2 / 34.7 |
| | Prompt processing, 556 / 3,595 tokens | **579 / 691 tok/s** | 474 / 602 |
| | Peak video memory | 21.1 GB | 19.7 GB |
| RTX 2060, Qwythos 9B Q4_K_M | Generation | 47.6 / 47.0 / 42.4 tok/s | **50.1 / 49.7 / 48.7** |
| | Prompt processing, 580 / 3,619 tokens | 377 / 350 tok/s | **1,019 / 1,217** |
| RTX 2060, Gemma 4 E4B Q4_K_M | Generation | 68.1 / 64.4 / 63.3 tok/s | **71.1 / 69.8 / 67.1** |
| | Prompt processing, 556 / 3,595 tokens | 1,166 / 1,252 tok/s | **2,493 / 2,858** |

**Where llama.cpp 1.0.0 is ahead:** the RTX 2060, by 4% to 15% in generation and two to three and a half times in prompt processing (this version changed nothing there), and a 3,595-token prompt on Gemma 4 E4B (5%). On the RX 7900 XTX LexiEngine generates faster on all three models: 10% to 14% on Qwythos 9B, 12% to 14% on Gemma 4 E4B and 4% to 6% on Gemma 4 31B; in the previous version E4B was level and the 31B was 3% to 5% behind.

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
