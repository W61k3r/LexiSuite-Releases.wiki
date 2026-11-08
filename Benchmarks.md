# Benchmarks — reproduce the comparison

**Outcome:** Compare engine generation, prompt processing and first-token latency under controlled conditions. **A single run or mismatched model/quantization/driver is not evidence of an engine-wide speed advantage.** These are supplied, previously recorded measurements; none were collected while writing this wiki.

## Published comparative result (November 6–7, 2026)

The supplied benchmark record uses **LexiEngine build `a806753a`**, **llama.cpp b12180** (Vulkan, flash attention), **Qwen3.8 27B**, and a **Radeon RX 7900 XTX** capped at **291 W**. Host: **Intel i7-9700, Linux 7.3**, running on the host's own install — **not** the USB image. Both engines use **Q4_1 KV cache**, **131,072-token context**, **one slot**, **idle machine**, **no cache reuse**, and a **fresh random prefix** per prompt. Values are medians of **three runs** except the long 68k row, which had **one request** and should not be treated as a three-run median.

### Generation, tokens per second after the first token

Numbers per cell are in **short / 3.6k / 21k / 68k** context-length order.

| Model quantization and mode | LexiEngine | llama.cpp b12180 | Reported advantage |
|---|---|---|---|
| **IQ4_XS, no MTP** | **50.4 / 48.1 / 46.6 / 42.0** | 42.8 / 41.2 / 38.7 / 33.8 | 17%–24% |
| **IQ4_XS, MTP** | **79.2 / 82.4 / 77.1 / 65.0** | 68.6 / 78.6 / 65.7 / 55.7 | 5%–17% |
| **Q4_K_M, no MTP** | **42.9 / 41.4 / 39.9 / 36.5** | 38.2 / 36.6 / 34.8 / 30.8 | 12%–18% |
| **Q4_K_M, MTP** | **71.1 / 75.3 / 70.7 / 56.9** | 66.1 / 70.3 / 56.9 / 45.6 | 7%–25% |

**MTP** is draft-head speculative decoding. Do not compare an MTP-on row with MTP-off, even on the same model. In the later source README, an alternative Q4_K_M MTP short-prompt table reflects a different engine build. The table here follows the supplied **current benchmark record** (`context/BENCHMARKS.md`) rather than merging runs from different builds.

### Prompt processing, tokens per second

Each cell lists **3.6k / 21k / 68k** prompt-length results.

| Quantization | LexiEngine | llama.cpp b12180 |
|---|---|---|
| **IQ4_XS** | **920 / 854 / 661** | 872 / 782 / 542 |
| **Q4_K_M** | **875 / 814 / 638** | 817 / 741 / 522 |

These prompt-throughput values are not generation rates and should not be presented as such. Performance under a different driver, accelerator, processor, thermal state or model quantization is unmeasured by this table.

## Different workload: smaller model on the USB appliance (November 4, 2026)

A **second** RX 7900 XTX with **Ryzen 9 5900X**, LexiOS on **Linux 7.3 booted from USB**, ran Qwen3 1.7B Q4_K_M on both engines: **8,192-token context**, **f16 KV cache**, **one slot**, **256 generated tokens**, **three repetitions**, llama.cpp **b12090**. The range below is the observed variation, not an uncertainty interval.

| Metric | LexiEngine | llama.cpp b12090 |
|---|---|---|
| Short-prompt generation | **257–264 tok/s** | **342–344 tok/s** |
| 3,586-token-prompt generation | **236–237 tok/s** | **294–295 tok/s** |
| Time to first token, 3,586-token prompt | **0.84–0.90 s** | **0.59–0.63 s** |
| Time to first token, short prompt | **0.04 s** | **0.16–0.20 s** |

On this small-model generation workload, llama.cpp was **25%–30% faster**. A different first-token result does not erase that generation gap. Results cannot be extrapolated from 1.7B to 27B.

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
- TokenGate's reported CPU-only 1.7B/Q8_0 590-token-state observation was **14.0 s** ungated TTFT versus **35.4 s** with a quarter keep budget; matching-task accuracy was **not measured**. Do not advertise this as a speed win.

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
