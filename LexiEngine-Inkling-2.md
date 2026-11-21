# LexiEngine: Inkling 2 on Vulkan (`inkling2_loop`)

State of version `e2184ab`, November 21, 2026. Speed and accuracy against llama.cpp: [Benchmarks](Benchmarks).

LexiEngine's runtime for Inkling-2-Mini (Apache-2.0, released 2026-11-20): the text backbone on one Vulkan device,
served by `lexi-engine --backend vulkan`. Source:

| Part | Where |
|---|---|
| Device runtime and server wrapper | `crates/server/src/inkling_vulkan.rs` (`InklingDevice`, `InklingVulkanRuntime`, `MemoryPlan`) |
| Kernels | `crates/vulkan-ops/src/shaders/inkling.comp`, `inkling_attn.comp`, `inkling_attn_cm.comp`, `inkling_expert.comp`, `inkling_expert_cm.comp`; Rust side `crates/vulkan-ops/src/inkling_ops.rs` |
| Runner (checks and speed) | `crates/server/examples/inkling_vulkan.rs` |
| CPU reference | `crates/model-inkling` (tool `inkling-reference`) |
| Routing and report | `crates/server/src/main.rs` (ahead of the generic factories), `crates/server/src/rcc_served_architectures.rs` (Vulkan lane only) |
| Tokenizer | pre-tokenizer `inkling2` = the GPT-4o splitting, `crates/tokenizer/src/lx36_pretokenizers.rs` |
| llama.cpp patches used for conversion and the baseline | at the end of this page |

## 1. The model

24 layers, width 2,304, 24 query heads and 8 key/value heads of 128 values, vocabulary 200,058 (tables padded to
201,024), 128 routed experts of width 1,152 with 8 used per token, context up to 1,048,576 in the file's metadata.

**The loop.** Layers 6 to 17 (the core) run three times with shared weights. A forward pass applies layers 0-5 once,
the core three times (each pass starting again from the stream that entered the core; passes 2 and 3 take a gated
message from the pass before through low-rank controllers of rank 64 on the query, key, value and expert inputs),
then layers 18-23 once: 24 + 2 x 12 = **48 layer applications, each with its own cache slot**. Slots 0-23 are the
first pass; slot 24 + 12 (p - 2) + (l - 6) is core layer l in pass p. Residuals are mixed by blocks of 6 layers
(attention residuals with learned queries over the block outputs so far).

**Attention.** Layers 5, 11, 17 and 23 see every position (global); the other 20 see a window of 1,024. Global slots:
layers 5 and 23 once, 11 and 17 three times = 8 slots; windowed slots: 40. Three query heads share a key/value head.
No rotary positions: a relative bias by distance (16 values per head, distances below 1,024), queries and relative rows
clipped to a norm (`qk_clip` 22.63, `relative_clip` 8) and scaled on global layers by
tau = 1 + 0.1 ln(max(1, (position + 1) / 8,192)); a per-head sink logit (one extra softmax term), and a sigmoid output
gate. Keys and values pass a 4-tap causal convolution (static taps, plus taps computed from the input on global layers)
before they are cached; the attention and expert outputs pass 4-tap convolutions too. A logit soft cap of 30.

**Experts.** Router with a bias, 8 of 128, route weights scaled by 8; gate and up fused, activation "situ" with
betas 4 and 25.

## 2. The file it reads

The runtime reads llama.cpp's GGUF layout for `inkling2_loop`. The file used for every number here is
`Inkling-2-Mini-NVFP4exp-Q8.gguf` (17.6 GB), converted with the patch in section 8:

- 40 expert tensors in ggml NVFP4 (GGUF type 40: blocks of 64 values, 4-bit E2M1 levels, a UE4M3 scale per 16): the
  vendor's 4-bit values and block scales repacked unchanged (decoded rows checked bit-identical to the checkpoint),
  with the vendor's per-expert factor amax / denominator in a per-expert `.scale` tensor that the kernels apply.
- 8 expert tensors the vendor stores in MXFP8, and the whole trunk (attention, controllers, router, embedding, head):
  Q8_0 (blocks of 32 with a binary16 step), re-quantized by the converter from the vendor's MXFP8 / BF16.
- The draft head (`mtp.safetensors`) and the vision tower are not in the file.

The expert kernels read NVFP4 and Q8_0 rows; the dense products read Q8_0 through the engine's exact row kernels
(runs of up to 8 tokens) and its matrix-core Q8_0 kernel (prompt passes of a multiple of 16).

## 3. How a token is computed

- **Prompt passes** of up to 2,048 tokens (a multiple of 16; a tail of fewer than 16 runs in steps of up to 8). The
  experts of a pass are grouped by expert on the device and computed as 16x16x16 binary16 matrix products (NVFP4
  levels times their block scale are exact in binary16; Q8_0 rows are rounded to binary16; the inputs and hidden rows
  are binary16). Attention of the global layers in a pass runs on matrix cores too: queries prepared once in
  binary16 (rotated as the keys are), keys walked in blocks of 64. Windowed layers use the scalar kernel (online
  softmax over blocks of 256 keys).
- **Single tokens** (generation, and runs of up to 8): the experts per (token, route) with F32 inputs, down rows per
  route with a combine step. The keys a token sees are split into up to 128 chunks (each a multiple of 256 positions),
  one workgroup per key/value head and chunk, and a second dispatch merges the chunks; so at depth the whole card
  works on one token's keys.
- The head computes logits for the last token (or every token of a 16-token pass for scoring), applies the soft cap
  on the device; the server's device sampler picks the token there.

## 4. Cache rows

4-bit rows by default and the only format the server uses: llama.cpp's q4_0 layout per head of 128 values, 4 blocks
of 32 with a binary16 step and levels (code - 8) x step: 18 words = 72 bytes a head. Before rounding, keys are rotated
with a Walsh-Hadamard transform over the head's 128 values and values per half of 64 (as llama.cpp does); queries are
rotated alike and attention outputs rotated back. `LEXI_INKLING_KV=f32` in the runner keeps rows as computed, for
checking the arithmetic only (never a serving or benchmark setting). There is no 8-bit row format.

A windowed slot keeps window + 3,072 positions (one pass of 2,048 writes its rows before they are read); a global slot
keeps every position. The short convolutions keep their last 3 input rows per slot.

## 5. Memory at 262,144 positions

| Item | Arithmetic | Bytes |
|---|---|---:|
| Weights | every tensor of the file on the device | 17.62 GB |
| Global caches | 8 slots x keys and values x 262,144 positions x 8 heads x 72 bytes | 2,415,919,104 |
| Windowed caches | 40 slots x 2 x 4,096 positions x 8 heads x 72 bytes | 188,743,680 |
| Caches together | | 2.60 GB |
| Prompt scratch | planned at 480,000 bytes per pass token (2,048 tokens: 0.98 GB); measured: 0.58 GB of stream/projection rows plus the grouped-expert rows | about 1 GB |
| Kept free | pipelines, attention chunk parts, driver | 0.54 GB |

`MemoryPlan` (in `inkling_vulkan.rs`) puts every weight and cache row on the first device and takes the largest pass
of 2,048 / 1,024 / 512 / 256 tokens that fits beside them; a context whose weights and caches do not fit is refused
with these figures (the runtime never moves cache rows to system memory). On the RX 7900 XTX (25.73 GB reported free)
262,144 positions load with passes of 2,048. By the same arithmetic 524,288 positions need 5.02 GB of caches (fits
with 2,048-token passes on that card; not loaded or measured) and 1,048,576 need 9.85 GB (refused on a 24 GB card).
The unit tests `caches_at_262144_positions` and `the_plan_takes_the_largest_pass_that_fits_and_refuses_what_cannot`
hold this arithmetic.

Measured load (2026-11-21, `lexi-engine --backend vulkan -c 262144`, commit 199a3602): "weights 17.62 GB, caches 2.60
GB (262144 positions), scratch 0.58 GB (passes of 2048); loaded in 13.8 s".

## 6. Serving

```
lexi-engine --backend vulkan -m Inkling-2-Mini-NVFP4exp-Q8.gguf -c 262144 --host 127.0.0.1 --port PORT
```

- The chat completions endpoint `/v1/chat/completions`, streaming and not, with the file's tokenizer and chat template. The template
  prints `"}}"` inside an expression; the engine's template lexer ends a tag only outside string literals since
  2026-11-21 (before, the template failed to parse).
- One sequence at a time; prompts are handed to the runtime one pass at a time (a long prompt can be cancelled
  between passes). Refused on this runtime: other backends, plan-only, decisions, activation capture, embeddings,
  adapters, saved profiles, `--parallel` above 1.
- **Prompt reuse is off**: every request runs its whole prompt. The short convolutions keep only the last 3 rows of
  each slot's inputs, so the caches cannot be cut back to an earlier position; continuing exactly where the previous
  request stopped would be sound but is not implemented.
- The template does not read `add_generation_prompt`: the prompt ends after the last message and the model opens its
  own turn. It accepts `reasoning_effort` (template variable; default 0.9).
- The Panel lists the model when the engine's architecture report lists `inkling2_loop` (Vulkan lane).

## 7. Environment switches

| Switch | Where | Effect |
|---|---|---|
| `LEXI_INKLING_PASS=N` | server | prompt pass of N tokens (a multiple of 16, at most 2,048) instead of the memory plan's choice |
| `LEXI_INKLING_ATTN_CHUNKS=0` | runtime | single tokens walk all their keys in one workgroup per head (the kernel before 2026-11-21) |
| `LEXI_INKLING_ATTN_CORES=0` | runtime | prompt attention of global layers on the scalar kernel |
| `LEXI_INKLING_EXPERT_CORES=0` | runtime | prompt experts per (token, route) instead of grouped matrix products (slow; for checks) |
| `LEXI_INKLING_FAST_ROWS=0` | runtime | dense products of passes on the exact row kernels instead of the matrix-core Q8_0 kernel |
| `LEXI_INKLING_PROFILE=1` | runtime | waits after every stage and records device time per stage (slower; not a speed figure) |
| `LEXI_INKLING_CONTEXT=N` | runner | cache positions (default the longest sequence plus 512) |
| `LEXI_INKLING_CHUNK=N` | runner | tokens per prompt pass (default 256; 2,048 for speed runs) |
| `LEXI_INKLING_PROMPT_RUNS=N` | runner `bench` | prompt repetitions (default 2; the last is the warm one) |
| `LEXI_INKLING_KV=f32` | runner | unrounded cache rows, for checking the arithmetic only |

`GGML_VK_ALLOW_SYSMEM_FALLBACK=0` stays set for every run that loads a model.

## 8. Converting the vendor checkpoint

The checkpoint ships safetensors with 40 expert tensors NVFP4 (E2M1 values, an E4M3 scale per 16, a per-expert
amax and denominator), 8 MXFP8, the rest BF16 / F32, and no model code. llama.cpp 29b52d398 (build 12600, the first
with Inkling 2) converts it by decoding the experts to F32 and re-quantizing them: at 8 bits that file is 27.8 GB
and does not fit a 24 GB card. The patch at the end of this page (`llama.cpp-29b52d398-inkling2.diff`) adds three things:

1. `conversion/inkling2.py`: with `INKLING2_NATIVE_NVFP4=1` the NVFP4 experts are repacked into ggml NVFP4 blocks
   unchanged (gate and up rows de-interleaved into the fused tensor) and the per-expert factor goes into a `.scale`
   tensor; the products' inputs stay at full precision (`prec_a4` false) unless `INKLING2_A4=1`.
2. `src/llama-model.cpp`: the loop's extra cache slots share the physical layer's expert scale tensors. Without it
   llama.cpp runs passes 2 and 3 of the core with unscaled experts and produces garbage with this file (upstream
   does not hit it because its own conversion writes no scale tensors).
3. `src/llama-graph.cpp`: `LLAMA_NVFP4_ACC_F32` keeps F32 accumulation for NVFP4 products (diagnostic).

Conversion (the trunk type follows `--outtype`; the run that wrote the measured file used q8_0, its exact command
line was not recorded):

```
git -C llama.cpp checkout 29b52d398 && git -C llama.cpp apply llama.cpp-29b52d398-inkling2.diff
INKLING2_NATIVE_NVFP4=1 python3 llama.cpp/convert_hf_to_gguf.py CHECKPOINT_DIR --outtype q8_0 --outfile Inkling-2-Mini-NVFP4exp-Q8.gguf
```

The result: 744 tensors, 17.6 GB, architecture `inkling2_loop`. The same file runs in LexiEngine and in the patched
llama.cpp.

## 9. Reference and checks

The CPU reference (`crates/model-inkling`) is a port of llama.cpp 29b52d398's `inkling2` / `inkling2-loop` graph. It
reads the vendor checkpoint directly (experts decoded exactly) or, with `--gguf`, the converted file's weights:

```
cargo build --offline --locked --release -p lexi-engine-model-inkling -p lexi-engine-model-maxwell -p lexi-engine-server --features vulkan --example inkling_vulkan
inkling-reference CHECKPOINT_DIR IDS OUT [--gguf FILE] [--cache-4bit] [--inputs exact|fp4] [--last N] [--score BASELINE]
maxwell-compare BASELINE OTHER IDS        # KL, same top token and perplexity of two logits files for the same ids
```

Token files hold one sequence per line, comma-separated ids. Checks after a change of the runtime or its kernels:

| Check | Command | Must give |
|---|---|---|
| Arithmetic | `LEXI_INKLING_KV=f32 inkling_vulkan logits GGUF IDS OUT`, then `maxwell-compare REF OUT IDS` against `inkling-reference ... --gguf GGUF` | mean KL 0.00000 |
| Same prompt twice | `inkling_vulkan prefill GGUF IDS OUT` | "same prompt twice identical: true" |
| Second sequence after a reset | `inkling_vulkan logits GGUF IDS OUT` with two lines in IDS, compared row by row with each line run alone | equal |
| 4-bit accuracy | `inkling_vulkan logits` and `passes` on 2 x 512 tokens against the vendor-checkpoint reference, second halves (510 rows) | about llama.cpp's figure (0.0037) |
| Old and new kernels | the same command with `LEXI_INKLING_ATTN_CHUNKS=0 LEXI_INKLING_ATTN_CORES=0` | same generated tokens |
| GPU kernel tests | `cargo test -p lexi-engine-vulkan-ops --features vulkan --test maxwell_attn --test maxwell_hc --test qwen4exp_exact_rows` | pass (shared row kernels) |

The reference's `--inputs fp4` mode (4-bit inputs to the 4-bit experts, as the vendor requires) is a reading of the
checkpoint's quantization config; there is no vendor code to check it against, and it is not verified.

## 10. Measured (RX 7900 XTX 24 GB, RADV, i7-9700; 4-bit caches unless stated)

Accuracy against the exact CPU reference (vendor checkpoint, F32 weights as stored, F32 caches), text = a 2 x 512-token
document, the 510 rows llama-perplexity scores:

| Run | Commit, date | Mean KL | Median | Same top token |
|---|---|---:|---:|---:|
| LexiEngine single tokens | 2c0f15fe kernels, 2026-11-21 | 0.00385 | 0.00011 | 98.24% |
| LexiEngine prompt kernels (16-token passes) | 2c0f15fe kernels, 2026-11-21 | 0.00338 | 0.00009 | 99.22% |
| LexiEngine single tokens | 2ac529bd, 2026-11-20 | 0.00425 | 0.00009 | 98.24% |
| LexiEngine prompt kernels | 2ac529bd, 2026-11-20 | 0.00343 | 0.00010 | 98.82% |
| llama.cpp 29b52d398 + patch, `-ctk q4_0 -ctv q4_0` | 2026-11-20 | 0.00371 | 0.00007 | 98.82% |

Arithmetic (unrounded caches, against the reference computed from the same file): 48 tokens KL 0.00000 (top logits
equal to 7 digits); 1,024 positions one at a time with the split-key attention KL 0.00000, worst 0.000 (the earlier
single walk: 0.00002, worst 0.002), 2026-11-21.

Speed: see the numbers recorded for each commit in the table below. Single runs; "prompt" is the warm second prompt in
the process unless stated.

| Commit, date | Prompt 4,096 | Prompt 16,384 | Generation at 4,096 | Generation at 16,384 | Prompt 261,632 (first in process) | Generation at 261,632 |
|---|---:|---:|---:|---:|---:|---:|
| 2ac529bd, 2026-11-20 | 1,531 tok/s | 1,324 | 35.1 | 31.8 | 385.6 (678.5 s) | 11.0 |
| e2184ab5 (this version), 2026-11-21 | 1,676.4 tok/s | 1,568.9 | 39.9 | 39.0 | 791.0 (330.8 s) | 33.3 |

The 2c0f15fe kernels at 16,384 tokens (2026-11-21, development A/B in one session, single prompt per process): prompt
1,573.5 tok/s and generation 37.35 tok/s, against 1,409.8 and 32.69 with the earlier kernels switched back on; the 64
generated tokens identical.

llama.cpp 29b52d398 + patch on the same file and card (`llama-bench -ngl 99 -fa on -ctk q4_0 -ctv q4_0 -b 2048 -ub
512`, 2026-11-20, a disk copy running beside it): prompt 425 / 397 tok/s at 4,096 / 16,384, generation 25.4 / 25.0.
At 262,144 it loads (about 22.3-22.9 GB on the card plus 3.9-4.5 GB reported in system memory) but did not finish a
261,632-token prompt in 55 minutes (two passes, llama-bench) nor a 129,374-token prompt in 45 minutes (one pass,
llama-cli, `-c 131072`); no rate exists for it at depth.

## 11. Known limits (2026-11-21)

- Numerical accuracy is verified against the reference only at short context (up to 1,024 positions); at 16,384 the
  new and old attention kernels agree on 64 generated tokens. No retrieval check at depth has been run yet (the
  runner's `ask` mode is there for it).
- The draft head (`mtp.safetensors`) is not implemented: no definition of it exists outside the vendor's training code.
- The vendor's 4-bit inputs to the 4-bit experts are not implemented; the runtime uses binary16 (prompt passes) or F32
  (single tokens) inputs there. Not checkable against vendor code.
- Vision (the image tower) is not implemented.
- The 8 MXFP8 expert tensors are Q8_0 in the file (re-quantized by the converter), not on the vendor's grid.
- The model's thinking and its answer both arrive in `content`: its turn tokens (`<|content_thinking|>`,
  `<|end_message|>`, `<|message_model|>`, `<|content_text|>`) are special tokens that decode to nothing, and the
  server's reasoning split knows only `<think>` envelopes.
- One sequence at a time; no prompt reuse (section 6); 4-bit cache rows only (no 8-bit format).

## 12. The llama.cpp patch (`llama.cpp-29b52d398-inkling2.diff`)

Changes to llama.cpp (MIT) commit `29b52d398`; apply with `git apply`.

```diff
Patches to llama.cpp 29b52d398 ("model : Inkling 2 Mini", build 12600), MIT licensed upstream code, used to
convert Inkling-2-Mini with its experts on the vendor's 4-bit grid and to run that file as the comparison baseline.
Apply with: git -C llama.cpp checkout 29b52d398 && git -C llama.cpp apply llama.cpp-29b52d398-inkling2.diff
See ../runtimes/INKLING-2-VULKAN-20261121.md, section 8.

diff --git a/conversion/inkling2.py b/conversion/inkling2.py
index 63e73a6d5..599c864ed 100644
--- a/conversion/inkling2.py
+++ b/conversion/inkling2.py
@@ -12,6 +12,8 @@ import torch
 if TYPE_CHECKING:
     from torch import Tensor
 
+import os
+
 from .base import LazyTorchTensor, ModelBase, MmprojModel, TextModel, gguf, logger
 
 
@@ -158,6 +160,38 @@ class Inkling2Model(TextModel):
                 raise ValueError(f"Inkling2: {name}_scale: unsupported stored block shape {block}")
             if list(block) != config.get("weight_block_shape"):
                 logger.warning("Inkling2: %s: hf_quant_config.json weight_block_shape %s conflicts with stored weight/scale shapes %s/%s; using %s", name, config.get("weight_block_shape"), tuple(tensor.shape), ss, list(block))
+            if nvfp4 and os.environ.get("INKLING2_NATIVE_NVFP4") == "1":
+                # Local addition: keep the packed experts on their own grid. The 4-bit values and the E4M3 scale per
+                # 16 values are repacked into ggml's NVFP4 blocks unchanged; the per-expert factor amax / denominator
+                # goes into the per-expert scale tensor the MoE step applies.
+                amax_t, den_t = (LazyTorchTensor.to_eager(self.model_tensors[n]()) for n in companions[1:])
+                den = float(den_t.float().item())
+                packed = LazyTorchTensor.to_eager(tensor).view(torch.uint8)
+                scales = LazyTorchTensor.to_eager(scale_tensor).view(torch.uint8)
+                if bool(((scales & 0x80) != 0).any()) or bool(((scales & 0x7F) == 0x7F).any()):
+                    raise ValueError(f"Inkling2: {name}_scale: negative or NaN E4M3 scale, cannot keep as unsigned")
+                blocks = []
+                for e in range(experts):
+                    w, sc = packed[e], scales[e]
+                    if w13:
+                        # stored rows alternate gate and up; the fused tensor holds the gate rows, then the up rows
+                        w, sc = torch.cat([w[0::2], w[1::2]]), torch.cat([sc[0::2], sc[1::2]])
+                    raw, _ = self._nvfp4_pack(w, sc)
+                    blocks.append(raw)
+                merged = np.stack(blocks, axis=0)
+                target = name.replace(".w13_weight", ".gate_up_proj").replace(".w2_weight", ".down_proj")
+                new_name = self.map_tensor_name(target, try_suffixes=()) + ".weight"
+                logger.info(f"Repacked {new_name} natively as NVFP4, shape [{experts}, {rows}, {cols}]")
+                self.gguf_writer.add_tensor(new_name, merged, raw_dtype=gguf.GGMLQuantizationType.NVFP4)
+                self._write_scales_tensor(new_name.replace(".weight", ".scale"), [float(a) / den for a in amax_t.float().tolist()])
+                # Inputs of these products stay at full precision unless INKLING2_A4=1 (4-bit inputs in the backend
+                # gave garbage with this file on Vulkan, 2026-11-20).
+                if os.environ.get("INKLING2_A4") != "1":
+                    self._prec_a4[new_name] = False
+                del blocks, merged
+                for n in [name] + required:
+                    del self.model_tensors[n]
+                continue
             amax = denominator = None
             if nvfp4:
                 amax, denominator = (self.model_tensors[n] for n in companions[1:])
diff --git a/src/llama-graph.cpp b/src/llama-graph.cpp
index 269b920fb..833696ca8 100644
--- a/src/llama-graph.cpp
+++ b/src/llama-graph.cpp
@@ -1897,7 +1897,7 @@ ggml_tensor * llm_graph_context::build_lora_mm_id(
 
     prec_policy.apply(res);
 
-    if (w->type == GGML_TYPE_NVFP4) {
+    if (w->type == GGML_TYPE_NVFP4 && getenv("LLAMA_NVFP4_ACC_F32") == nullptr) {
         ggml_prec_set_acc(res, GGML_PREC_BF16);
     }
 
diff --git a/src/llama-model.cpp b/src/llama-model.cpp
index 4c77f6f68..0971c27a5 100644
--- a/src/llama-model.cpp
+++ b/src/llama-model.cpp
@@ -2006,6 +2006,19 @@ bool llama_model_base::load_tensors(llama_model_loader & ml) {
                 layer.nextn.shared_head_head_in_s = create_tensor(tn(LLM_TENSOR_NEXTN_SHARED_HEAD_HEAD, "input_scale", i), {1}, TENSOR_NOT_REQUIRED);
             }
         }
+
+        // local fix: cache slots that share a physical layer's expert tensors (looped models) were copied before
+        // the scales above were loaded, and no scale tensor carries their slot index: share the scales as well
+        for (int i = 0; i < n_layer_all; ++i) {
+            for (int j = 0; j < i; ++j) {
+                if (layers[j].ffn_down_exps && layers[j].ffn_down_exps == layers[i].ffn_down_exps) {
+                    if (!layers[i].ffn_up_exps_s)   { layers[i].ffn_up_exps_s   = layers[j].ffn_up_exps_s; }
+                    if (!layers[i].ffn_gate_exps_s) { layers[i].ffn_gate_exps_s = layers[j].ffn_gate_exps_s; }
+                    if (!layers[i].ffn_down_exps_s) { layers[i].ffn_down_exps_s = layers[j].ffn_down_exps_s; }
+                    break;
+                }
+            }
+        }
         // output scales
         if (output) {
             // weight scale
```
