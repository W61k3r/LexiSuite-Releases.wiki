# LexiEngine: fitting Inkling 2 and adapters

State of version `3a376f8`, November 22, 2026. The runtime: [LexiEngine-Inkling-2](LexiEngine-Inkling-2).

How Inkling-2-Mini (`inkling2_loop`) runs through the engine's quantization job (`lexi-engine-quantize job ...`, the
Panel's Quant Forge) and through a LoRA trainer, and what was measured. The model and its device runtime are described
in `INKLING-2-VULKAN-20261121.md`.

## 1. The model as graph stages

Both the quantization job and the trainer run a model as a chain of differentiable LexiML stages, each reading the
previous stage's output. For Inkling these are in `crates/model-inkling/src/stage.rs`:

| Stage | Input | Output |
|---|---|---|
| `embedding_stage` | token ids `[1, tokens]` (I64) | the state `[1, tokens, 2304]` |
| `visit_stage_with(index)`, 48 of them | the state `[slots, tokens, 2304]` | the next state |
| `head_stage` | the last state | logits `[1, tokens, 200058]` |

The state's slots are the current stream, the finished residual blocks and what the loop carries between passes (the
prelude stream every pass starts from, the block and stream the previous pass left for its messages);
`stage::layouts(index)` gives them. The core layers' matrices appear in each of their three passes as the same named
parameters (their derivatives add up). Matrix parameters are named as the converted file names its tensors and shaped
`[inputs, outputs]`.

Options (`StageOptions`):

- `routing`: the router's choice per token, as the reference records it (`Reference::routes`). With it only the 8
  chosen experts are computed per token (the grouped rows go through each used expert, the outputs are summed back by
  the router's weights, which are still computed in the graph from the router's probabilities). Without it every one of
  the 128 experts is computed for every token and the choice is made in the graph (8 rounds of ArgMax). The two agree
  wherever the choice is the same; holding the choice fixed only stops following a change of the choice itself.
- `adapters`: LoRA terms `x W + (alpha / rank) (x A) B` on `attn_q`, `attn_k`, `attn_v`, `attn_output`.

Weights come from the converted file alone (`Weights::from_gguf`, configuration from its metadata with
`InklingConfig::from_gguf`); the vendor checkpoint is not needed.

Checks (tool `inkling-stage-check`, CPU, 8 threads): see section 4.

## 2. Quant Forge on Inkling

`lexi-engine-quantize` sends a source whose `general.architecture` is `inkling2_loop` to its own stages
(`crates/quantize-tool/src/inkling_job.rs`); the job manifest, resumption, cancellation and the Panel's runner are
the same as for every other model.

What is requantized: the trunk's attention matrices, 176 tensors: per layer the query, key, value, output, gate,
relative-position and sink projections, and on the four layers that see every position the two convolution
projections. The experts are not candidates: they stay as the source has them. Every other tensor in a 16-bit float
type (in the full-precision source: the experts of layers 20-23, the embedding and the output table) is written as
Q8_0 by round-to-nearest, so the output holds no tensor wider than 8 bits; F32 tensors (norms, router, controllers,
convolution taps) stay F32, as the device runtime reads them.

| Stage | What it does on Inkling |
|---|---|
| `calib` | the engine's F32 reference over every calibration window: one Gram per projection input (the query, relative, sink and gate projections share one; the key and value with their convolution projections; a core layer's three passes add up), and the reference's next-token distributions as the teacher (the last window is held out) |
| `candidates` | GPTQ for every matrix against its input's Gram, one Hessian factor per shared input reused for every matrix and format that reads it, the rows split over the cores (no encoding block crosses a row); GSQ's learned rounding only for formats other than Q8_0 (on this model 20 GSQ steps did not reach the GPTQ result for Q8_0: relaxed loss 460 against 1.463 on blk.0.attn_gate); the same candidate records and receipts as every other architecture |
| `rco-search` | budget for the matrices = target minus every other tensor as written. When every matrix's lowest-loss candidate fits it there is nothing to trade: that allocation is written without any oracle run (report: "no trade-off to search, no KL oracle needed"). Otherwise the KL oracle over the 48 applications as graph stages (first 128 tokens of the first window, router choice held at the source's) drives the search |
| `rco-build` | the source with the assigned candidates and the 16-bit tensors re-encoded as Q8_0 |
| `eval` | the reference on the built file, held-out window, against the teacher (pass: coarsened KL at most 0.02, top token agreement at least 0.95) |

**Device runtime constraint.** The Inkling Vulkan runtime reads Q8_0 matrices (and NVFP4 or Q8_0 experts) only. A
target that forces some matrices into another format (for example Q6_K) gives a file the CPU reference runs but the
device does not load; the search report says so (`inkling_runtime_loadable`). For a device file, give a target that
admits every matrix as Q8_0.

**Cost.** A full search (400 oracle evaluations, each the 50 stages forward and back on the CPU) is not practical on an
8-core host; see section 4 for the measured time of one evaluation.

## 3. A tail LoRA adapter

Tool `inkling-tail-lora` (`crates/model-inkling/src/bin/inkling-tail-lora/`, training core `src/tail.rs`). The experts make the whole model about
97 GB in F32, so the adapter goes on the last applications (layers after the loop; default the last 4). The
applications before them run once per window in the reference and the state they hand on is kept; a training step runs
the tail as stages with the adapter (router choice held at the frozen model's), the head, the next-token cross entropy,
the derivatives back through head and tail (`ml-grad`) and an AdamW update (`ml-optim`). The adapter is written as a
GGUF LoRA adapter in the format the engine loads (`general.type = adapter`, `adapter.type = lora`,
`adapter.lora.alpha`, F32 `blk.N.attn_*.weight.lora_a` `[input, rank]` and `.lora_b` `[rank, output]`).

## 4. Merging an adapter into an 8-bit file

`lexi-engine-quantize merge-lora SOURCE.gguf OUTPUT.gguf [--lora ADAPTER.gguf [--scale S]] [--carry FILE.gguf]` reads
the full-precision source through its index (one tensor at a time), adds `scale * alpha / rank * B A` to the attention
projections the adapter names, writes every BF16/F16 matrix as Q8_0 and copies everything else. `--keep-types`
writes the adapted projections back in BF16 instead (a merged full-precision source for Quant Forge).
`--check-against FILE.gguf` writes nothing and compares every tensor it would write with that file's;
`compare-gguf A B` compares two files tensor by tensor. The draft head is added last by `inkling-draft-pack`.

## 5. Measurements (2026-11-21/22, CPU, 8 threads)

| Check | Result |
|---|---|
| Whole model as stages (embedding, 48 applications with the router's choice held, head), weights from the GGUF alone, 32 tokens, against the reference | largest logit difference 7.06e-5, top token 32/32, mean KL 8.9e-12 |
| Single applications against the reference | application 30: 2.29e-5 (values to 56); application 47 at 128 tokens: 9.92e-5 (values to 150); head 5.15e-5 |
| Tiny synthetic model (unit test) | dense and routed chains equal the reference; an exported adapter loaded as the runtime loads it gives the reference what the stages compute; the tail's derivatives equal finite differences |
| `merge-lora` BF16 source, zero adapter, against the released `Inkling-2-Mini-NVFP4exp-Q8.gguf` | 744 tensors, 186 converted to Q8_0, 0 differ (byte-identical), 102.6 s |
| Tail training step (layers 22-23, rank 8, 128 tokens) | 71-87 s, peak 19-21 GB |
| Tail stages with a zero adapter against the reference run to the end | 12 windows, largest loss difference 8.2e-7 |

**The adapter.** A coding adapter on the engine's own Rust source (tail = layers 22-23, rank 8, alpha 16):

- Run 1: 32 windows of one crate, AdamW 5e-4, 2 epochs: held-out loss 1.34901 -> 1.43963 (+0.091, overfit); the
  reference tool with `--lora` on the released 8-bit file agreed (1.44910 -> 1.53894 on 6 windows).
- Run 2: 88 windows of 11 crates, AdamW 1e-4, validation every 8 steps: validation (ml-optim, lexi-gzip) 1.34901 ->
  1.33497 at step 40 (-0.0140); test set measured once at that step (lexi-json, lexi-regex, lexi-http) 0.87646 ->
  0.87505 (-0.0014, 0.16%): no measurable benefit, so no adapter was merged.

**Quant Forge on Inkling** (test Panel, full-precision source, target 16,900 MiB, Q8_0 and Q6_K, 16 windows of 512 tokens):
calib 2,215 s (16 windows, 96 input Grams); candidates about 9 minutes (352 GPTQ fits, both formats); allocation: all
176 matrices Q8_0 (686,380,032 bytes; file 17,615,983,616 bytes). One KL oracle evaluation of that allocation, measured
before the stage was changed to skip it: KL 3.15e-6 over 128 tokens, 1,448 s. The final run: allocation 8 s without
an oracle; build 7 minutes (176 candidates, 568 tensors carried over, 17,627,965,056 bytes); eval on the 511 held-out
tokens: coarsened KL 0.00214, top token 99.02%, passed. The Panel published the file with its receipt.

The published file, [`Inkling-2-Mini-8Q-RCO-GPTQ.gguf`](https://huggingface.co/Wa1k3r/Inkling-2-Mini-8Q-RCO-GPTQ) (18,263,767,520 bytes): the Quant Forge output with the draft
head packed by `inkling-draft-pack` (54 tensors). Against the all-exact reference on 2 x 512 tokens:

| File | Exact caches: KL / top token | 4-bit caches: KL / top token |
|---|---|---|
| Quant Forge output + draft head | 0.00141 / 99.02% | 0.00549 / 97.56% |
| Released `Inkling-2-Mini-NVFP4exp-Q8.gguf` | 0.00175 / 99.22% | 0.00499 / 97.56% |

The calibrated rounding brings the exact-cache result 19% closer to the reference; with the 4-bit caches the runtime
uses by default it is 10% further (top token unchanged).

On the device (bin of inkling-1121 at 2c29e8aa or later; the draft head read from the file, `LEXI_INKLING_DRAFT`
unset), 2026-11-22:

| Measurement | Result |
|---|---|
| Plain at 4,096 / 16,384 | prompt 2,430.6 / 2,299.8 tok/s; decode 66.27 / 64.89 tok/s |
| Drafting at 16,384 (256 tokens) | 105.74 tok/s against 56.05 plain, 5.71 tokens a step, identical to plain |
| 524,288 positions: memory plan | weights 17.62 GB, caches 5.02 GB, scratch 0.58 GB (passes of 2,048), draft head 2.01 GB |
| 524,288 positions: prompt / plain | 523,264 tokens at 787.6 tok/s (664 s); decode 40.08 tok/s |
| 524,288 positions: drafting (128 tokens) | 39.62 tok/s against 37.01 plain, 2.98 tokens a step, identical to plain |
| Retrieval, ten facts in a 524k prompt | 10 of 10 |
| Load | 31.7-33.4 s (13.7 s from the page cache) |
| Released engine (image b753bf3) | loads the file, ignores the draft tensors, 53.07 tok/s at 4,096 positions |

## 6. Known gaps and lessons

- Lower-bit Inkling files are not possible yet: the CPU learned rounding refuses GPTQ's K-quant encoding as its start
  (inconsistent codes and groups), and the device runtime reads only Q8_0 matrices (and NVFP4 or Q8_0 experts). The
  job therefore fits GPTQ candidates and needs a target that admits every attention matrix as Q8_0.
- A full allocation search (400 oracle evaluations) is not practical on an 8-core host: one oracle evaluation over the
  48 applications at 128 tokens took 1,448 s.
- The tail adapter did not carry over to unseen code (test set -0.0014); merging it is not worth the change.
- Job scripts that source the shared environment file must not assign their own `T`: the environment's exit trap
  removes `$T` (its throwaway home), and a script that set `T` to its build folder lost that folder when it ended.
- `Gguf::open` copies a whole file into memory; tools that read a model larger than a few GB use the index reader.
