# Panel benchmarks and evaluations

Use the **Measurement lab** (`/rust/bench/lab`) to start measured benchmark runs, calibrate noise, compare live endpoints, check endpoint behavior, review signed qualification evidence, measure context-depth curves, test held-out quality, plan model launches and run bounded engine jobs. The native navigation links to each workflow. **Statistics** (`/rust/statistics`) and **Evaluate** (`/rust/evaluate`) remain available for other reports; the old `/rust/bench` route is not required for the native controls.

Benchmark results are evidence, not a guarantee that a different workload will have the same performance. An idle host, known model artifact, exact execution backend, matching context and KV types, fixed seed, warmups, repeat counts, thermal and power conditions, and honest uncertainty are all part of a defensible comparison. Use **at least three repeats**, report the median and spread, include 95% confidence intervals when supported by the measurement owner, and explicitly report missing or inconclusive results. Never substitute zero for missing samples.

## Bench on a Lexi Engine instance (new in `990f5c8`, December 5, 2026)

The **Bench** tab measures Lexi Engine instances as it does llama.cpp ones: speed at several conversation depths
(how much text the model has already read) with a margin of error, an A/B comparison of the saved settings with a
candidate, and how many simultaneous conversations the instance serves within a time target. **Statistics** and the
depth curve read the engine's own measurements for Lexi Engine instances. A figure the engine does not report is
never shown as a number: **Statistics** lists it under **Figures this engine does not report** with the reason.

Measured on version `ad31b74` with Qwen4-35B-A3B on a Radeon RX 7900 XTX: 99.5 tok/s written after a 45-token prompt and 89.8 tok/s after a 57,550-token prompt, 134.9 and 117.7 tok/s with the draft head, against 92.5 and 80.8 tok/s on llama.cpp b13023; the full table is on [LexiEngine: Qwen4-35B-A3B](LexiEngine-Qwen4) and [Benchmarks](Benchmarks).

### Engine timings

Lexi Engine times every request itself, on its own clock, in the same figures llama.cpp reports: how long it took to
read the prompt (**prefill**), how long it took to write the answer (**decode**), the time to the first token, and the
draft tokens offered and accepted. The figures come back in each answer's `timings`, in `/metrics` and `/slots`, and as
one `lexi-engine: request-timings` line per finished request in the instance log. A streamed answer is counted in
`/metrics` and `/slots` before the stream's closing `[DONE]` frame, so a reading taken the moment a stream ends
already includes it.

**Cached prompt tokens.** When a conversation continues, the engine takes the part of the prompt it has already read
from its cache instead of reading it again. Those tokens are reported apart (`cache_n`), and the prefill speed counts
only the prompt tokens actually processed, so a cache hit does not make prefill look faster than it is. Decode speed
is the tokens written divided by the writing time alone, without the time spent reading the prompt.

The Panel reads these engine timings everywhere it shows the speed of a Lexi Engine instance:

- **Status** and **Statistics**: the recent requests with their prefill and decode speed, cached tokens and time to
  the first token, and the decode, prefill, draft acceptance and context-depth distributions. A prefill rate counts
  only prompts of more than 200 processed tokens. The last request's decode, prefill and acceptance figures are
  rounded to two decimals, like the medians beside them.
- **Statistics of a stopped instance**: when the instance is not running, **Statistics** reads the records of its last
  run from the instance log, so the figures of that run stay visible after a stop.
- **Depth curve**: the decode and prefill speed at each depth. A run states its basis; with an engine build that does
  not time its phases the page says the figures are tokens written over the whole request time. The depths offered
  by default fit within the instance's saved context: those of 8k, 32k, 128k and 240k that a run can reach, and the
  deepest point the context allows in place of the rest (an 8,192-token context offers 1,792 and 7,424).
- **Bench**: the decode speed and the prefill phase over the processed tokens; the time to the first token and the
  turn time stay the ones the client sees. A run states whether its figures are engine timings, client timings, or
  both.
- **Workload**: each finished request from the instance log, with its cached tokens and time to the first token.
- **Monitor**: decode and prefill speed from the engine's timed counters.
- **GPU Tune** (on **Power and hardware**): the GPU benchmark and **Apply and test** run on a Lexi Engine instance as
  well as on llama.cpp, through the engine's own text streams, and take its timings; the result line names Lexi Engine
  and its cache setting.
- **Optimize**: the speed of every trial (see [Panel Optimizer](Panel-Optimizer)).

## 1. Live benchmark runs, calibration and traffic

Open **Benchmark runs** (`/rust/bench/runs`) to read the active bench job, saved run IDs, traffic noise and calibration measurements. The first owner snapshot is server-rendered. While the tab is visible, a small read-only module refreshes benchmark, traffic and calibration JSON about every six seconds; **Refresh owner snapshots** works without scripting. A refusal, missing instance or unmeasured sample remains an error or missing observation, never a fabricated speed number. Existing run records link to `GET /api/bench/run?id=...`; administrators can also enter a known run ID in **Read saved run in Panel**.

Administrators must check **I confirm the host is ready and authorize this action** on each mutation. **Instance ID** can be empty to select the active instance, or explicitly identify a live instance. **Depth preset** is `quick` or `workload`, **Samples per depth** is 2–10, **Decode tokens** is 16–1024, and **Decision margin (%)** is 0.2–50. The seven actual owner jobs are:

- **Profile current settings**: measures without requesting a restart; optional **Sampled-acceptance runs** 0–20.
- **Calibrate identical settings**: 2–24 blocks; **Restart between blocks** explicitly allows an interruption and must be used only with an idle instance.
- **Compare saved settings with a candidate**: enter a separate `KEY=value` per line. This job requires an allowed server restart to switch settings and restore the saved configuration; it does not silently persist candidate settings.
- **Measure concurrent request goodput**: provide unique stream counts (1–32), a context depth (512–262144 tokens, or a whole-number `k` suffix), maximum first-token delay and minimum decode tokens/s. On an instance that serves one request at a time (`PARALLEL` 1), the stream count offered is 1, with the note "This instance serves one request at a time; more streams wait in line."
- **Measure reading and writing at long prompts**: reads a prompt of about 57,500, 130,000, 250,000 and 504,000 tokens (the sizes named 64k, 128k, 256k and 512k) and writes 256 tokens after each. For every size the table shows the prompt tokens, reading speed in tokens/s, the time to the first token, writing speed and how many tokens the engine drafted and accepted (0 / 0 is a run without the draft head; a writing speed with drafts is not a plain one), as medians; a size whose first trial takes over a minute is measured once. **Prompt sizes** names any of the four, separated by commas; left empty, every size the running context holds is measured, and a size it cannot hold keeps its row with the reason. Each prompt starts with a fresh number, so nothing is read from a stored prefix. No restart is requested.
- **Check recall of facts in long prompts**: plants ten facts at 5%, 15%, up to 95% of a prompt of each size and asks for all ten in one answer. The table shows how many came back exactly and names the ones that did not.
- **Check structured tool calls**: sends one hundred fixed requests. Ninety ask for an action that one of five tools performs, with every argument value stated; ten are questions where no call is the right reply. A request counts when exactly one call comes back that fits the tool's schema and carries every stated value. The table shows that count and each step toward it: one call, arguments that parse, schema, right tool, stated values, and the questions answered without a call.

The newest finished run of each of these three jobs is shown as a table at the top of the page, with its run ID and finish time. From a terminal the same jobs are `lexi-ctl benchmark run --kind longcontext`, `--kind recall` and `--kind calls`, with `--sizes 64k,128k` to name sizes and `--reps N` for the number of trials of the long-prompt job; `lexi-ctl benchmark status` returns the same tables under `release`.

**Translate an existing launch command** submits text only to the command-settings parser; it does not execute the supplied string. **Stop active benchmark** requests a safe stop. **Permanently delete run** requires an exact saved run ID and administrator confirmation. An incomplete run or a missing instance produces a real owner error. The backed routes are `GET /api/bench`, `GET /api/bench/traffic`, `GET /api/bench/calibration`, `GET /api/bench/run`, `POST /api/bench/start`, `POST /api/bench/stop`, `POST /api/bench/delete`, and `POST /api/params/from-cmdline`.

## 2. Endpoint behavior specification

Open **Endpoint checks** (`/rust/bench/specification`). **Available endpoints** uses `GET /api/compare/endpoints`; **Latest specification checks** reads `GET /api/engines/spec`. The administrator-only **Run endpoint specification checks** form populates checkbox IDs from the actual endpoint inventory. Select one or more eligible endpoints, approve the action and choose **Start specification tests** to reach `POST /api/engines/spec`. These check request, streaming and response behavior, not benchmark superiority. The owner rejects unavailable IDs and overlapping runs.

## 3. Qualification receipts and integrity

Open **Qualification** (`/rust/bench/qualifications`). **Existing evidence and sealed exports** displays the actual `GET /api/qualify` result with verification state. **Export original JSON** links to the owner's `GET /api/qualify/export?id=...` download, which only succeeds when a digest is present. Imported digest verification cannot independently prove who created a record, and is **not** a cryptographic signature or a release decision.

Administrators can **Compare sealed records** by entering two different IDs (`GET /api/qualify/compare` via the server-side handler), **Import and verify digest** by pasting a complete exported JSON object (`POST /api/qualify/import`, 2 MiB maximum), or **Permanently delete record** by exact ID (`POST /api/qualify/delete`). The owner checks imported seals and refuses invalid or edited receipts. No form repairs evidence or manufactures a passing qualification.

## 4. Fair benchmark comparison

1. Open **Fair benchmark comparison** (`/rust/bench/compare`). Review **Available endpoint IDs** and **Recent measured comparisons**.
2. In **Builds**, install the latest available upstream reference build and note its exact version. The comparison page does not download, update or attest the reference build for you. Match model bytes, quantization, backend, context window, cache policy and hardware before declaring a fair comparison.
3. Quiesce other workloads, use the same task set and output-token limit, and check both endpoints are reachable. Clear or control caches consistently. Keep the host power and temperature policy fixed.
4. Enter **Candidate endpoint ID**, **Reference endpoint ID**, **Task set**, **Repeated rounds (3 to 5)** and **Maximum output tokens**; check the authorization box and choose **Start paired comparison**.
5. For expanded tests, use **Compare multiple endpoints with hard requirements**. Choose up to eight live endpoint IDs; select the task set, score profile, 1–5 rounds, output limit, optional temperature, generated-task count and seed, or attention depths and tasks per depth. Optional hard limits reject endpoints below a minimum pass rate, decode speed or context capacity, or above a maximum first-token latency or error rate. No blank threshold is converted to a passing result.
6. Refresh **Recent measured comparisons** to view recent runs, or enter a saved ID in **Inspect a saved run** and choose **Read saved comparison** to inspect that run's JSON record. Use the owner-provided pass rates, latency, confidence intervals, identity fields, partial rows and errors. A nominal lead with overlapping uncertainty is *inconclusive*, not a win. **Stop comparison** takes a **Run ID** and stops at a safe boundary.

The live endpoint comparison routes are `GET /api/compare/endpoints`, `POST /api/compare/start`, `GET /api/compare/run`, and `POST /api/compare/stop`. The underlying endpoint owner pairs graded tasks and shuffles endpoint ordering across rounds. However, it does **not independently attest every launch option or artifact identity**. A same-model, same-quantization claim requires separately retained configuration evidence.

For a command-line head-to-head experiment, the engine also supports `lexi-engine bench lx35-llama-compare` with explicit model and binary paths, lane, context, tokens and depth settings. Its verification limits and output must be read separately from the Panel endpoint comparison; it is not automatically equivalent to it.

## 5. Decode depth curves

1. Start the desired instance and verify it is idle, including its active slots. Open **Decode depth** (`/rust/bench/depth`) and review **Existing depth curves**.
2. Set **Depths in tokens, separated by commas** (default `512,2048,8192`), **Repeated runs (3 to 10)** (default `3`), and **Decode tokens per depth** (default `128`).
3. Check the authorization box and choose **Start depth measurements**. Refresh to follow owner progress and read individual depth buckets. The owner refuses conflicting work and enforces its corpus/context limits.
4. Use **Stop current curve** when necessary. Treat partial results as partial, and compare long contexts against the same reference depth.

The routes are `GET /api/curve`, `POST /api/curve/start` and `POST /api/curve/stop`. Live traffic and calibration are on **Benchmark runs**. **Statistics** reports observed prefill, decode and context buckets; these are not artificial benchmark numbers.

## 6. Evaluation quality

1. Open **Evals** (`/rust/bench/evals`), then inspect **Evaluation capabilities** and **Evaluation history**.
2. For held-out task sets, supply **Candidate instance ID**, **Baseline instance ID**, **Held-out task JSON path**, **Repeat count**, **Seed**, and **Timeout (seconds)**; choose **Run task evaluation**. Both instances must be explicit and distinct. The form submits a background evaluation job and returns its job record; refresh history or use the existing jobs interface to check completion.
3. For perplexity and KL-divergence, supply **Candidate GGUF path**, **Baseline GGUF path**, **Perplexity executable path**, **Held-out corpus path**, and the same repeat/seed/timeout settings; choose **Run perplexity evaluation**. This path is CPU-bound and can require substantial disk for intermediate logits.
4. Look at the qualification result and interval before deciding whether a speed change is acceptable. A faster run with an unverified or regressed quality result must not be promoted solely for throughput.

Routes: `GET /api/evals/capabilities`, `POST /api/evals/run`, `GET /api/evals/history`.

## 7. Plan a model launch for this hardware

1. Open **Launch planning** (`/rust/bench/planning`) and read **Installed inference capabilities**. The capability inventory is `GET /api/inference/capabilities`.
2. Enter the **Absolute model path** in **Read-only model probe** and choose **Probe model**. This goes to `GET /api/inference/probe?path=...` and opens the JSON response. Check the recognized format, architecture, candidate runtimes and reasons a runtime may be unavailable.
3. With administrator access, enter **Absolute model path**, optional **Runtime ID**, **Requested context tokens** and optional **GPU layers** under **Preview launch command**; choose **Preview launch**. The result of `POST /api/inference/plan` is a proposed executable, argument array, environment and warnings. **It does not start the model.**
4. Under **Estimate GGUF fit on this hardware**, provide **Absolute GGUF model path**, **Backend**, **GPU memory per device (MiB, comma separated)**, **Available RAM (MiB)**, **CPU threads**, **Context tokens**, **Concurrency**, **Reserve GPU memory (MiB)** and **KV cache type**. Choose **Estimate fit** to call `POST /api/inference/tune-gguf`.
5. Read estimated KV size and VRAM headroom, warnings and launch parameters. Estimates use **values supplied in the form**, not an independently measured device reservation; verify actual available memory and start an instance through the normal instance workflow only after inspection.

These four inference routes have their original owners. The new forms neither invent a runtime nor bypass a route failure. This page works with no configured instance for capability and model inspection.

## 8. Engine command jobs

Open **Engine jobs** (`/rust/bench/tools`) as an administrator. The Panel runs **typed arguments**; it never accepts a shell command string or a user-supplied executable path. The service selects the installed engine executable. Each job has a persistent ID and status, a 15-minute execution limit, a combined 2 MiB output limit, and a readable output excerpt capped at 64 KiB per stream. If a job exits nonzero, times out, is cancelled or exceeds the output limit, the record reports that failure. Job outputs may contain sensitive information; they are not shown to viewers.

- **Benchmark local model**: **Absolute GGUF path**, **Depths (tokens)**, **Repeated runs** (3–10), **Decode tokens**; **Run engine benchmark** starts `lexi-engine bench --model ... --depths ... --n-gen ... --repetitions ... --output json` with warmup enabled by default.
- **Inspect topology**: optional **Refresh (yes or blank)**; **Inspect topology** starts `lexi-engine topology --json` with optional `--refresh`.
- **Preview lexification placement**: **Absolute GGUF path**, **Backend**, optional **Device IDs**; **Plan placement** starts `lexi-engine lexify-plan --model ... --json --backend ...` and optional `--devices`.
- **Quantize an artifact**: **Absolute GGUF source path**, **Target type**; **Start quantization** starts `lexi-engine quantize INPUT OUTPUT TYPE`. The destination is generated inside the private job folder; the source is unchanged. Verify quality before using the new artifact.
- **Capture activations (sensitive)**: **Local engine port**, **Absolute request JSON path**, **Absolute private operator-key file path**; **Start capture** starts `lexi-engine capture-activations --port ... --request ... --operator-key-file ... --output ...`. This requires a separately configured, authenticated local serving instance with activation collection enabled.

Every start needs explicit confirmation. **Saved engine jobs and output** lists recent results. To stop an active job, supply **Engine job ID** and choose **Request job stop**. Results persist on disk; a server restart can interrupt a running job, so verify the status before treating its output as complete. Engine-job routes: `GET /api/ux/bench/tools`, `POST /api/ux/bench/tools/start`, `POST /api/ux/bench/tools/stop`. The GET status route accepts an optional `id` query parameter.

## Controls and help text

Every native Bench control uses its registered tooltip. The table below is drawn from the same labels and explanatory text as the Bench feature registry.

| Control | Tooltip |
|---|---|
| Saved benchmark evidence | Shows the active benchmark and saved run records without fabricating missing measurements. |
| Traffic noise | Shows observed request variation and detection margins for real traffic. |
| Calibration receipts | Displays false-win tests and between-run uncertainty from saved calibration records. |
| Benchmark instance | Selects which model instance a benchmark request measures; an empty ID uses the active instance. |
| Depth preset | Chooses quick or observed workload context depths for this benchmark. |
| Repeated samples | Controls the number of independent samples taken at each depth. |
| Decode token count | Sets the number of generated tokens measured in each sample. |
| Decision margin | Sets the minimum practical percentage difference to distinguish benchmark results. |
| Profile active settings | Measures latency and decode on the current running configuration without planned restarts. |
| Calibrate benchmark noise | Measures identical settings in repeated blocks to estimate false-win rates. |
| Restart during calibration | Restarts the server between calibration blocks; an in-flight request may be interrupted. |
| Candidate launch changes | Parses candidate KEY=value settings without applying or persisting them. |
| Compare settings | Benchmarks saved launch settings against candidate settings and restores the saved configuration. |
| Concurrent streams | Selects the simultaneous request counts to measure; each count must be distinct. |
| Context per stream | Sets the context depth for the concurrent request benchmark. |
| First-token service target | Sets the maximum acceptable delay before the first generated token. |
| Decode service target | Sets the minimum acceptable per-stream decode speed. |
| Concurrent goodput | Tests request concurrency against explicit latency and throughput service targets. |
| Reading and writing at long prompts | Measures reading speed, time to the first token and writing speed at prompts of about 57,500 to 504,000 tokens on the running configuration, without restarts. |
| Recall of facts in long prompts | Plants ten facts in a long prompt and counts how many the answer gives back exactly. |
| Structured tool calls | Sends one hundred fixed requests and counts those answered with exactly one schema-valid tool call that carries every stated value. |
| Prompt sizes | Selects which of the 64k, 128k, 256k and 512k prompt sizes are measured; a size the running context cannot hold is listed with the reason. |
| Translate command settings | Extracts proposed settings from a supplied launch command without executing it. |
| Stop benchmark | Asks the benchmark worker to stop and preserves any completed evidence. |
| Delete benchmark evidence | Permanently removes a saved finished benchmark record and its snapshot folder. |
| Available endpoints for specification | Lists live local and remote endpoints eligible for behavior checks. |
| Endpoint specification history | Displays the latest checked behavior and differences across endpoints. |
| Run endpoint checks | Checks selected endpoints for supported request, streaming and response behaviors. |
| Qualification history | Lists recorded provenance and verification states without promoting unverified evidence. |
| Export qualification record | Downloads original saved evidence JSON by record ID without rewriting its seal. |
| Compare qualification records | Compares two saved evidence records using the qualification owner. |
| Import qualification JSON | Submits an exported record to the owner for integrity verification before it is stored. |
| Delete qualification record | Permanently deletes one saved evidence record; this cannot be undone. |
| Compare multiple endpoints | Measures selected endpoints with workload, scoring, uncertainty and hard-requirement controls. |
| Comparison hard limits | Disqualifies endpoints that fail explicit quality, speed, reliability or context requirements. |
| Measurement lab | Opens measured comparisons, depth curves, evaluations, launch planning and engine jobs. |
| Guided measurement tasks | Runs guarded benchmark, curve, model-planning and engine-job steps through their registered owners. |
| Fair comparison | Compares selected live endpoints with repeated, paired tasks; check versions, workload and uncertainty before deciding. |
| Inspect comparison run | Opens the original comparison record by its saved run ID, including observed uncertainty and failures. |
| Stop comparison | Asks the comparison worker to stop and preserves any recorded partial evidence. |
| Benchmark runs | Measures a live instance while it is idle; refresh to see run status and confidence intervals. |
| Statistics | Shows observed throughput and speed-curve buckets without turning missing observations into measurements. |
| Decode depth curve | Runs repeated decode measurements at selected context depths; requests need an idle running instance. |
| Stop depth curve | Stops the active curve at a safe boundary; partial measurements remain marked incomplete. |
| Evaluation | Measures held-out quality with repeated perplexity or task results, rather than claiming speed alone means quality. |
| Probe model | Inspects a server-side model path and reports recognized formats, runtimes and limitations without launching it. |
| Inference capabilities | Displays the runtime inventory that the planner can actually recognize on this installation. |
| Launch plan | Plans a command for the selected model and runtime; this preview never starts a server. |
| Hardware tuning plan | Estimates memory and launch settings for a GGUF model using hardware values you supply; no tuning is applied. |
| Engine job history | Shows real command status, bounded output and artifacts; a restarted worker may leave an interrupted record. |
| Cancel engine job | Requests termination of the selected running command; finished results and diagnostic output remain available. |
| Engine bench | Measures a local model at chosen depths with at least three repeated runs and JSON results. |
| Lexification plan | Inspects model placement candidates for a selected device without changing the model. |
| Engine quantization | Writes a new quantized artifact in the Panel job folder; the original source file stays unchanged. |
| Capture activations | Requests an authenticated, loopback-only activation capture and writes a private job artifact. |
| Paired quality comparison | Shows paired quality and latency receipts; missing provenance never becomes a promotion decision. |

For guided step-by-step work available directly in this area, open `/rust/bench/guides`, then choose **Profile and calibrate a running instance**, **Check behavior across endpoints**, **Review and compare qualification evidence**, **Benchmark fairly against the newest reference build**, **Measure a decode depth curve**, **Plan a model launch for this hardware**, or **Run a local engine benchmark**. These guides require administrator privileges; each step confirms prerequisites, substitutes only inputs actually referenced by the step into a typed request, checks the owner response, and offers undo only where an owner exposes a reversible action. Read-only inventory and manual review steps can be exercised without a model; a measurement step needs a real idle instance or endpoint and may legitimately fail. The shared guides index (`/rust/guides`) may also link to them when its runner is installed. You can also review [Panel Instances](Panel-Instances), [Panel Builds and Engines](Panel-Builds-and-Engines), and [Panel Fit Lab](Panel-Fit-Lab).
