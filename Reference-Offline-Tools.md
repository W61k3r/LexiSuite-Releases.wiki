# Offline tools of LexiEngine

34 programs that measure, convert and prepare models. They read and write files; a few ask a server that is already running. None of them opens a card or changes a served model.

Run one from the **Offline tools** page (`/rust/fit/tools`), with `lexi-ctl tools start`, or on the machine itself with `lexi-engine tools NAME`. `lexi-engine tools NAME --help` prints a tool's arguments.

| Tool | What it does |
| --- | --- |
| `loop-convert` | Turn a run of similar layers into one block passed several times |
| `teacher-pack` | Pack a teacher model's raw answers for distillation |
| `thinking-objective` | Replay the reasoning length objective on captured rows |
| `draft-refit` | Fit a draft head again after its model was tuned |
| `think-census` | Count reasoning, repeats and answers in transcripts |
| `think-eval` | Compare two served models on task packs: answers and reasoning length |
| `quality-ladder` | How close a served model stays to its reference as the context grows |
| `diffusion-eval` | Score a served diffusion language model against plain decoding on task sets |
| `media-bench` | Time a campaign of media requests against a local server |
| `media-eval` | Score pictures, sound and transcripts against a reference |
| `onnx` | Say what an ONNX model holds, take its weights out or write it again |
| `adapter-merge` | Write an adapter into a copy of its model and say what each tensor kept of it |
| `data-prepare` | Check training text and turn it into the model's tokens |
| `trace-factory` | Collect a served model's reasoning traces for training |
| `diffusion-convert` | Turn a diffusion language model's checkpoint into a GGUF file |
| `inkling-convert` | Turn an Inkling 2 checkpoint into a GGUF file laid out like an existing one |
| `inkling-fit` | Fit the 8-bit attention weights of an Inkling 2 file to sample text |
| `inkling-draft-pack` | Add the draft head to a copy of an Inkling 2 file |
| `inkling-vision-pack` | Add the picture encoder to a copy of an Inkling 2 file |
| `maxwell-quantize` | Make a Maxwell-V1-Flash GGUF file fitted to sample text |
| `inkling-train` | Train an adapter for an Inkling 2 file on the processor |
| `masked-train` | Train an adapter for a masked diffusion language model on the processor |
| `teacher-choice` | Compare a new adapter with the one that teaches now and say which should teach the next round |
| `draft-compare` | Compare measured drafting speed before tuning, after it and with the draft head fitted again |
| `outside-thinking` | How far a changed model drifts from its reference outside its reasoning |
| `load-bench` | Measure how fast a model file is read |
| `memory-plan` | Lay a model's weights, experts and cache out over a card and the machine's memory |
| `card-split` | Divide a model over several cards by their memory and read rate |
| `shards-merge` | Join the parts of a safetensors checkpoint into one file |
| `speech-parts` | Find the parts of a recording in which someone speaks |
| `denoise` | Take steady noise out of a recording |
| `speakers` | Say who speaks when, and name the speaker of each word of a transcript |
| `video-convert` | Say what a clip holds, or write it as another kind of file, larger or smoother |
| `media-fit` | Say how a picture, video or sound model fits on a card beside a language model |
