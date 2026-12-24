# Panel Fit Lab

Use **Fit lab** to inspect an existing GGUF, plan a smaller model for your chosen instance, calibrate it, reproduce a published layout, verify measured quality, and save an instance profile. The original source model is preserved. An estimate is not a memory measurement or a quality verdict.

Open **Fit** and choose **Open guided Fit lab: explain, plan, recipes and measured quality**. Choose **Guided tasks** (`/rust/fit/lab/guides`) to run either workflow one checked step at a time. The recipe task accepts published recipe JSON, imports it through the existing recipe route and lets you undo that specific import using its generated recipe ID. Manual build and verification steps remain explicit, confirmed actions. The native pages are **Explain and plan** (`/rust/fit/lab`), **Recipes and builds** (`/rust/fit/lab/recipes`) and **Quality and refusals** (`/rust/fit/lab/quality`). Mutating controls require administrator privileges; other roles see a read-only explanation. The separate model-surgery pages are not part of these workflows.

## Fit for a Lexi Engine instance (new in `990f5c8`, December 5, 2026)

*Quantizing* makes a smaller copy of a model by storing its weights with fewer bits, so it fits a card with less
memory at some cost in accuracy. When the selected instance runs on Lexi Engine, Fit uses the suite's own quantizer,
`lexi-engine-quantize`, which is installed beside `lexi-engine`; llama.cpp's tools are not needed.

- Fit lists the full-precision source files it can start from and says which formats the instance's runtime loads,
  so it never builds a file the instance cannot start.
- **Solve** plans against the card: it asks the engine's own planner (`lexi-engine plan --json`) what each candidate
  needs for the instance's context and cache type, and offers the candidates that fit. Nothing is loaded to plan.
- The build shows its progress and can be cancelled. The original file stays as it was, and the result appears in
  **Models**.
- **Space for a build.** The quantizer writes the new file directly, piece by piece, so a build needs free space in
  the models folder for the planned output file plus a 20 GB reserve that always stays free. When it starts without
  that much, Fit says how large the output is, the 20 GB reserve, the total, and how much is free.
- **Working memory.** The quantizer's plan states, for every tensor, the working memory its conversion holds, and for
  the whole build the largest of them, which tensor that is and how much a build may use: half of the memory
  available at that moment, at most `LEXI_FP_IMPORT_MAX_BYTES` (16 GiB by default). The plan always answers; a build
  whose largest tensor needs more is refused before it writes anything, with what to do: free memory, raise
  `LEXI_FP_IMPORT_MAX_BYTES`, or convert from a full-precision GGUF. Gemma 4 checkpoint tensors convert in pieces of
  256 MiB of rows.
- **A source of another model family.** **Solve** plans a source against the selected instance's own model. When
  the source is of another family (for example a Gemma 4 source and an instance that runs Qwen4), Fit says so, names
  both families and says what to do: select or create an instance that runs a model of the source's family, then ask
  again. The file can still be built.

Example: an instance on a 16 GB card cannot hold a model at 8 bits per weight; Fit plans a 4-bit version, shows that
it fits with the chosen context, and builds it. If `lexi-engine-quantize` is missing, Fit says to install it beside
`lexi-engine`.

## Fit a model to this GPU

1. On **Explain and plan**, open **1 · Check readiness** and **Prerequisites and sources**. Check that the original source and conversion tool are available. If they are missing, import the source and install a compatible converter first.
2. Under **2 · Explain any GGUF**, enter **Model GGUF path**, optionally choose **Full-precision source**, and press **Explain**. If no original source matches, inspect the tensor-format report and find the original revision before trying to replicate it.
3. Under **3 · Fit to a device**, review **Device budget** for the selected instance. Choose **Original model**, **Selected instance**, **Base format (auto or mix)**, **Keep free (MiB)**, **Context (0 = current)**, **Output format (auto or base)**, optional **MTP format** and **Embedding format**, and a **Goal** (with optional additional goals). Press **Plan**. The result includes saved plan IDs; candidate sizes and device fit remain estimates.
4. Under **4 · Review a plan**, pick **Saved plan** and press **Check plan**. Inspect disk capacity and warnings. For a calibrated recipe, first complete **5 · Calibrate importance matrix**: choose **Source GGUF**, **Selected instance**, **Reference** (Q8_0 or current instance) and optional **Calibration paths (comma-separated)**, plus **Max tokens** and **CPU threads**. Confirm, then press **Start importance matrix**. Alternatively supply **Matrix path** and **Source GGUF** to **Import calibrated matrix**, which validates compatibility before import.
5. Return to **4 · Review a plan**. Select **Saved plan**, enter **Output file name**, choose **Importance matrix** if necessary, and enter **CPU threads**. Check the confirmation box and press **Build plan**. Check **Active Fit job** for read-only, automatically refreshed progress; **Cancel Fit job** requests cancellation and does not guarantee a clean partial artifact.
6. Open **Quality and refusals**. Under **1 · Verify on this device**, choose **Candidate GGUF**, **Selected instance**, **Budget (quick or standard)** and **Curve depths**; confirm and press **Verify on device**. Serving may be interrupted by measurement.
7. Under **2 · Measure KL divergence**, supply **Candidate GGUF**, **Baseline GGUF**, **Perplexity binary**, optional **Held-out corpus (blank = bundled sample)**, **Context tokens**, **Chunks**, **Repeats**, and **Max perplexity increase**. Confirm and press **Measure KLD and perplexity**. Check **Evaluation history** for completed measured values, stability and the quality policy verdict.
8. Under **3 · Save candidate profile**, enter **Instance**, **Candidate GGUF path** and **Profile name**. Press **Save model profile**, then deliberately load and save the profile in **Parameters**. Saving a profile does not switch the running instance.

## Replicate a published recipe

1. Open **Recipes and builds**, expand **Saved recipes and formats** and read **importance matrix** requirements. When you have recipe JSON, use **Import recipe JSON**; when you have a supported published GGUF link, use **Published GGUF URL** and **Import layout**. Both save a recipe, not a quantized model.
2. For a local published GGUF, first use **Explain** with its matching full-precision source. Review the model's tensor sections and the generated recipe. Different source revisions can produce different weights even with the same recipe.
3. Under **3 · Check and replicate**, select **Saved recipe**, **Full-precision source**, optional **Base mix (blank = recipe)** and **Calibration matrix**, **Output file name** and **CPU threads**. Press **Check recipe**; review tensor agreement, warnings and disk availability. A mismatched or absent matrix can change the layout.
4. Confirm the write and press **Build recipe**. The job creates a new artifact; do not remove the original source. In **4 · Export or remove**, use **Recipe ID** and **Show recipe JSON** to inspect the saved recipe. **Delete saved recipe** permanently removes a saved recipe, not a built-in one.
5. Verify the new artifact against the source under **Quality and refusals** using a held-out corpus and measured KL divergence. Publish measurement conditions alongside the recipe to make any comparisons meaningful.

## Strict refusal check

Under **4 · Strict refusal check**, select **Instance**, **Refusal-prone prompts**, **Ordinary prompts**, and optionally **Include reasoning mode**. Confirm and choose **Check refusals**. Read **Strict refusal verdicts** rather than treating keyword matches or empty replies as strict refusals. The native page polls active check progress without sending any write action; refresh to see completed history. **Stop refusal check** requests a stop between prompts.

## Create a GGUF

The **Create a GGUF** card at the top of **Fit** makes a quantized GGUF from a full-precision GGUF in one step. Choose
the **Model** (a full-precision GGUF in its own folder under `models/src`) and the **Output preset**: **Balanced**
(Q4_K_M) or **Higher precision** (Q8_0, a larger file), then **Run**. It uses the standard quantizer mix without a
calibration matrix. **Advanced options** sets the output file name and the processor threads. The finished file
appears in **Models** under `fit`; the original file stays as it was. Without a CPU quantizer the card says to install
or select one in **Builds**, and without a full-precision GGUF it says what it needs.

## Measured quantization

**Measured quantization** (`/rust/fit/remake`) makes a Qwen4 model smaller on your own text. It fits each tensor in
several formats, chooses the formats for the size you ask for, writes the file and scores it against the original. A
build that was stopped carries on where it was. It starts from a file that is not quantized yet and takes hours.
From a terminal: `lexi-ctl remake`, or `lexi-engine-quantize qremake remake` on the machine itself.

## Checkpoint import

**Checkpoint import** (`/rust/fit/import`) turns a safetensors checkpoint of Qwen4 or another known family into one
GGUF file, or compares a GGUF file with the checkpoint it came from. It runs as a Fit job. From a terminal:
`lexi-ctl checkpoint`.

## Offline tools

**Offline tools** (`/rust/fit/tools`) runs the programs of `lexi-engine tools`: they measure, convert and prepare
models, as Fit jobs with the arguments you type. [Offline tools of LexiEngine](Reference-Offline-Tools) lists them.
Under LexiKernel the engine is built without the media parts, and six of the tools are not in it: `shards-merge`,
`speech-parts`, `denoise`, `speakers`, `video-convert` and `media-fit`. From a terminal: `lexi-ctl tools`.

## Compute kernels

**Compute kernels** (`/rust/nx-compute`) checks the engine's exact matrix kernels against a reference on your card and times
them beside the kernels that serve. It is a measurement only: answers never come from the exact kernels. The self-test
on the same page runs 21 fixed cases of the serving kernels twice and compares every byte; two saved results can be
compared, for example before and after a driver update. From a terminal: `lexi-ctl kernels`, or `lexi-engine bench nx`
with `selftest` or `memory` (how fast the card reads its memory).

## Abliterate models

Open **Fit**, then **Abliteration lab**. The first section, **Abliterate models**, lists every full-precision
model (a folder of `.safetensors` files) found in the models folder, the Fit folders and the model folders you
added, with a toggle beside each.

1. Turn on the models to abliterate.
2. Choose the **Direction file**. It says what to remove and is made for one model family; the section "Make a
   direction file" further down captures one from a running model or imports one. Without a direction file the
   buttons stay off and the page says why.
3. Choose where to **write the result**: each drive the Panel can write to is listed with its free space. On the
   drive that holds the models folder the result goes to `models/abliterated/`, where every model list finds it;
   on another drive it goes to `abliterated/` at the top of that drive. The page shows how much space the chosen
   models need.
4. Choose the **Method**. The first one works with any direction file. The two that also protect "keep" vectors
   need a direction file that carries them.
5. Choose **Check the plan**. Nothing is written: each row then says how many weight tables would change, or why
   that model cannot be done with this direction file.
6. Choose **Abliterate the selected models** and confirm. One copy is made at a time; keep the page open until the
   last one has started. Each row ends with where its copy was written, or with the reason it was not.

The original model is never changed: a result is a separate copy named `<model>-abliterated`. A result is a
candidate. Check it under **Review candidates** on the same page before using it.

A GGUF file cannot be edited this way. The page counts the GGUF files it found and lists them: to get an
abliterated GGUF, abliterate the full-precision model it was made from, then make the GGUF again with Fit.

## Controls and tooltips

The following text matches the Help markers shown next to native controls and the attached classic-tab selectors. All operations reuse the existing native API; a form confirmation is not a permission bypass.

| Feature ID | Control | Tooltip | Page | Native API |
| --- | --- | --- | --- | --- |
| `fit.readiness` | **Fit readiness** | Shows source files, available conversion tools and any missing prerequisites before planning. | `/rust/fit/lab` | `GET /api/fit/status`, `GET /api/fit/tools` |
| `fit.explain` | **Explain** | Reads a GGUF's tensor formats and explains its recipe; the source is not changed. | `/rust/fit/lab` | `POST /api/fit/explain`, `GET /api/fit/recipes` |
| `fit.source` | **Full-precision source** | Selects the original full-precision model used for planning and reproducible builds. | `/rust/fit/lab` | `GET /api/fit/status` |
| `fit.target` | **Target device** | Reads the selected instance's device budget; estimates are not a measured fit. | `/rust/fit/lab` | `GET /api/fit/target` |
| `fit.solve` | **Plan** | Creates candidate quantization plans without modifying the source model. | `/rust/fit/lab` | `POST /api/fit/solve` |
| `fit.plan-check` | **Check plan** | Checks a saved plan and its disk and conversion requirements before building. | `/rust/fit/lab` | `GET /api/fit/plan`, `POST /api/fit/check` |
| `fit.imatrix` | **Capture importance matrix** | Runs calibration to learn which weights matter; this uses compute and disk space. | `/rust/fit/lab` | `POST /api/fit/imatrix` |
| `fit.imatrix-import` | **Import importance matrix** | Checks tensor compatibility before copying an existing calibration matrix. | `/rust/fit/lab` | `POST /api/fit/imatrix/import` |
| `fit.plan-build` | **Build planned model** | Creates a new quantized model from a checked plan; existing source weights remain unchanged. | `/rust/fit/lab` | `POST /api/fit/build` |
| `fit.job` | **Fit job status** | Shows progress, errors and completion of the active Fit job. | `/rust/fit/lab` | `GET /api/fit/job`, `GET /api/fit/status` |
| `fit.cancel` | **Cancel Fit job** | Requests cancellation of the active Fit job; partial output may need review. | `/rust/fit/lab` | `POST /api/fit/cancel` |
| `fit.recipes` | **Saved recipes** | Lists built-in and imported layouts with their base format and calibration requirements. | `/rust/fit/lab/recipes` | `GET /api/fit/recipes` |
| `fit.recipe-import` | **Import recipe JSON** | Validates and saves a recipe without building a model. | `/rust/fit/lab/recipes` | `POST /api/fit/recipe/import` |
| `fit.recipe-layout` | **Import published layout** | Inspects a published GGUF layout and saves a matching recipe without downloading its weights. | `/rust/fit/lab/recipes` | `POST /api/fit/recipe/import-layout` |
| `fit.recipe-check` | **Check recipe** | Dry-runs the recipe against the source; confirms tensor formats and disk space without writing a model. | `/rust/fit/lab/recipes` | `POST /api/fit/recipe/check` |
| `fit.recipe-build` | **Build recipe** | Creates a new model from the selected recipe and source; the original is preserved. | `/rust/fit/lab/recipes` | `POST /api/fit/recipe/build` |
| `fit.recipe-export` | **Export recipe** | Saves a recipe as reusable JSON for another device or run. | `/rust/fit/lab/recipes` | `GET /api/fit/recipe` |
| `fit.recipe-delete` | **Delete saved recipe** | Permanently removes a saved recipe; built-in recipes cannot be removed. | `/rust/fit/lab/recipes` | `POST /api/fit/recipe/delete` |
| `fit.verify` | **Verify on device** | Runs a candidate through actual instance measurements; a prediction is not verification. | `/rust/fit/lab/quality` | `POST /api/fit/verify` |
| `fit.kld` | **Measure KL divergence** | Compares candidate and baseline token distributions on a held-out corpus using CPU evaluation. | `/rust/fit/lab/quality` | `POST /api/evals/run`, `GET /api/evals/history` |
| `fit.use` | **Save model profile** | Saves a candidate as an instance profile; loading and saving parameters are separate actions. | `/rust/fit/lab/quality` | `POST /api/fit/profile` |
| `fit.refusal` | **Strict refusal check** | Tests refusal-prone and ordinary prompts and records strict refusals separately from keywords. | `/rust/fit/lab/quality` | `POST /api/refusals/start`, `GET /api/refusals/status` |
| `fit.refusal-stop` | **Stop refusal check** | Requests the active refusal evaluation to stop between prompts. | `/rust/fit/lab/quality` | `POST /api/refusals/stop` |
| `fit.tools-select` | **Select converter** | Changes the installed conversion tool used for new fitting and format measurements. | `/rust/fit/lab` | `GET /api/fit/tools`, `POST /api/fit/tools` |
| `fit.benchmark` | **Measure formats** | Measures selected formats on the instance; the instance stops briefly during tests. | `/rust/fit/lab` | `POST /api/fit/bench` |
| `fit.convert` | **Convert other formats** | Creates a projector, image or audio model using conversion rules without changing the original. | `/rust/fit/lab` | `POST /api/fit/convert` |
| `fit.updates` | **Check source revisions** | Checks for newer source and converter revisions without downloading model weights. | `/rust/fit/lab` | `POST /api/fit/updates` |
| `fit.fetch` | **Fetch full-precision source** | Downloads and converts original weights; may consume substantial bandwidth and disk space. | `/rust/fit/lab` | `POST /api/fit/source` |
| `fit.cleanup` | **Remove Fit artifact** | Deletes the selected generated Fit file permanently after confirmation. | `/rust/fit/lab` | `POST /api/fit/delete` |
| `fit.factory` | **Plan or build other formats** | Plans memory and disk needs or builds a new model for a selected engine family. | `/rust/fit/lab` | `GET /api/factory`, `POST /api/factory/plan`, `POST /api/factory/start` |
| `fit.factory-check` | **Check factory output** | Checks a converted factory model for format errors and warnings. | `/rust/fit/lab/quality` | `POST /api/factory/check` |
| `fit.factory-measure` | **Measure factory output** | Measures CPU fidelity of a converted model against its source using selected chunks. | `/rust/fit/lab/quality` | `POST /api/factory/measure` |
| `fit.quantforge` | **Quant Forge** | Plans and runs constrained quantization with artifact validation, receipts and measured quality gates. | `/rust/fit/lab` | `GET /api/quantforge/capabilities`, `GET /api/quantforge/gsq/capabilities`, `GET /api/quantforge/gsq/runs` |
| `fit.quantforge-plan` | **Estimate Quant Forge storage** | Estimates workspace disk use before creating quantized candidates; not a free-space measurement. | `/rust/fit/lab` | `POST /api/quantforge/gsq/plan` |
| `fit.quantforge-start` | **Run Quant Forge** | Starts the native RCO and GSQ job after confirmation; writes a new output model. | `/rust/fit/lab` | `POST /api/quantforge/gsq/start` |
| `fit.quantforge-job` | **Inspect Quant Forge job** | Reads the selected Quant Forge job and its progress without changing it. | `/rust/fit/lab` | `GET /api/quantforge/gsq/job` |
| `fit.quantforge-spec` | **Inspect Quant Forge specification** | Reads the saved input and options for a Quant Forge run. | `/rust/fit/lab` | `GET /api/quantforge/gsq/spec` |
| `fit.quantforge-receipt` | **Validate Quant Forge receipt** | Checks a completed run's receipt and its generated output model. | `/rust/fit/lab` | `GET /api/quantforge/gsq/receipt` |
| `fit.quantforge-resume` | **Resume Quant Forge run** | Resumes a previously interrupted run only when its saved artifacts still match. | `/rust/fit/lab` | `POST /api/quantforge/gsq/resume` |
| `fit.quantforge-cancel` | **Cancel Quant Forge job** | Requests cancellation of the currently running Quant Forge stages. | `/rust/fit/lab` | `POST /api/quantforge/gsq/cancel` |
| `fit.quantforge-inventory` | **Inspect tensor inventory** | Reads a source model's tensors to prepare a quantization allocation. | `/rust/fit/lab` | `POST /api/quantforge/inventory` |
| `fit.quantforge-manifest` | **Write allocation manifest** | Writes the quantization allocation manifest to the selected local path. | `/rust/fit/lab` | `POST /api/quantforge/manifest` |
| `fit.quantforge-validate` | **Validate quantized artifact** | Checks the new model against its allocation manifest. | `/rust/fit/lab` | `POST /api/quantforge/validate` |
| `fit.quantforge-quality` | **Quant Forge quality gate** | Compares baseline and candidate evidence against a quality policy without changing the models. | `/rust/fit/lab` | `POST /api/quantforge/quality-gate` |
| `fit.plan-inspect` | **Inspect saved plan** | Loads a saved plan's estimates, tensor mix and warnings before building. | `/rust/fit/lab` | `GET /api/fit/plan` |
| `fit.fit-job-read` | **Inspect Fit job** | Loads a saved Fit job's detailed state and errors. | `/rust/fit/lab` | `GET /api/fit/job` |
| `fit.verify-pair` | **Verify a model pair** | Measures a candidate and its original using the same instance and evaluation conditions. | `/rust/fit/lab/quality` | `POST /api/fit/verify` |

## Additional native controls

**Converter selection and measurements:** On **Explain and plan**, select a conversion tool with **Use converter**; the choice applies to subsequent Fit jobs. **Measure formats** requires a specific selected instance, a source file, depths and at least one format. Confirm first: the measurement workflow interrupts the selected instance and restores it afterward. Measured format cards are shown above the measurement form. Saved plans can be opened with **Show plan details**; the job details form reads the same status owner used by the classic tab.

**Other model types and source maintenance:** Under **Convert projector, image or audio weights**, select **Kind**, **Input file**, **Format**, optional **Rules** and an **Output file name**, then confirm. **Check upstream revisions** performs a metadata check only. **Fetch source** downloads and converts full-precision model weights, and **Delete Fit artifact** permanently removes a selected generated file; each requires confirmation. Review available disk space and the reserve before any destructive or resource-intensive operation.

**Other engine formats:** Review **Supported families and finished artifacts**, then choose the full-precision source, device and recipe-specific options for ONNX, compressed-tensor or AutoRound outputs. **Estimate factory resources** reads planning results; **Build factory artifact** starts work only after confirmation. On **Quality and refusals**, **Check output** inspects a finished artifact and **Measure fidelity** compares it to its source using a selected number of chunks. A format check and a fidelity result answer different questions.

**Quant Forge:** The Quant Forge section on **Explain and plan** is backed by the existing native forms. Start with **Disk estimate**, then select **Native RCO/GSQ** only after reviewing the result and confirming. Use **Refresh job snapshot**, **View saved spec**, **Verify receipt and GGUF**, **Resume** or **Request cancellation** to manage a run. The advanced controls inspect the source tensor inventory, write an allocation manifest, validate the output and compare measurements through the quality gate. A storage envelope is an estimate, and a receipt is evidence to verify rather than a prediction of quality.

### Quant Forge on Inkling 2 (since version `3a376f8`)

Quant Forge runs on Inkling-2-Mini (`inkling2_loop`) sources. Use the full-precision conversion (attention and tables in BF16, experts as published in the vendor's 4-bit format, NVFP4) and a plain-text or JSONL calibration file. The published [Inkling-2-Mini-8Q-RCO-GPTQ](https://huggingface.co/Wa1k3r/Inkling-2-Mini-8Q-RCO-GPTQ) was made this way.

- **What is fitted:** the attention matrices (query, key, value, output, gate, relative-position and sink projections; on the four layers that see every position also the two convolution projections), 176 tensors, each with GPTQ against its recorded inputs.
- **The experts:** NVFP4 experts are copied as they are. Since version `cce75e0` the experts the source holds in 8 or 16 bits (layers 20 to 23) are items of the size search with two options, Q8_0 or NVFP4. A 4-bit fit of such a tensor is kept only when it lowers the score on the held-out window against plain rounding to 4 bits; otherwise the tensor is rounded. The token embedding and the output table are written as Q8_0 by plain rounding.
- **Target size:** the Inkling device runtime reads Q8_0 matrices and NVFP4 or Q8_0 experts. Give a target that admits every attention matrix as Q8_0 (about 16,900 MiB or more for Inkling-2-Mini). A smaller target makes the search choose another format for some matrices: that file does not load on the device, and the search report says so (`inkling_runtime_loadable: false`). Formats below 8 bits are not supported for this model's attention matrices in this version.
- **Time and disk:** calibration runs the engine's CPU reference over every window (a few minutes per 512-token window); the build of the published file took 7 minutes. A job needs about 24 GB of free space. The job resumes stage by stage; since version `cce75e0` a resume counts what the run has already written toward the space it needs.
- **Evaluation:** a held-out window is scored against the source's own distributions (pass: KL at most 0.02, same top token at least 95%). Since version `cce75e0` the score is taken with 4-bit key and value caches, the format the runtime keeps by default, and the score with unrounded caches is reported beside it. The published file scored 0.00214 and 99.02% with unrounded caches (version `3a376f8`).
- **What to expect:** at 8 bits the gain is small. Against a reference run of the published weights the fitted file scores KL 0.0014 with unrounded caches (plain rounding: 0.0018); with 4-bit caches, the default, 0.0055 against 0.0050, which is within noise.
- **Explain and plan** names NVFP4 on Inkling files.

**Paired verification:** Under **Verify original and candidate together**, select both existing files and confirm. This runs the same verification workload for each. Review the returned measured evidence before saving a profile.

## Common failure checks

- **Source missing:** check the original local GGUF before trying to plan or build.
- **Model revision or tensor mismatch:** use the exact matching source; imported layouts describe formats, not a promise of identical output bytes.
- **Not enough disk space:** free space or select a smaller candidate and run **Check plan** or **Check recipe** again.
- **Calibration unavailable:** rebuild without it only when the recipe permits; quality and tensor layout can change.
- **No recorded KLD:** run the separate held-out evaluation. Do not label a prediction or format estimate as a measurement.
- **Permission denied:** ask an administrator to complete build, profile and refusal actions.

Guided task definitions include **Fit a model to this GPU** and **Replicate a published recipe**. Open the Fit lab pages for the actual work and confirmations. No hardware result or quality value is supplied as a default.
