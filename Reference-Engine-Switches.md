# Engine switches

The 576 environment switches of LexiEngine that an operator can set for an instance. Set them on the instance's **Engine switches** page or with `lexi-ctl parameters switch-set`; they take effect at the instance's next start. Most are for measuring and development, and the defaults are the measured choice. A value outside the range given here is passed on with a warning.

The last column says whether a switch can change the model's answers; "not known" means nobody has compared them.

## Adapters

| Switch | What it does | Values | Default | Changes answers |
| --- | --- | --- | --- | --- |
| `LEXI_EF_LORA_ROWS` | Fused adapter rows (Inkling, Vulkan): 1 loads the attention adapters of an Inkling model, up to rank 256, in the fused row form. Off, each adapter keeps its own two steps. | 1 (on) or 0 (off) | 0 (off) | not known |
| `LEXI_QWEN4EXP_ADAPTER_FOLD` | Adapter term serving method (Vulkan): When set to 1, adapter q/k/v/o and shared-expert terms are folded into F32 copies of the packed matrices instead of being served beside them. This prevents changing adapters while serving. | 1 (on) or 0 (off) | 0 (off) | yes |

## Context and cache

| Switch | What it does | Values | Default | Changes answers |
| --- | --- | --- | --- | --- |
| `LEXI_CPU_LX44_KV_HEAD` | Reuse of prompt cache rows (processor): 0 stops the processor route from keeping the first rows of its packed cache for the next prompt. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_CUDA_ACTIVATION_CACHE` | Keep the 8-bit inputs of a step (CUDA): 0 makes the 8-bit form of an input again for every matrix that needs it. Saves a little card memory; slower. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_CUDA_DEFER_KV_FENCE` | Wait once a prompt, not once a pass (CUDA): 0 waits for the card after every pass of a prompt. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_CUDA_F16_CACHE_BYTES` | Card memory for 16-bit copies of weights (CUDA): The most bytes kept as 16-bit copies for the prompt kernels. 0 keeps none. | 0 to 1073741824 bytes | 1073741824 on RTX 20 cards, 0 on others | no |
| `LEXI_CUDA_INDEX_CACHE` | Check a row list once, hybrid Qwen3.5 (CUDA): 0 checks the row lists before every lookup. Slower. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_CUDA_INDEX_CACHE_VERIFY` | Check the kept row lists at start (CUDA): 1 tests the kept row lists on the card before serving and stops if they are wrong. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_CUDA_KV_CHUNK` | Write the context of a prompt pass at once (CUDA): 0 writes the keys and values token by token. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_CUDA_KV_CONVERT` | Kernel that turns the context into its stored form (CUDA): 0 leaves out this kernel. Cards from the RTX 20 generation on use it. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_CUDA_KV_DTYPE` | Stored form of the context, hybrid Qwen3.5 (CUDA): Q4_1 stores the context in 4 bits, about an eighth of the memory. The answer can change. A start that has no room for it is refused. | Q4_1 | 32-bit | yes |
| `LEXI_CUDA_PREFIX_EVICT_MISS` | Drop the stored prompt when a new one differs (CUDA): 0 keeps it. Only used when the server takes one request at a time. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_DEEPSEEK2_PREFIX_REUSE` | Go on from the stored prompt, DeepSeek (Vulkan): 0 reads every prompt from its first token. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_GAP35_WAIT_CACHE` | Wait for finished work only once (Vulkan): 0 asks the card again for work already known to be finished. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_GEMMA4_DRAFT_WINDOW` | Feed the draft model only its window, Gemma 4 (Vulkan): 0 feeds it every prompt row, also those older than it can look back. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_GEMMA4_KV_F16` | Context in 16-bit words, Gemma 4 (Vulkan): 0 holds the same rounded values in 32-bit words, which takes twice the memory. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_INKLING_WINDOW_CORES` | Matrix cores for layers with a window, Inkling 2 (Vulkan): 0 keeps those layers off the matrix cores. For cards with little shared memory. | 1 (on) or 0 (off) | 1 (on) | yes |
| `LEXI_MAXWELL_KV` | Maxwell cache place: Where the Maxwell model keeps its key and value cache: host (system memory) or device (the card). Unset or another value: chosen from free card memory. | host, device | Chosen from free card memory | no |
| `LEXI_MAXWELL_KV_TYPE` | Maxwell cache precision: Precision of the Maxwell model's key and value cache: q4 (the default), q8, or f16 (for measurement). Another value means q4. | q4, q8, f16 | q4 | yes |
| `LEXI_NEMOTRON_SLOTS` | Places for visiting experts, Nemotron-H (Vulkan): staged copies the experts over with a transfer instead. Try it when the card has no large memory window. | staged | written by the processor | no |
| `LEXI_PROFILE_WINDOW` | Steps between two lists of times: A list is printed each time this many steps have run. | 100 or more | 20000 | no |
| `LEXI_QWEN4EXP_CACHE_CELLS` | Shared cache pool (tokens, Qwen4): With several parallel slots, the slots share one attention cache of this many tokens instead of each holding a full context; 0 gives each slot its own. | 0 or more | 0 | no |
| `LEXI_QWEN4EXP_CACHE_GROW` | Growing attention caches (Qwen4, Vulkan): 1 gives the attention caches card memory as the conversation fills them, not all at the start. At long contexts more of the model then stays on the card and prompts are read in larger pieces. With one conversation at a time only; several at once hold their whole contexts. A number above 1 is the most tokens whose caches stay on the card. 0 holds the whole context from the start. | 0 or more | 0 (off) | no |
| `LEXI_QWEN4EXP_PROMPT_STATES` | Saved conversation points (Qwen4): Earlier points of a conversation kept in system memory, so an edited or regenerated last message is not read again from the start; 0 keeps only the latest. | 0 to 64 | 0 | yes |
| `LEXI_QWEN4EXP_PROMPT_STATE_GAP` | Least distance of saved prompt points (Qwen4): The least number of tokens between two saved points of one prompt. It counts only when LEXI_QWEN4EXP_PROMPT_STATES is above 0. | 0 or more tokens | 2048 | no |
| `LEXI_QWEN4EXP_PROMPT_STATE_MB` | Memory for saved conversation points (MiB): Most system memory the saved conversation points may take together. | 0 to 1048576 MiB | 2048 | no |
| `LEXI_QWEN4EXP_VERIFY_ROUTE_SLOTS` | Expert places written with the choice, Qwen4 (Vulkan): 0 writes them in a step of its own. Needs the quick choice of experts. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_VK_PAGED_SPLIT` | Attention split for the paged cache (Vulkan): 0 leaves the attention over the paged cache in one part, which is slow at long contexts. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_VULKAN_KV16` | Expanded context in 16 bits, DeepSeek (Vulkan): 0 holds the keys and values as 32-bit. The stored values are the same; 16 bits takes half the memory, so a context twice as long fits. | 1 (on) or 0 (off) | 1 (on) | no |

## Device and memory

| Switch | What it does | Values | Default | Changes answers |
| --- | --- | --- | --- | --- |
| `LEXI_AG1_DEVICE_TUNING` | Tuning by card for matrix-core kernels (Vulkan): 1 lets the engine set the matrix-core kernels by the maker of the card. | 1 (on) or 0 (off) | 0 (off) | not known |
| `LEXI_CUDA_HOST_EMBEDDING` | Word table in system memory (CUDA): 0 keeps the table of word vectors on the card (Qwen and Gemma route). On, it stays in system memory and only the rows in use are sent, which frees card memory. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_CUDA_MASK_DEVICE_ZERO` | Clear the attention mask on the card (CUDA): 0 also sends zeros from the computer. For timing comparisons. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_CUDA_POOL_CACHE_BYTES` | Freed card memory kept for reuse (CUDA, bytes): Most freed card memory kept for reuse when the engine runs on CUDA; empty keeps the engine's own amount (0 to 256 MiB, depending on how the model is loaded); above 1 GiB counts as 1 GiB. | 0 to 1073741824 bytes | The engine decides. | no |
| `LEXI_FLEET_DECISION_LISTENER` | Fleet decision listener: 1 opens the fleet decision listener; it also needs LEXI_FLEET_LISTENER_PEER, LEXI_FLEET_LISTENER_ADDR and the protected enrollment record. Another value is warned about at start and read as 0. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_GPT_OSS_CPU` | GPT-OSS on the processor: 1 serves GPT-OSS models on the processor on their own route, with a 32-bit cache; a cache type set for the instance is then not used. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_HOST_TIMELINE` | Print where each token's time goes on the computer: 1 prints one line a token for hybrid Qwen3.5 models. It hardly slows the run. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_HTTP_CLIENT_BODY_MIB` | Request bytes one address may have open: More lets one computer send larger uploads at the same time. A number under the largest request the server takes is raised to that. | 1 to 256 MiB | 64 | no |
| `LEXI_IMAGE_VULKAN_DEVICE` | Card for Qwen images (Vulkan): The Vulkan number of the card that draws pictures. | 0 or more | the first AMD card | not known |
| `LEXI_INKLING_LOADS_FIRST` | Load everything before adding, Inkling 2 (Vulkan): 0 loads as it adds in the norm, mix and controller kernels. Same sums in the same order. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_INKLING_TP_TRACE` | Print the experts of each token over several cards, Inkling 2 (Vulkan): 1 prints them, for comparing two runs. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_INKLING_TP_TRACE_DIR` | Folder for the router's inputs over several cards, Inkling 2 (Vulkan): Writes one file for each choice of experts, for comparing two runs. Grows quickly. | a path | none | no |
| `LEXI_LEXIOS_PLACEMENT` | Placement by LexiOS: 1 asks LexiOS at the start which device, how many threads and how much memory to use. A device or a memory budget set for the instance is kept. Without LexiOS it changes nothing. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_MEDIA_CARD_QUEUE` | Chat and pictures take turns on the card: 1 makes the text model and the picture, sound and video jobs of one engine use the card in turns, one chat step or one picture step at a time. Off, they run at the same time and slow each other down. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_MEDIA_MEMORY_PROFILE` | Measured memory for media jobs: 1 reserves the memory of a media job from its measured profile. It needs LEXI_MEDIA_CARD_QUEUE. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_MEM_TRACE` | Print the working memory of prompts (Vulkan): 1 prints one line for each prompt pass. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_MTP_RESUME` | Keep the draft head's state with a stored prompt, hybrid Qwen3.5 (Vulkan): 0 builds it again when a stored prompt is used. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_MUSA_DRIVER_API` | MUSA driver interface: 1 lets the MUSA backend open the vendor's driver library as well as its runtime library. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_NEMOTRON_EMBED` | Where the word table is kept, Nemotron-H (Vulkan): card keeps it in card memory. The file saves that memory at the price of one read a token. | card | the model file | no |
| `LEXI_NEMOTRON_HOST` | Experts on the processor, Nemotron-H (Vulkan): On, the processor computes the experts that are not on the card. 0 brings them to the card. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_PROMPT_POOL_KEEP` | Keep the working memory of prompts (Vulkan): 1 keeps it on the card after a prompt. The next prompt starts sooner; it can hold several GB. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_QWEN35_TP_DOWN` | Where the last product runs, hybrid Qwen3.5 (Vulkan): rank0 keeps it whole on the first card, split shares it. Sharing adds in another order. | rank0, split | rank0 | yes |
| `LEXI_QWEN35_TP_SHARES` | Share of each card, hybrid Qwen3.5 (Vulkan): Whole numbers, one for each rank, such as 3,1. A card with more gets more of the work. | a list separated by commas | even | not known |
| `LEXI_QWEN4EXP_DEVICE_ROUTING` | Device-side expert routing (Vulkan): Set to 0 to disable device-side routing and use the host-routed path. Both give the same bits; device routing avoids a host wait between blocks when all experts are cached. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_QWEN4EXP_EMBED_DEVICE` | On-device Q5_K embedding decode (Vulkan): When on, Q5_K embedding rows are decoded on the device, uploading packed rows instead of decoded streams. Set to 0 to decode on the host. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_QWEN4EXP_EMBED_FILE` | Where the word table is kept (Qwen4): 1 reads each row of the word table from the model file, 0 holds the whole table in system memory. auto holds it when the processor decodes its rows or the drive is a rotating or USB one. | auto, 0, 1 | auto | no |
| `LEXI_QWEN4EXP_MTP_FILE` | Draft block from another file (Qwen4): A model file whose draft block is used, for example one in a higher precision. The answers stay those of the main model. | a path | The model's own draft block | no |
| `LEXI_QWEN4EXP_MTP_HEAD_EXTRA` | Rare words the draft head also scores (Qwen4): Room for words of the text itself that lie beyond LEXI_QWEN4EXP_MTP_HEAD_ROWS, so that they can be drafted as well. More room takes more memory. | 0 or more words | 4096 | no |
| `LEXI_QWEN4EXP_MTP_HEAD_ROWS` | Words the draft head scores (Qwen4): How many words, from the start of the vocabulary, the draft head scores. Fewer is faster and keeps slightly fewer drafts; 0 means all. | 0 or more words | 65536 | no |
| `LEXI_QWEN4EXP_MTP_MIN_P` | Least probability of a draft (Qwen4): A probability from 0 to 1. Drafting stops at the first draft below it. The answers stay those of the main model. | text | 0 (no limit) | no |
| `LEXI_QWEN4EXP_MTP_PROBE` | Depth of the draft hit counter (Qwen4): 1 to 8 counts how often a chain of that many drafts stays right. It changes no answer and slows writing. | 0 to 8 drafts | 0 (off) | no |
| `LEXI_QWEN4EXP_MTP_STATS` | Draft round metrics logging: Set to 1 to print draft-round metrics (drafted, kept, emitted counts, per-round timing, per-position acceptance) every 50 rounds. Diagnostics only. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_QWEN4EXP_TP_TRACE` | File for the experts over several cards, Qwen4 (Vulkan): Writes the experts of every token to this file, for comparing two runs. A file with that name is written over. | a path | none | no |
| `LEXI_REL09_HOSTFIX` | Larger first choice for a prompt pass, hybrid Qwen3.5 (Vulkan): 0 goes back to 128 tokens a pass and the earlier way of moving data. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_REL21_LLAMA_RESIDENT` | Prompt rows kept on the card, Llama models: 0 goes back to the earlier way of reading prompts. Slower. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_VIDEO_OUTPUT_HOST_MIB` | Memory for making a video file: A video that needs more is refused before it is made. | 1 or more MiB | 2048 | no |
| `LEXI_VIDEO_OUTPUT_MAX_MIB` | Largest video file: A larger video is refused. | 1 to 512 MiB | 512 | no |
| `LEXI_VULKAN_HOST_EMBEDDING` | Word table in system memory (Vulkan): 0 keeps the table of word vectors on the card (Qwen and Gemma route). On, it stays in system memory and only the rows in use are sent, which frees card memory. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_VULKAN_PIPELINE_CACHE_DIR` | Graphics program cache folder: Folder where compiled graphics card programs are kept so the next start is faster; empty uses the user's cache folder. | a path | The engine decides. | no |
| `LEXI_VULKAN_UMA` | Weights read in place on shared memory (Vulkan): 1 lets a graphics unit that shares the system memory use the model file's pages directly, with no second copy. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_WIR_MISTRAL_PHI_CPU` | Mistral and Phi on the processor: 1 serves dense Mistral and Phi models on the processor, with a 32-bit cache; a cache type set for the instance is then not used. | 1 (on) or 0 (off) | 0 (off) | no |

## Diagnostics

| Switch | What it does | Values | Default | Changes answers |
| --- | --- | --- | --- | --- |
| `LEXI_QUALITY_SCORES` | Quality scores at given positions: Serve /v1/score, which the quality ladder tool reads the loaded model's own next-token probabilities from. Other requests wait while a score request runs. | 1 (on) or 0 (off) | 0 | no |

## Experts

| Switch | What it does | Values | Default | Changes answers |
| --- | --- | --- | --- | --- |
| `LEXI_DS_EXPERT_WORKERS` | Threads kept ready for experts, DeepSeek (CUDA): 0 computes the experts on the thread that asks for them. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_DS_HOST_EXPERTS` | Experts on the processor, DeepSeek (CUDA): 0 puts the experts on the card, as many as fit in what is left. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_EXPERT_K_FORM` | Q5_K and Q6_K expert kernel (Vulkan): staged goes through shared memory. Same bits. | staged | registers | no |
| `LEXI_EXPERT_K_STAGED` | Spare Q5_K and Q6_K expert kernel (Vulkan): 0 leaves out the kernel that goes through shared memory. Same bits. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_EXPERT_SWIGLU_AHEAD` | Expert weights loaded before adding (Vulkan): 0 adds as it loads. For IQ4_XS weights. Same bits. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_EXPERT_SWIGLU_FUSED` | Activation inside the expert kernel (Vulkan): 0 runs the activation as a step of its own. Slower. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_EXPERT_SWIGLU_ROWS` | Rows a subgroup in the joined expert kernel (Vulkan): How many rows one subgroup takes. | 1, 2, 4 | 1 | not known |
| `LEXI_EXPERT_TOKENS_SWIGLU` | Activation inside the expert kernel for several tokens (Vulkan): 0 runs it as a step of its own when several tokens are computed. Needs the one for single tokens on. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_EXPERT_WIDE_FORM` | Q4_K wide expert kernel (Vulkan): v4p2 gives a row two lanes, v4 one, wide is the kernel before. Same bits. | v4, v4p2, wide | v4p2 | no |
| `LEXI_INKLING_EXPERT_BALLOT` | Quick lookup of the experts, Inkling 2 (Vulkan): 0 never uses it, 1 for single tokens too. Same experts. | 0, 1 | for runs of several tokens | no |
| `LEXI_INKLING_EXPERT_BSHARED` | Expert inputs through shared memory, Inkling 2 (Vulkan): 0 reads the inputs of gate and up from card memory. Same sums. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_INKLING_EXPERT_CORES` | Matrix cores for the experts of prompts, Inkling 2 (Vulkan): 0 computes the experts of a prompt one by one. Slower; rounding differs. | 1 (on) or 0 (off) | 1 (on) | yes |
| `LEXI_INKLING_EXPERT_DOWN_BSHARED` | Down inputs through shared memory, Inkling 2 (Vulkan): 1 copies them first. Same sums; measured slower (4.38 against 3.19 ms a call). | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_INKLING_EXPERT_DOWN_PREFETCH` | Down weights loaded ahead, Inkling 2 (Vulkan): 0 loads the 4-bit weights of down only when they are used. Same sums. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_INKLING_EXPERT_FUSED` | Down and the sum over experts in one step, Inkling 2 (Vulkan): 1 joins them for a written token. Used only with 16-bit levels on. Same sums. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_INKLING_EXPERT_HALF` | 4-bit levels as 16-bit numbers, Inkling 2 (Vulkan): 1 turns the levels of single tokens into 16-bit numbers. Same values; the engine tests the card first. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_INKLING_EXPERT_LANES` | One row a lane for experts, Inkling 2 (Vulkan): 1 goes back to the earlier expert kernels. | 1 (on) or 0 (off) | 0 (off) | not known |
| `LEXI_INKLING_EXPERT_LEVELS` | How 4-bit levels are read, Inkling 2 (Vulkan): arith computes each level instead of looking it up. Same values. | arith | from a table | no |
| `LEXI_INKLING_EXPERT_ONE` | No search of the expert table for one token, Inkling 2 (Vulkan): 1 skips the search for gate and up. Same experts. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_INKLING_EXPERT_OUTER` | All inputs of a token loaded at once, Inkling 2 (Vulkan): 0 never does it, 1 for every run of up to 8 tokens. Same results; slower for runs of 8. | 0, 1 | for single tokens | no |
| `LEXI_INKLING_EXPERT_PREFETCH` | Expert weights loaded ahead, Inkling 2 (Vulkan): 0 loads the 4-bit weights of gate and up only when they are used. Same sums. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_INKLING_EXPERT_SHARE` | Tokens share the expert they both use, Inkling 2 (Vulkan): 0 reads the weights again for every token. Same sums. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_LKI_EXPERT_STREAM` | Expert stream: Counts, for each token, whether an expert came from the card, from memory or from the drive. Only an engine built with experts on the drive (the ssd-experts build option) reads it; the engine shipped with LexiSuite is not, so there 1 changes nothing. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_MAXWELL_EXPERT_CORES` | Matrix cores for experts, Maxwell (Vulkan): 0 keeps the experts off the matrix cores. Slower. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_MOE_SSD` | Experts from the disk: 1 lets a build with that part read experts from an SSD. The builds that are shipped do not have it. | 1 (on) or 0 (off) | 0 (off) | not known |
| `LEXI_NEMOTRON_FAR` | Experts in system memory (Nemotron-H, %): Share of the card's system-memory heap that holds experts which do not fit on the card; 0 turns this off. | 0 to 100 % | 70 | no |
| `LEXI_QWEN4EXP_AG_PORTABLE` | Force token-by-token processing (Vulkan): Set to 1 to disable batched prompt sweeps and process tokens one at a time. The sweep sums products in a different order, so tokens may differ at the bit level between the two paths. | 1 (on) or 0 (off) | 0 (off) | yes |
| `LEXI_QWEN4EXP_DISPLACE_AFTER` | Picks before an expert takes a place on the card: The score an expert needs before it may take the place of another one on the card. A higher number moves fewer experts. It changes where experts are kept, not the answers. | text | 1.5 | no |
| `LEXI_QWEN4EXP_EXPERT_TAIL` | Fused expert combine and inject (Vulkan): When on, the decode step folds the expert combine, shared add, and inject into one tail dispatch. Set to 0 to split them into three separate dispatches. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_QWEN4EXP_HALF_LIFE` | How fast old expert picks lose weight (Qwen4): The score of an expert halves after this many tokens. A higher number keeps experts on the card longer. It changes where experts are kept, not the answers. | text | 64 | no |
| `LEXI_QWEN4EXP_HOT_SWAP` | Keep busy experts on the card (Qwen4): When only part of the experts fit on the card: 1 moves an expert that decode picks clearly more often onto the card, between tokens; count only logs the misses; 0 does neither. Answers do not change. | 1, count, 0 | 1 | no |
| `LEXI_QWEN4EXP_HOT_SWAPS` | Expert moves per token (Qwen4): Most experts moved onto the card between two decode tokens; each move adds a little time to that token. | 0 or more | 4 | no |
| `LEXI_QWEN4EXP_HYSTERESIS` | Lead an expert needs to take a place on the card: How much higher the score of an expert must be before it takes the place of another one on the card. It changes where experts are kept, not the answers. | text | 0.5 | no |
| `LEXI_QWEN4EXP_NO_LOAN` | Prefer loan-free prompt chunk sizes: Set to 0 to restrict chunk selection to the same size as the original choice, only accepting it if it needs no loan. When on, the engine picks the largest chunk that fits without lending experts off the device. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_QWEN4EXP_PRELOAD` | Load all experts at start (Qwen4): When every expert fits on the card, load them all at start so no token waits for a disk read; off loads each expert the first time it is used. | 1 (on) or 0 (off) | 1 | no |
| `LEXI_QWEN4EXP_ROUTER_ROUTE` | Fused router and route dispatch (Vulkan): Set to 0 to compute the router and the route in two separate dispatches instead of one. The same logits and route are produced either way. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_QWEN4EXP_SPILL_ROUTING` | Route on the card with experts in system memory (Qwen4): When the card cannot hold every expert, the rest are read from system memory and routing stays on the card; 0 keeps the older path that routes on the host. Answers do not change. | 1 (on) or 0 (off) | 1 | no |
| `LEXI_REL22_MOE` | Experts of several tokens together (processor): 0 computes them one by one. The sums run in another order. | 1 (on) or 0 (off) | 1 (on) | yes |
| `LEXI_VULKAN_DUAL_EXPERTS` | Two experts in one kernel, DeepSeek (Vulkan): 1 computes an expert's gate and up in one kernel. Off because its bit test did not finish on a Radeon RX 7900 XTX. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_VULKAN_EXPERT_TILES` | Matrix cores for experts, DeepSeek (Vulkan): 0 keeps the lane kernels for the experts instead of the matrix cores. The matrix cores take 16-bit values, so rounding differs. | 1 (on) or 0 (off) | 1 (on) | yes |
| `LEXI_VULKAN_GROUPED_EXPERTS` | Gate, up and down of an expert in one kernel, DeepSeek (Vulkan): 0 runs the three weights of the experts as separate kernels. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_VULKAN_LANE_EXPERTS` | One row a lane for experts, DeepSeek (Vulkan): 0 goes back to one row for 32 lanes. Same sums to the bit; slower. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_VULKAN_PACKED_EXPERTS` | Experts of a layer in one buffer, DeepSeek (Vulkan): 0 uploads every expert in a buffer of its own. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_VULKAN_PREFETCH_EXPERTS` | Expert weights requested ahead, DeepSeek (Vulkan): 0 asks for the weights only when they are used. Same bits. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_VULKAN_SERIAL_EXPERT` | Serial expert kernel, dense and expert models (Vulkan): Used when the tiled expert kernel does not fit. 0 falls back to the ordinary kernel. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_VULKAN_STAGED_EXPERTS` | Expert weights staged in shared memory, DeepSeek (Vulkan): 1 copies the weights through shared memory first. Same bits, but about four times slower a call where it was measured. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_VULKAN_TILED_EXPERT` | Tiled expert kernel for Q4_K, dense and expert models (Vulkan): 0 falls back to the serial expert kernel, or to the ordinary one when that is off too. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_VULKAN_WIDE_EXPERTS` | Four lanes a row for a written token, DeepSeek (Vulkan): 0 keeps one lane a row. The same terms are added in another order, so the last bit can differ. | 1 (on) or 0 (off) | 1 (on) | yes |

## Other

| Switch | What it does | Values | Default | Changes answers |
| --- | --- | --- | --- | --- |
| `LEXI_CAMBRICON` | Cambricon accelerator libraries: 1 allows the engine to load the Cambricon vendor libraries for that accelerator; off, they are never loaded. | 1 (on) or 0 (off) | 0 (off) | not known |
| `LEXI_CPU_ARM_EF` | ARM vector paths: 1 lets an engine on a 64-bit ARM processor use its SVE and SVE2 instructions and the integer paths for expert rows. Rounding differs, so answers can differ. Without effect on other processors. | 1 (on) or 0 (off) | 0 (off) | yes |
| `LEXI_ENGINE_FAILOVER` | Failover serving lane: Reserved for taking over from a failed engine, which is not finished. With 1 the engine writes that it has no effect yet and serves as always. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_INDEXED_PARALLEL_LOAD` | Indexed parallel load: Reads a model file with several readers at once in the indexed loader. The engine's model start does not use that loader yet, so 1 changes nothing today. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_INKLING_BUS_SMALL` | Inkling small buffers in system memory: 1 keeps the Inkling token and step buffers in system memory, read by the card over the bus (the earlier layout). Off, they live on the card and are copied at the start of each pass. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_MODEL_IDENTITY_PATH` | Model identity file: An identity file the model file is checked against before it loads; the model is refused when the bytes do not match. Unset: no check. | a path | Not set (no check) | no |
| `LEXI_QAD_Q4K` | Q4_K encoder of dense training: candidate uses the faster Q4_K encoder when the qad-dense tool writes a file. It is read by that tool, not while serving. | candidate | The standard encoder | yes |
| `LEXI_QWEN4EXP_PROMPT_ARITH` | Qwen4 prompt arithmetic (Vulkan): Arithmetic of the Qwen4 prompt pass on Vulkan: exact, or rounded16 (16-bit rounded matrix path). Another value stops the start. | exact, rounded16 | exact | yes |
| `LEXI_QWEN4EXP_PROMPT_MATRIX` | Qwen4 rounded prompt matrix (older switch): Older switch: 1 means rounded16 prompt arithmetic when LEXI_QWEN4EXP_PROMPT_ARITH is unset. | 1 (on) or 0 (off) | 0 (off) | yes |
| `LEXI_REL12_SSM_SCAN` | Fused state-space scan: 0 turns off the fused chunked state-space scan; each token then goes through the step path. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_VK_DELTANET_SPLIT` | Split DeltaNet kernel (Vulkan): 0 turns off the split DeltaNet kernel of the Qwen3.5 Vulkan path. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_VK_GREEDY_WIDE` | Wide greedy sampling (Vulkan): 0 turns off the two-dispatch wide argmax used for greedy sampling on Vulkan. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_VULKAN_FAST_QUANT` | Fast quantized kernels (Vulkan): 0 turns off the fast quantized kernels used on cards with 32-lane subgroups (Qwen3.5 Vulkan path). | 1 (on) or 0 (off) | 1 (on) | not known |

## Pictures

| Switch | What it does | Values | Default | Changes answers |
| --- | --- | --- | --- | --- |
| `LEXI_AUDIO_GEN` | Music and sound generation: 1 registers the pipeline that makes music and sound effects from text. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_AUDIO_PROJ` | Audio projector file: The audio projector checkpoint used when LEXI_AUDIO_UNDERSTAND is 1; it is not read otherwise. | a path | Not set | no |
| `LEXI_AUDIO_UNDERSTAND` | Audio input: 1 lets chat requests carry audio, read through the audio projector file named in LEXI_AUDIO_PROJ, which 1 requires. Any value other than 0 or 1 stops the engine at start. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_CUDA_MEDIA` | Media graphs on CUDA only: 1 allows media graphs to run on a CUDA card within a set memory budget and with no step on the processor. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_DIFFUSION_DIT` | FLUX images on the processor: 1 turns on the FLUX image model on the processor reference path. It also needs LEXI_DIFFUSION_DIT_BACKEND=cpu, the model manifest and its memory budgets (developer switches), an engine built with media support, and no multi-model router or diffusion text models. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_DIFFUSION_DIT_BACKBONE_HOST_BYTES` | FLUX main model memory: System memory for the main FLUX model. Required when LEXI_DIFFUSION_DIT is 1. | 1 or more bytes | Not set | no |
| `LEXI_DIFFUSION_DIT_BACKEND` | FLUX backend: Where the FLUX model runs. Required when LEXI_DIFFUSION_DIT is 1, and cpu is the value it takes. | cpu | Not set | no |
| `LEXI_DIFFUSION_DIT_MANIFEST` | FLUX model manifest: The manifest of the FLUX model that LEXI_DIFFUSION_DIT serves. The start stops without it when that switch is 1; it is not read otherwise. | a path | Not set | no |
| `LEXI_DIFFUSION_DIT_MANIFEST_SHA256` | FLUX manifest checksum: The SHA-256 of the FLUX model manifest, checked before the model is read. Required when LEXI_DIFFUSION_DIT is 1. | text | Not set | no |
| `LEXI_DIFFUSION_DIT_RUNTIME_HOST_BYTES` | FLUX memory for everything else: System memory kept for the rest of the FLUX run. All FLUX memory settings together are reserved at the start. Required when LEXI_DIFFUSION_DIT is 1. | 1 or more bytes | Not set | no |
| `LEXI_DIFFUSION_DIT_TEXT_HOST_BYTES` | FLUX text model memory: System memory for the two text models of FLUX. Required when LEXI_DIFFUSION_DIT is 1. | 1 or more bytes | Not set | no |
| `LEXI_DIFFUSION_DIT_TEXT_TIMEOUT_SECONDS` | FLUX text time limit: The longest the text models of FLUX may take for one prompt. Required when LEXI_DIFFUSION_DIT is 1. | 1 or more seconds | Not set | no |
| `LEXI_DIFFUSION_DIT_THREADS` | FLUX threads: Processor threads for FLUX, at most as many as the machine has. Required when LEXI_DIFFUSION_DIT is 1. | 1 or more threads | Not set | no |
| `LEXI_DIFFUSION_DIT_VAE_ACTIVATION_BYTES` | FLUX picture decoder step memory: System memory for the values between the steps of the FLUX picture decoder. Required when LEXI_DIFFUSION_DIT is 1. | 1 or more bytes | Not set | no |
| `LEXI_DIFFUSION_DIT_VAE_HOST_BYTES` | FLUX picture decoder memory: System memory for the weights of the FLUX picture decoder. Required when LEXI_DIFFUSION_DIT is 1. | 1 or more bytes | Not set | no |
| `LEXI_DIFFUSION_DIT_VAE_SCRATCH_BYTES` | FLUX picture decoder work memory: System memory for the work buffers of the FLUX picture decoder. Required when LEXI_DIFFUSION_DIT is 1. | 1 or more bytes | Not set | no |
| `LEXI_DIFFUSION_LORA` | LoRA adapters for image models: 1 allows LoRA adapters on diffusion image models; off, they are not used. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_GEMMA4_PICTURE_TOKENS` | Tokens per picture (Gemma 4): How many tokens each picture takes; more shows finer detail and uses more context; empty uses the model's own setting. | 70, 140, 280, 560, 1120 | The engine decides. | yes |
| `LEXI_GEMMA4_TOWER` | Picture encoder location (Gemma 4): Where pictures are encoded: host uses the processor, device requires the card; empty uses the card when it has room. | host, device | The engine decides. | yes |
| `LEXI_GEMMA4_VISION` | Picture input (Gemma 4): Accept pictures in chat requests, using the vision file set as the projector. | 1 (on) or 0 (off) | 0 | no |
| `LEXI_GEN21_DIFFUSION_VULKAN` | Diffusion kernels on the card (Vulkan): 1 runs the matching steps of a diffusion graph directly on buffers held on the card. A step the media kernels take (LEXI_MED_VULKAN) stays with them. | 1 (on) or 0 (off) | 0 (off) | not known |
| `LEXI_IMAGE_EDIT` | Image editing: 1 registers the image edit model named in LEXI_IMAGE_EDIT_MANIFEST. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_IMAGE_EDIT_MANIFEST` | Image edit model manifest: The manifest of the instruction-trained image edit model. Required when image editing is on (the start stops without it); not read otherwise. | a path | Not set | no |
| `LEXI_IMAGE_UPSCALE` | Image upscaling: 1 registers the image upscale pipeline on a qualified backend; off, upscale requests are refused. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_INKLING_PICTURE_CELLS` | Picture cells per request (Inkling): Most picture cells all pictures of one request may take; empty allows what the context holds. | 1 or more | The engine decides. | no |
| `LEXI_MEDIA_SYNC_WAIT_SECONDS` | Media request wait: The longest a media request may wait for its result in one call. Unset, or outside 1 to 3600, means 900. | 1 to 3600 seconds | 900 | no |
| `LEXI_MED_JPEG` | Extended JPEG reader for every picture: 1 reads every JPEG with the extended reader. Off, the plain reader takes ordinary pictures and hands progressive and other forms to the extended one. | 1 (on) or 0 (off) | 0 (off) | not known |
| `LEXI_MED_VULKAN` | Media kernels (Vulkan): 1 lets picture, audio and video model graphs use the media kernels (attention, normalization) on a Vulkan card. | 1 (on) or 0 (off) | 0 (off) | not known |
| `LEXI_NATIVE_DIT` | Native diffusion transformer pipeline: 1 allows a diffusion transformer checkpoint to be registered as a text-to-image model on native stages. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_QWEN_IMAGE_VULKAN` | Qwen-Image graph lane (Vulkan): 1 allows the Qwen-Image graph lane on a Vulkan card. It also needs LEXI_QWEN_VULKAN_DEVICE, LEXI_QWEN_VULKAN_HOST_BYTES and LEXI_QWEN_VULKAN_VRAM_BYTES. The --image-backend vulkan option does not depend on it. | 1 (on) or 0 (off) | 0 (off) | not known |
| `LEXI_SDXL_PUBLISHED` | SDXL from published files: 1 reads the file given with --sdxl-bundle as the manifest of a published SDXL model; off, it is read as a local graph bundle. | 1 (on) or 0 (off) | 0 (off) | not known |
| `LEXI_TTS_CODEC` | Codec speech pipeline: 1 builds the codec speech pipeline; off, speech is unchanged. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_VIDEO_ENHANCE` | Video enhancement: 1 turns on video enhancement (upscaling and frame interpolation) when serving. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_VIDEO_H264_INTRA_DC` | Smaller MP4 files: 1 writes the plain gray areas of an MP4 picture in fewer bytes. The decoded picture is the same. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_VIDEO_INPUT` | Video in chat as pictures: 1 lets chat requests carry a video. The engine reads it as a series of still pictures, each with its time, so the model needs picture input. Off, a video part is refused. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_VIDEO_OUTPUT` | Make video files: 1 lets the engine write MP4 files from generated frames on the processor. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_VIDEO_RIFE_WEIGHTS` | Frame interpolation weights: The RIFE frame interpolation weights; a video request that asks for interpolation is refused without them. | a path | Not set | no |
| `LEXI_VIDEO_UNDERSTAND` | Video input: 1 lets chat requests carry video; off, a video part is refused. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_VOICE_NAME` | Voice of spoken conversations: The voice a spoken conversation answers in, as the speaking model lists it. | text | The speaking model's first voice | yes |
| `LEXI_VOICE_SESSION` | Spoken conversations: 1 lets a person talk to the text model and hear its answer, on the Speech page. It needs a loaded model that transcribes, a loaded model that speaks, and an access key. Speech is made on the processor: on 8 cores, 3 seconds of speech take about 17 seconds, so an answer is heard 10 to 20 seconds after the question. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_VOICE_THINKING` | Think first in spoken conversations: 1 lets the text model think before it answers in a spoken conversation. Where it does, it can stay silent for 10 seconds or more before its first sentence. 0 answers at once. Typed chats are not affected. | 1 (on) or 0 (off) | 0 (off) | yes |

## Sampling

| Switch | What it does | Values | Default | Changes answers |
| --- | --- | --- | --- | --- |
| `LEXI_CONSTRAINED_MASK` | Allowed tokens sent as a list: list goes back to a list of token numbers for each call, for comparisons. | list | a mask | no |
| `LEXI_GRAMMAR_CHECK_FIRST` | Check the pick before the mask: For answers that must follow a grammar and take the best token: the pick is checked first and the full mask is built only when it does not fit. 0 builds the mask every time. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_GRAMMAR_MAX_CLASS_CODEPOINTS` | Characters in one grammar class: A grammar whose character classes hold more is refused. Raise it for grammars with large alphabets. | 1 or more characters | 65536 | no |
| `LEXI_GRAMMAR_MAX_SYMBOLS` | Largest grammar (symbols): Most symbols a request's output grammar may expand to; a larger grammar is refused with a message naming this setting. | 1 or more | 16777216 | no |
| `LEXI_OM_FLASH_REASONING` | Thinking effort control (Qwen4): 1 allows a request to ask for control of how long a Qwen4 model thinks. Requests with tools or a set answer form are left alone. | 1 (on) or 0 (off) | 0 (off) | yes |
| `LEXI_OM_STEERING` | Steering while thinking: 1 allows a control vector made for thinking to act during a request's thinking. | 1 (on) or 0 (off) | 0 (off) | yes |
| `LEXI_OM_THINKING` | Readings inside the model while thinking: 1 allows chosen layers of a Qwen3.5 model to be read or steered during thinking. | 1 (on) or 0 (off) | 0 (off) | not known |
| `LEXI_THINKING_EXIT` | Early end of thinking: 1 allows a request to ask that thinking ends once probes show that the answer is settled. A request has to ask for it as well. | 1 (on) or 0 (off) | 0 (off) | yes |
| `LEXI_VK_PASS_SAMPLE` | Token choice in the same submission (Vulkan): 0 sends the choice of the next token as a second piece of work, with a second wait. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_VK_SAMPLER` | Kernel that chooses the next token (Vulkan): parallel-legacy uses the earlier parallel kernel. serial ranks all words in one lane and takes seconds per token on a large vocabulary. | serial, parallel-legacy | The compact parallel kernel | no |

## Service

| Switch | What it does | Values | Default | Changes answers |
| --- | --- | --- | --- | --- |
| `LEXI_AGENT_HTTP_COMPAT` | Requests from other agent programs: Serve the chat, Responses and Messages requests of other agent programs as they send them. What the engine does not do is left out and named once in its log, and the model list has the Messages form for a client that asks for it. Off, the engine's own checks apply. Tools always run in the client. | 1 (on) or 0 (off) | 0 | yes |
| `LEXI_BARRIER_DEBUG` | Print what each kernel writes (Vulkan): 1 prints the memory each kernel writes, as the engine reads it from the kernel. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_CHAT_TEMPLATE_JSON` | Tools in the chat template: How a request's tools are written into the chat template: reference writes them as the client sent them; engine keeps the earlier form, with which Qwen4 solved one agent task fewer than with reference (24 tasks). | reference, engine | reference | yes |
| `LEXI_CPU_PROFILE` | Time of each kind of step (processor): 1 adds up the time by kind of step and prints it with each request. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_CUT_TOOL_TAG` | Read tool calls with a cut opening tag: A model may leave out the start of a tool call's opening tag, so that the block begins with an equals sign and the function's name. On, such a call is read when it closes as a function and names a function of the request; it is marked as repaired. Off, such a reply stays text. | 1 (on) or 0 (off) | 0 | yes |
| `LEXI_DATA_CONTROL_TOKENS` | Control-token spellings in client text: How client text that spells one of the model's control tokens (a chat marker in pasted code, a web page or a tool result) is read: text reads it as plain text, so turns start and end only where the chat template puts them; parse makes it the real control token (the earlier reading). Prompts without such a spelling get the same tokens either way. | text, parse | text | yes |
| `LEXI_DEBUG_LOGITS` | Score log (Gemma 4, Vulkan): A file to which the eight best scores of every chosen token are added, so that two runs can be compared. It slows writing. | a path | Not set | no |
| `LEXI_DIAG_ENGINE_ERRORS` | Print the full reason of an error: 1 writes the inner reason to the engine's log. The client never sees it. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_DROP_LONE_THINK_CLOSE` | Leave out a stray end-of-thinking tag: 1 leaves a </think> tag out of an answer when the model writes it as a control token with no thought open. An answer that quotes the tag keeps it. 0 shows the tag as the model wrote it. | 1 (on) or 0 (off) | 0 | yes |
| `LEXI_DS_HOST_TIMING` | Time of the experts on the processor, DeepSeek (CUDA): 1 measures it and prints it. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_DUMP_TENSORS` | Print a summary of every step's result: 1 reads every result back and prints a line for it, for comparing layers. Very slow. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_ENGINE_CORS_ORIGINS` | Allowed browser origins: Web page addresses (exact http or https origins, separated by commas) allowed to call the engine from a browser; empty allows none. | a list separated by commas | The engine decides. | no |
| `LEXI_ENGINE_ERROR_DETAIL` | Full error details in the log: Write the full text of engine errors to the log, not only their class; clients never see it. | 1 (on) or 0 (off) | 0 | no |
| `LEXI_FIX17_CUDA_DIAG` | Print how often a token was sent again (CUDA): 1 prints the counts of recorded and repeated tokens. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_FLASH_NEXT_TEMPLATE` | Chat template for Flash-Next: Which chat template Qwen3.8 Flash-Next is served with: suite is the publisher's current one, which also takes a system message later in a conversation; file is the one in the model file. Requests both can write give the same prompt. | suite, file | suite | yes |
| `LEXI_FLEET_DECISIONS` | Decisions from a fleet peer: 1 asks for decision requests to be answered by an enrolled fleet peer. The engine writes a warning at the start and leaves it off, because it has no protected enrollment counter. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_GEMMA4_TOOLS` | Tools for Gemma 4 and MedGemma: How these models are given tools: template writes the tools, the calls made and their results where the model's own chat template puts them; generic keeps the earlier form, in which the model does not see the results of its calls. | template, generic | template | yes |
| `LEXI_HISTORY_THINKING` | Earlier thinking in tool requests: Whether the thinking a client sends back with an earlier answer is shown to the model again in requests with tools: on hands it to the chat template, which decides how much of it is kept; off leaves it out; auto is the default for the loaded model, off for every model today. | auto, on, off | auto | yes |
| `LEXI_HTTP_CLIENT_CONNECTIONS` | Connections per client address: Most connections one client address may hold open at once (4 to 256). | 4 to 256 | 32 | no |
| `LEXI_INKLING_PROFILE` | Card time by stage, Inkling 2 (Vulkan): 1 prints the time of each stage. It waits after every stage, so the run is slower. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_NEMOTRON_PROFILE` | File with the use of the experts, Nemotron-H (Vulkan): The engine reads from it which experts to put on the card first. | a path | in the cache folder | no |
| `LEXI_PROFILE_BYTES` | Bytes of each kernel with the times: 1 adds the bytes and the speed of card memory. Used only with the time of each step set to gpu. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_PROFILE_OPS` | Time of each step: gpu prints the time of each kernel on the card, 1 the time by kind of step, sync waits after every step to measure it. All of them slow the run down. | 1, gpu, sync | off | no |
| `LEXI_PROFILE_SHAPES` | Times by size of the work: 1 lists a kernel once for each size. Used only with the time of each step set to gpu. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_PROFILE_TOP` | Kernels in the list of times: How many are printed, slowest first. Used only with the time of each step set to gpu. | 1 or more | 14, by size 40 | no |
| `LEXI_QWEN35_LAYER_STATS` | Layer statistics (Qwen3.5): 1 logs statistics of every layer's output, for comparing two builds. It slows the model a great deal. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_QWEN4EXP_AG_BW_GBS` | Memory rate for the work report (Qwen4): The measured memory rate of the card in GB/s, a number above 0. With it the work report names the least time each expert product needs for its memory traffic. | text | Not set | no |
| `LEXI_QWEN4EXP_AG_PROFILE` | Expert decode-prefetch profiling output (Vulkan): Set to 1 to print a profiling summary of the expert decode-prefetch stage to stderr on each flush. Useful for diagnosing performance bottlenecks. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_QWEN4EXP_AG_TFLOPS` | Arithmetic rate for the work report (Qwen4): The card's plain 32-bit arithmetic rate in TFLOP/s, a number above 0. With it the work report names the least time each expert product needs for its arithmetic. | text | Not set | no |
| `LEXI_QWEN4EXP_AG_WORK_PROFILE` | Work report of the expert products (Qwen4): 1 writes one line per expert product with its weights, inputs and arithmetic. The experts are then chosen by the host, which slows writing. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_QWEN4EXP_LOAN_TRACE` | Prompt loan memory trace logging: Set to 1 to print device memory readings (budget, allocator blocks, VRAM and GTT use) at each stage of a prompt loan. Diagnostics only; no effect on output. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_QWEN4EXP_ROUTE_PROFILE` | Expert use profile (Qwen4): A file with how often each expert is used, by which the card's expert cache is first filled. none starts without a profile. It changes where experts are kept, not the answers. | a path | The built-in profile when it fits the model | no |
| `LEXI_QWEN4EXP_SWEEP_PROFILE` | Prompt timing (Qwen4): Writes how long the parts of a prompt pass take: stages for each stage, 1 for each stage and command, which is slower. | 1, stages | Off | no |
| `LEXI_QWEN4EXP_SYNC_EACH` | Wait after every piece of work (Qwen4): 1 waits for the card after each piece of work: much slower, for checking. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_QWEN4_RESULT_ENDS` | Ends of tool results as the model's encoder writes them (Qwen4): 1 gives the line break after a tool result to Qwen4 as a token of its own, as the model's published encoder does. 0 joins it with the line breaks at the end of the result. The text of the prompt is the same. | 1 (on) or 0 (off) | 0 | yes |
| `LEXI_REL11_TRACE` | Print the prompt attention that was chosen (Vulkan): 1 prints the sizes of each prompt pass. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_TEXT_TOOL_COMPAT` | Read tool calls written as text: When the engine's own reader finds no call in a reply, look for one in the textual forms some models write: Python call lists, JSON with single quotes or a trailing comma, special-token frames. A call is taken only when it names a function of the request; a repaired call is marked. Off, such a reply stays text. | 1 (on) or 0 (off) | 0 | yes |
| `LEXI_VULKAN_STEP_TIMINGS` | Card time of each step (Vulkan): 1 measures how long each step takes on the card and prints it. Needs a card with time stamps. | 1 (on) or 0 (off) | 0 (off) | no |

## Speculation

| Switch | What it does | Values | Default | Changes answers |
| --- | --- | --- | --- | --- |
| `LEXI_CUDA_MTP` | Draft head, hybrid Qwen3.5 (CUDA): 1 lets the draft head inside the model propose tokens that the model then checks. Works when a request takes the most likely token. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_GEMMA4_DFLASH` | Draft model beside Gemma 4 (Vulkan): A DFlash draft model file. It proposes several tokens at once and the main model checks each, so only the speed changes. Pictures that are attended both ways cannot be used with it. | a path | none | no |
| `LEXI_GEMMA4_DRAFT_PRUNE` | Skip rows the draft model does not need, Gemma 4 (Vulkan): 0 runs every layer on every row when a draft model is fed. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_GEMMA4_SPEC_TEST` | Rows of a checking pass in a test run, Gemma 4 (Vulkan): Writes with a drafter that is almost always wrong, to measure a checking pass of this many rows. Slower; only for measuring. | 2 to 8 | off | no |
| `LEXI_INKLING_DRAFT_ARGMAX2` | Draft token picked in two passes, Inkling 2 (Vulkan): 0 picks it in one group. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_INKLING_DRAFT_CM` | Matrix cores for the draft head, Inkling 2 (Vulkan): 0 keeps the draft head off the matrix cores. The model checks every draft, so only the speed changes. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_INKLING_DRAFT_FOLD16` | Draft table in 16 bits, Inkling 2 (Vulkan): 0 keeps it in 32 bits, twice the bytes for each draft. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_INKLING_LOOKUP` | Drafts from repeated text, Inkling 2 (Vulkan): 1 proposes the tokens that followed the same words earlier. The model checks them, so only the speed changes. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_INKLING_LOOKUP_MIN` | Shortest repeat that gives a draft, Inkling 2 (Vulkan): A longer one drafts less often and is right more often. Used only with drafts from repeated text on. | 3 to 64 tokens | 4 | no |
| `LEXI_INKLING_SPEC_POLICY` | How many drafts are checked at once, Inkling 2 (Vulkan): confidence stops where the draft head is unsure, fixed goes by the length of the context, adaptive by what was kept before. The model checks every draft. | confidence, fixed, adaptive | confidence | no |
| `LEXI_INKLING_SPEC_RUN` | Tokens in one checking pass, Inkling 2 (Vulkan): Fixes the length whatever the context. | 2 to 8 | 8, from 131072 tokens on 4 | no |
| `LEXI_INKLING_SPEC_TAU` | How sure the draft head must be, Inkling 2 (Vulkan): A number from 0 to below 1. The checking pass stops where the chance that all drafts hold falls under it. Used with the confidence choice. | text | 0.3 | no |
| `LEXI_MTP` | Load the model's draft head (Qwen3.5): 0 leaves the draft head of a Qwen3.5 model out of card memory; the model then writes without drafts. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_MTP_BACKFILL` | Fill the draft head's cache from the prompt: 0 leaves the cache of the draft head empty after a prompt, so that fewer drafts are kept at first. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_MTP_DRAFT_ROWS` | Words the draft head chooses from: How many words, from the start of the vocabulary, a draft is chosen from while the text stays among them. Fewer is faster; every draft is still checked. 0 means all. | 0 or more words | 65536 | no |
| `LEXI_MTP_PROBE` | Draft hit counter (Qwen3.5): 1 counts how often the draft head names the next token correctly and logs it. It changes no answer and slows writing. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_OM_MTP_MEASURE` | Draft acceptance log: 1 writes one log line per request with the drafts offered and kept at each depth. It holds no text of the request. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_QWEN4EXP_DRAFT_MIX_Q8` | Draft block weight format (Vulkan): When on, draft block weights are requantized to Q8_0 so the mix runs as two fused dispatches. Set to 0 to keep the stored format and run stage by stage instead. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_QWEN4EXP_DRAFT_MIX_TILES` | Draft mix kernel selection (Vulkan): When unset, row-based kernels are used for small token counts and tile kernels are selected automatically for larger counts. Set to 1 to force tile-based kernels for all draft-pass mixes. | 1 (on) or 0 (off) | 0 (off) | not known |
| `LEXI_QWEN4EXP_DRAFT_PAIR` | Fused draft-pair normalization (Vulkan): When on, a single fused dispatch handles draft-pair normalization when rows are contiguous. Set to 0 to fall back to separate copy and norm commands. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_QWEN4EXP_LOOKUP` | Suffix-lookup speculative drafting: Set to 1 to enable suffix-lookup drafting, which proposes candidate tokens from the sequence's earlier text instead of the draft block. The tokens returned are the trunk's either way. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_QWEN4EXP_MTP_WINDOW` | Draft cache window (tokens, Qwen4): How many recent positions the draft head's cache covers; a smaller window saves memory and only changes how many tokens each pass yields. | 1 or more | 32768 | no |
| `LEXI_QWEN4EXP_NGRAM_CHUNK` | Whole-chunk n-gram processing: Set to 0 to process n-grams per token instead of a whole chunk at once. The same bits either way. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_QWEN4EXP_NGRAM_DIRECT` | Direct per-row n-gram table reads: Set to 1 to read each n-gram table row directly per token instead of using cached bulk reads. The same bytes are read either way. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_QWEN4EXP_NGRAM_HOST` | Where the n-gram table is kept (Qwen4): 1 holds the n-gram table in system memory, 0 reads it from the model file. auto decides by the kind of drive and the free memory. | auto, 0, 1 | auto | no |
| `LEXI_QWEN4EXP_NGRAM_INLINE` | Inline n-gram row reads on decode: Set to 1 to read n-gram rows on the calling thread at the n-gram block instead of using reader threads from the start of the token. The same bytes are read either way. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_QWEN4EXP_ROWS_DRAFTS` | Conversations that draft at the same time (Qwen4): When several conversations are written in one pass, how many of them use drafts. Each one takes card memory for its drafts; 0 turns drafts off in such passes. | 0 or more conversations | 4 | no |
| `LEXI_SPEC_TIMING` | Print the time of drafts and checks: 1 prints the times of each checking pass. | 1 (on) or 0 (off) | 0 (off) | no |

## Speed paths

| Switch | What it does | Values | Default | Changes answers |
| --- | --- | --- | --- | --- |
| `LEXI_AG1_CUDA_WIDE_MMA` | Wide tensor-core tiles (CUDA): 1 uses the wide 16-bit tile kernel where the card has it. The engine tests it at start. | 1 (on) or 0 (off) | 0 (off) | not known |
| `LEXI_AG1_PORTABLE_DECODE` | Portable attention for written tokens (Vulkan): 1 uses the attention kernel that needs no special features of the card. | 1 (on) or 0 (off) | 0 (off) | not known |
| `LEXI_CPU_EXACT_FUSED` | Joined exact products (processor): 0 takes one block at a time. Same bits; slower. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_CPU_FAST_Q8` | Fast Q8 products (processor): 1 uses the faster kernel for Q8 weights. Rounding differs. | 1 (on) or 0 (off) | 0 (off) | yes |
| `LEXI_CPU_INT8_ACTIVATIONS` | 8-bit inputs for quantized weights (processor): 1 rounds the inputs to 8 bits before the products. Faster; the answer can change. | 1 (on) or 0 (off) | 0 (off) | yes |
| `LEXI_CPU_LX44_Q8_ROW` | Q8 products row by row (processor): 0 goes back to one block at a time. Slower. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_CPU_LX49_ATTN` | Prompt attention in two steps (processor): 0 goes back to one step. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_CPU_LX49_CHUNK` | Prompt tokens in one pass (processor): Smaller takes less memory; larger reads prompts faster. Some weight types always use 1. | 1 to 128 | 64 | not known |
| `LEXI_CPU_LX49_DOT8` | Tiled 8-bit products (processor): 0 multiplies without tiles. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_CPU_LX49_F16C` | 16-bit conversion by the processor: 0 converts 16-bit numbers in software. Slower. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_CPU_LX49_GEMM` | Prompt rows of Q8 weights together (processor): 0 multiplies the rows one by one. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_CPU_LX49_QUANT` | Fast rounding to 8 bits (processor): 0 rounds in plain code. Slower. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_CPU_MODE` | Fast sums outside the language models (processor): fast gives up the fixed order of adding for speed, in long jobs such as training. | fast | exact | yes |
| `LEXI_CPU_NEW_ATTENTION` | Newer attention (processor): 1 turns it on, 0 off. Same bits as the one before. | 1 (on) or 0 (off) | on, off inside LexiKernel | no |
| `LEXI_CPU_THREADS` | Processor threads outside the language models: For other work on the processor, such as training. The language models have their own setting. | 1 or more threads | every core | no |
| `LEXI_CUDA_ASYNC` | Work queued ahead (CUDA): 0 makes the engine wait for each piece of work on a CUDA card before it sends the next one: slower, for checking. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_CUDA_ATTENTION_COMPACT` | Compact attention kernel (CUDA): 1 uses the shorter attention kernel. | 1 (on) or 0 (off) | 0 (off) | not known |
| `LEXI_CUDA_ATTENTION_GROUPED` | Heads share their loads in attention, hybrid Qwen3.5 (CUDA): 0 keeps the earlier kernel with stored scores. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_CUDA_ATTENTION_LOOP_REGISTERS` | Sums of attention in registers, RTX 20 cards (CUDA): 0 keeps the sums in shared memory. Only cards of the RTX 20 generation use it. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_CUDA_ATTENTION_REFERENCE` | Reference attention kernels (CUDA): 1 uses the plain attention kernels instead of the tensor-core ones. For checking; slower. | 1 (on) or 0 (off) | 0 (off) | not known |
| `LEXI_CUDA_ATTENTION_REGISTERS` | Hand-written attention kernels for 128-wide heads (CUDA): 0 uses the compiled kernels instead. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_CUDA_CHUNK_RECYCLE` | Use working memory again from layer to layer (CUDA): 0 gives every layer of a prompt pass its own working memory, which takes more of the card. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_CUDA_COALESCED_SCORES` | Joined attention scores (CUDA): 0 keeps the scores kernel with separate loads. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_CUDA_COOPERATIVE_QUANT` | Tensor cores for quantized weights (CUDA): 1 turns the tensor-core kernels for quantized weights on, 0 off. When nothing is set the engine goes by the card. | 1 (on) or 0 (off) | on for RTX 20 cards, off for others | not known |
| `LEXI_CUDA_DECODE_GROUP` | Heads share their loads for a written token (CUDA): 0 keeps the kernel of one query head at a time. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_CUDA_DECODE_KEYS` | Keys one warp takes in the shared-load kernel (CUDA): Fewer spreads the context over more warps. The sums are cut elsewhere, so the last bit can differ. | 1 to 2048 | 16 | yes |
| `LEXI_CUDA_DELTA_REGISTERS` | Recurrent sums in registers, RTX 20 cards (CUDA): 0 keeps the sums of the recurrent layers in memory. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_CUDA_DELTA_SHARED` | Recurrent sums in shared memory, hybrid Qwen3.5 (CUDA): 0 keeps the sums of the recurrent layers in card memory. Same order of adding. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_CUDA_DRIVER_LIB` | CUDA driver file: Full path of the driver library to open instead of the system's. A path that is not a full one is reported and left out. | a path | the system's driver | no |
| `LEXI_CUDA_ELEMENT_GATHER` | Row lookup without a division, hybrid Qwen3.5 (CUDA): 0 keeps the general row lookup. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_CUDA_EXACT_ATTENTION` | Exact attention kernels, hybrid Qwen3.5 (CUDA): 0 uses the general attention kernels, which round in another place. | 1 (on) or 0 (off) | 1 (on) | yes |
| `LEXI_CUDA_EXACT_ATTENTION_VERIFY` | Check the exact attention kernel at start (CUDA): 1 runs a known case on the card before serving and stops if the answer is wrong. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_CUDA_F16_PACK_COMPACT` | Compact 16-bit copies (CUDA): 1 packs the 16-bit copies of the weights closely, 0 does not. | 1 (on) or 0 (off) | on for RTX 20 cards, off for others | not known |
| `LEXI_CUDA_F16_PREFILL` | 16-bit weights for prompts (CUDA): 1 reads prompts with weights and inputs rounded to 16 bits. Faster on some cards; the answer can change. | 1 (on) or 0 (off) | 0 (off) | yes |
| `LEXI_CUDA_F16_TILE` | 16-bit tiles on tensor cores (CUDA): 1 turns 32-bit and 8-bit weights into 16-bit tiles. The answer can change. | 1 (on) or 0 (off) | 0 (off) | yes |
| `LEXI_CUDA_F16_TILE_LDMATRIX` | Matrix loads for 16-bit tiles (CUDA): 1 loads the tiles with the card's matrix load, 0 value by value. | 1 (on) or 0 (off) | on for RTX 20 cards, off for others | not known |
| `LEXI_CUDA_F16_TILE_SCHEDULE` | Ordered steps for 16-bit tiles (CUDA): 1 uses the tile kernel whose steps are ordered for the card, 0 the plain one. | 1 (on) or 0 (off) | on for RTX 20 cards, off for others | not known |
| `LEXI_CUDA_F16_TILE_TOKENS` | Tokens of a 16-bit tile (CUDA): How many prompt tokens one tile takes. | 64, 128 | 128 | yes |
| `LEXI_CUDA_FLASH_TILE` | Tiled attention for prompts (CUDA): 1 uses the tiled attention kernel for prompts, 0 the earlier one. | 1 (on) or 0 (off) | on for RTX 20 cards, off for others | not known |
| `LEXI_CUDA_FLASH_VP` | Values on tensor cores in tiled attention (CUDA): 0 adds up the values without the tensor cores. Rounding differs. | 1 (on) or 0 (off) | 1 (on) | yes |
| `LEXI_CUDA_GREEDY` | Pick the best token on the card (CUDA): 0 leaves out the kernel that picks the most likely token on the card. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_CUDA_INDEX_BOUNDS` | Keep the bounds of row lists (CUDA): 0 reads the row lists back from the card to check them each time. Slower. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_CUDA_INT_MMA_ACTIVE_TILES` | Skip tiles without tokens (CUDA): 0 computes every tile of an 8-bit kernel, also those no token uses. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_CUDA_KEYS_PER_SPLIT` | Keys one warp takes for a written token (CUDA): Fewer spreads the context over more warps. The sums are cut elsewhere, so the last bit can differ. | 1 to 2048 | 16 on RTX 20 cards, 2048 on others | yes |
| `LEXI_CUDA_K_DP4A` | Byte products for K weights (CUDA): 1 uses the card's byte product for Q4_K to Q6_K weights, 0 does not. | 1 (on) or 0 (off) | on from the GTX 10 cards on | no |
| `LEXI_CUDA_K_GROUP` | Rows of K weights in groups (CUDA): 0 gives every row of a Q4_K to Q6_K weight its own threads. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_CUDA_K_MMVQ` | Written tokens with the K weight kernels (CUDA): 0 falls back to the general kernels for Q4_K and Q6_K weights. Slower. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_CUDA_MATVEC_MMA` | Tensor cores for a written token with Q8 weights (CUDA): 1 uses the tensor cores for single tokens. The answer can change. | 1 (on) or 0 (off) | 0 (off) | yes |
| `LEXI_CUDA_NORM_SHARED` | Norm sums in shared memory, hybrid Qwen3.5 (CUDA): 0 keeps the sums of the norms in card memory. Same order of adding. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_CUDA_ORDERED_ATTENTION` | Ordered attention kernel (CUDA): 1 uses the attention kernel that keeps its sums in order. | 1 (on) or 0 (off) | 0 (off) | not known |
| `LEXI_CUDA_OVERWRITE_SCRATCH` | Write over working memory (CUDA): 0 clears working memory before it is used again. Slower. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_CUDA_PREFILL_CHUNK` | Prompt tokens in one pass, dense Qwen3 (CUDA): Smaller passes let other requests in more often and take less card memory; prompts are read slower. | 1 to 512 | 512 | not known |
| `LEXI_CUDA_PREFILL_SINGLE` | One prompt token per step (CUDA): 1 reads the prompt one token at a time on the Qwen and Gemma route: much slower, for checking. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_CUDA_Q4_PROMPT_SCHEDULE` | Ordered steps for Q4 prompts (CUDA): 1 uses the Q4 prompt kernel whose steps are ordered for the card. | 1 (on) or 0 (off) | 0 (off) | not known |
| `LEXI_CUDA_Q4_SHORT_TILE` | Short tiles for small Q4 passes, hybrid Qwen3.5 (CUDA): 0 uses whole tiles for short passes too. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_CUDA_Q4_SHORT_VERIFY` | Check the short Q4 tiles at start (CUDA): 1 runs a known case on the card before serving and stops if the answer is wrong. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_CUDA_Q4_TILE` | Tiles for Q4 prompts (CUDA): 0 reads prompts with the row kernels for Q4 weights. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_CUDA_Q4_TILE64` | Tiles of 64 tokens for Q4 prompts (CUDA): 0 keeps the smaller tiles. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_CUDA_Q6_INT_TILE` | Whole-number tiles for Q6_K prompts (CUDA): 0 keeps the earlier tile kernel. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_CUDA_Q6_LOOP_REGISTERS` | Q6_K sums in registers, RTX 20 cards (CUDA): 0 keeps the sums in shared memory. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_CUDA_Q6_ROWS32` | 32 prompt rows a Q6_K weight, hybrid Qwen3.5 (CUDA): 0 unpacks the weights again after 16 rows. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_CUDA_Q6_TILE` | Tiles for Q6_K prompts (CUDA): 0 reads prompts with the row kernels for Q6_K weights. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_CUDA_Q6_TILE_VERIFY` | Check the Q6_K row kernel at start (CUDA): 1 runs a known case on the card before serving and stops if the answer is wrong. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_CUDA_Q6_WARP_ROWS` | Q6_K rows shared out by warp, RTX 20 cards (CUDA): 0 keeps the kernels with 16 or 32 fixed rows. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_CUDA_Q6_WEIGHT_FRAGMENTS` | Q6_K weights loaded in parts (CUDA): 0 loads whole blocks. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_CUDA_Q8_BATCH` | Q8 rows in batches (CUDA): 0 runs the rows of Q8 weights one by one. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_CUDA_Q8_DP4A` | Byte products for Q8 weights (CUDA): 0 multiplies without the card's byte product. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_CUDA_Q8_PACK` | A second, packed copy of Q8 weights (CUDA): 1 keeps a copy that is quicker to read. Takes up to 1 GB more card memory and can be slower on cards with little bandwidth. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_CUDA_Q8_PTX` | Hand-written Q8 kernels (CUDA): 0 uses the compiled kernels. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_CUDA_Q8_REFERENCE` | Reference Q8 kernels (CUDA): 1 uses the plain Q8 kernels. For checking; slower. | 1 (on) or 0 (off) | 0 (off) | not known |
| `LEXI_CUDA_Q8_TENSOR` | Tensor cores for Q8 prompts (CUDA): 0 keeps Q8 prompts off the tensor cores. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_CUDA_Q8_TILE` | Tiles for Q8 weights (CUDA): 0 uses the row kernels. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_CUDA_Q8_VERIFY` | Check the context kernels at start (CUDA): 1 runs known cases on the card before serving and stops if an answer is wrong. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_CUDA_QUANT_F16` | 16-bit tiles from K weights for text prompts (CUDA): 0 leaves the Q4_K to Q6_K weights as they are when a prompt is read. Slower; rounding differs. | 1 (on) or 0 (off) | 1 (on) | yes |
| `LEXI_CUDA_RMS_REFERENCE` | Reference norm kernel (CUDA): 1 uses the plain norm kernel. For checking. | 1 (on) or 0 (off) | 0 (off) | not known |
| `LEXI_CUDA_RMS_ROW` | Norm row by row (CUDA): 0 uses the earlier norm kernel. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_CUDA_SMALL_VECTORS` | Kernels for short vectors (CUDA): 1 uses a kernel made for short vectors. | 1 (on) or 0 (off) | 0 (off) | not known |
| `LEXI_CUDA_STAGED_ATTENTION` | Attention in stages for long contexts, RTX 20 cards (CUDA): 0 keeps one kernel for contexts of 512 tokens or more. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_CUDA_SWIGLU_Q8` | 8-bit activation kernel (CUDA): 1 rounds the activation to 8 bits. The answer can change. | 1 (on) or 0 (off) | 0 (off) | yes |
| `LEXI_CUDA_VENDOR_HINT` | Maker of a card that speaks CUDA: Tells the engine that the card behind the CUDA driver is of another maker. | iluvatar, moore-threads | NVIDIA | no |
| `LEXI_CUDA_WARM_UP` | Warm up the card at start (CUDA): 0 skips the short run at start. The first request is then slower. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_DEEPSEEK2_VULKAN_PREFILL_CHUNK` | DeepSeek-V2 prompt chunk (Vulkan): Prompt tokens the DeepSeek-V2 Vulkan path takes at a time. Values are held to 1 to 512, and a batched pass takes at least its row count; unset or unreadable means 64. | 1 to 512 tokens | 64 | no |
| `LEXI_DEEPSEEK2_VULKAN_PREFILL_ROWS` | DeepSeek-V2 prompt rows per pass (Vulkan): Prompt rows one batched DeepSeek-V2 Vulkan pass carries; 1 keeps one-token steps. Values are held to 1 to 512; unset means 256. | 1 to 512 rows | 256 | no |
| `LEXI_DS_BATCH_ATTENTION` | Prompt attention for several tokens, DeepSeek (CUDA): 0 runs the tokens one by one. Slower. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_DS_BATCH_PREFILL` | Prompt tokens in batches, DeepSeek (CUDA): 0 reads a prompt token by token. Much slower. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_ENGINE_GENERATION_IDLE_SECONDS` | Longest wait for the next token: A request that gets no token for this long is ended. | 1 to 31536000 seconds | 60 | no |
| `LEXI_ENGINE_GENERATION_MAX_IDLE_SECONDS` | Longest wait a request may ask for: A request may set its own wait up to this. | 1 to 31536000 seconds | 3600 | no |
| `LEXI_EXACT_ROWS_AHEAD` | Several exact matrices in one step (Vulkan): 0 sends every matrix by itself. Same bytes. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_EXACT_ROWS_STAGED` | Exact rows through shared memory (Vulkan): 0 reads the inputs from card memory. The joined exact matrices need this on. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_F32_ROWS_AHEAD` | 32-bit rows loaded ahead (Vulkan): 0 loads as it adds. Same sums. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_FIX17_CUDA_REPLAY` | Send a recorded token again (CUDA): 1 records the steps of a written token and sends them again as one graph. | 1 (on) or 0 (off) | 0 (off) | not known |
| `LEXI_FUSED_RECURRENT_PROMPT` | Fused recurrent step for prompts (Qwen3.5): 0 takes the recurrent layers of a prompt through separate steps, which is slower. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_GAP35_SUBMISSIONS` | Print what is sent to the card for each token (Vulkan): 1 counts hand-overs and waits for each token and prints them. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_GEMMA4_ATTEND_KEYS` | Keys one warp takes, Gemma 4 (CUDA): A longer context is split over more warps once each has this many keys. The sums are cut elsewhere, so the last bit can differ. | 1 to 65536 | 128 | yes |
| `LEXI_GEMMA4_CUDA_CHUNK` | Prompt tokens in one pass, Gemma 4 (CUDA): Smaller takes less card memory and reads prompts slower. | 1 to 512 | 512 | not known |
| `LEXI_GEMMA4_CUDA_F16_PROMPT` | 16-bit weights for prompts, Gemma 4 (CUDA): 1 reads prompts with weights rounded to 16 bits. Faster, and the answer can change. | 1 (on) or 0 (off) | 0 (off) | yes |
| `LEXI_GEMMA4_CUDA_PLAIN` | Separate attention kernels, Gemma 4 (CUDA): 1 goes back to the separate attention kernels. For checking the joined ones; slower. | 1 (on) or 0 (off) | 0 (off) | not known |
| `LEXI_GEMMA4_CUDA_PREFIX` | Gemma 4 prefix reuse (CUDA): A prompt that starts like the one before it reads only what is new, from the last full prompt chunk both share. Chunks are 512 tokens by default, so prompts under 513 tokens read as before. The engine holds one conversation here: any other request in between starts afresh. Checked with contexts up to 2,048 tokens. 0 reads every prompt from the start. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_GEMMA4_EXACT_FEW_ROWS` | Prompt kernels for single tokens (Gemma 4, Vulkan): 0 keeps the single-row kernels for a lone token on models with 16-bit or 32-bit weights. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_GEMMA4_GROUP_ATTENTION` | Heads share their loads in prompts, Gemma 4 (Vulkan): 0 lets every query head load the keys itself. Same arithmetic. The wide prompt pass needs this on. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_GEMMA4_NORM_CHAIN` | Norms and adds in one kernel, Gemma 4 (Vulkan): 0 runs the norms, the add and the scale that end a branch as separate kernels. Same bits. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_GEMMA4_NORM_CHAIN_PARTS` | Branches that use the joined norms, Gemma 4 (Vulkan): Limits the joined norm kernel to one branch, for comparisons. | attention, ffn | both | no |
| `LEXI_GEMMA4_Q41_DECODE` | Keys across lanes for a written token, Gemma 4 with a Q4_1 context (Vulkan): 0 keeps the kernel that takes one key at a time. The sums run in another order, so rounding differs. | 1 (on) or 0 (off) | 1 (on) | yes |
| `LEXI_GEMMA4_RING_FIX` | Room for a whole pass in the sliding context, Gemma 4 (Vulkan): 0 goes back to the earlier size, where the first rows of a long pass can miss their oldest keys. For comparisons only. | 1 (on) or 0 (off) | 1 (on) | yes |
| `LEXI_GEMMA4_SHARED_PRUNE` | Skip rows with no result in the sharing layers, Gemma 4 (Vulkan): 0 runs every prompt row through the layers that read another layer's context. The wide prompt pass needs this on. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_GEMMA4_TAIL_PASS` | Last prompt tokens in one pass, Gemma 4 (Vulkan): 0 runs the last tokens of a prompt one at a time, which makes the first token later. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_GEMMA4_TILE_ATTENTION` | Matrix cores for prompts, Gemma 4 with a Q4_1 context (Vulkan): 0 keeps the kernel that takes one key at a time. Rounding differs between the two. | 1 (on) or 0 (off) | 1 (on) | yes |
| `LEXI_GEMMA4_TOWER_PROFILE` | Time of each picture layer, Gemma 4: 1 measures each layer of the picture part and prints the times. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_GEMMA4_WIDE_PASS` | Several prompt parts in one pass, Gemma 4 (Vulkan): 0 runs one part a pass. Needs the grouped attention and the skipped rows of the sharing layers. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_GEMMA_CPU_REFERENCE` | 32-bit inputs, Gemma 4 (processor): Kept for older setups. 32-bit inputs are used without it too, unless 8-bit inputs are asked for. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_GROUPED_IR` | Expert products in the engine's own kernels (Vulkan): 1 reads prompts with the engine's own kernels for the expert products, gate or down with one stage, 0 with the shaders. On the RX 7900 XTX: the default case gave the same answers, 30,105 tokens read at 2,143 a second against 1,831 (2026-12-23); down in Q4_K passed the bit-for-bit card test, whole answers were not compared. Other cards can round differently. | 1, gate, down, 0 | 1 for Qwen4 35B-A3B with IQ4_XS experts (down in Q6_K or IQ4_XS) on the RX 7900 series (measured on the XTX) with the RADV driver, 0 for every other model, format and card | not known |
| `LEXI_GROUPED_SCALAR` | Grouped experts without shared memory (Vulkan): 0 uses tiles in shared memory. Same bits. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_GROUPED_SEL` | Reads without the alignment test, grouped experts (Vulkan): 0 for no stage, 1 for all of them. Same bits. | 0, 1 | gate and up only | no |
| `LEXI_GROUPED_SKIP` | Skip the empty part of an expert's last tile, grouped experts (Vulkan): 1 skips it, for experts in Q4_K and IQ4_XS. Same bits. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_GROUPED_WAVE` | Wave size of the grouped experts (Vulkan): 64 uses the driver's usual wave size. | 64 | 32 | no |
| `LEXI_GROUPED_WIDE_DOWN` | Two rows a lane for down, grouped experts (Vulkan): 0 takes one. Same bits; measured slower (0.80 against 0.51 s for a prompt of 14,338 tokens). | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_GROUPED_WIDE_GATE` | Two rows a lane for gate and up, grouped experts (Vulkan): 1 takes two. Same bits. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_INKLING_AG_DECODE_FUSION` | Joined glue steps for a written token, Inkling 2 (Vulkan): 1 joins small steps of a written token into one. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_INKLING_ATTN_CHUNKS` | Attention in parts for a written token, Inkling 2 (Vulkan): 0 walks the whole context in one part. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_INKLING_ATTN_CORES` | Matrix cores for prompt attention, Inkling 2 (Vulkan): 0 keeps prompt attention off the matrix cores. Slower; rounding differs. | 1 (on) or 0 (off) | 1 (on) | yes |
| `LEXI_INKLING_ATTN_FLASH` | Attention weights in registers for prompts, Inkling 2 (Vulkan): 1 reads long prompts faster (26% at 261,632 tokens on a Radeon RX 7900 XTX), but some answers change: 5 of 23 in a test. | 1 (on) or 0 (off) | 0 (off) | yes |
| `LEXI_INKLING_ATTN_KEYS_FIRST` | Load the first keys early, Inkling 2 (Vulkan): 1 loads the first keys before the questions are prepared. Same sums in the same order. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_INKLING_ATTN_LOW_SHARED` | Attention with a third of the shared memory, Inkling 2 (Vulkan): 0 keeps the kernels before. Measured 3.3% faster when tokens are written with a long context. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_INKLING_ATTN_MERGE_HEADS` | Merge each query head by itself, Inkling 2 (Vulkan): 0 merges the heads that share keys together. Same sums. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_INKLING_ATTN_MERGE_PEAK` | Quick search for the largest score, Inkling 2 (Vulkan): 0 uses the loop before. Used only when each head is merged by itself. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_INKLING_ATTN_Q32` | 32 queries a group for prompts, Inkling 2 (Vulkan): 0 takes 16. | 1 (on) or 0 (off) | 1 (on) | yes |
| `LEXI_INKLING_ATTN_Q64` | 64 queries a group for prompts, Inkling 2 (Vulkan): 1 takes 64 where the pass allows it. | 1 (on) or 0 (off) | 0 (off) | yes |
| `LEXI_INKLING_ATTN_REGACC` | Attention sums in registers, Inkling 2 (Vulkan): 0 keeps the sums in shared memory. The 32 and 64 query kernels need this on. | 1 (on) or 0 (off) | 1 (on) | yes |
| `LEXI_INKLING_ATTN_RUN_BLOCKS` | Block kernel for short runs, Inkling 2 (Vulkan): 1 uses the block kernel on layers that look at the whole context. Measured 21% slower with a long context. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_INKLING_ATTN_SIGNED` | Signed read of the 4-bit context, Inkling 2 (Vulkan): 1 reads the 4-bit values with a signed extract. Same sums. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_INKLING_ATTN_TOKEN_Y` | How several tokens share attention, Inkling 2 (Vulkan): 0 is one after another, 1 side by side on layers with a window, 2 side by side everywhere, 3 and 4 the same as 2 and 1 in the other direction. Same tokens; 2 was the fastest with a long context. | 0, 1, 2, 3, 4 | 2 | no |
| `LEXI_INKLING_ATTN_WHT` | Turning of the queries, Inkling 2 (Vulkan): barriers goes back to the steps through shared memory. Same sums; more waits. | barriers | subgroup shuffles | no |
| `LEXI_INKLING_BATCH_SMALL` | Small independent steps in one, Inkling 2 (Vulkan): 0 sends the norms and the context updates one by one. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_INKLING_BRANCH_HISTORY` | Branch and history in one step, Inkling 2 (Vulkan): 0 sends them as two. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_INKLING_CHAIN` | Chained steps without waits, Inkling 2 (Vulkan): 1 lets the groups of a step wait for each other instead of a wait between steps. The engine tests the card first. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_INKLING_CHAIN_ATTENTION` | Chain the attention steps, Inkling 2 (Vulkan): 0 leaves the attention steps out of the chains. Used only with chained steps on. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_INKLING_CHAIN_BOUNDARY` | Chain from layer to layer, Inkling 2 (Vulkan): 0 leaves out the step between two layers. Used only with chained steps on. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_INKLING_CHAIN_GRID` | Groups of a chained step, Inkling 2 (Vulkan): The number the test of the card tries first. One for each compute unit is a good start. Used only with chained steps on. | 16 to 1024 | 96 | no |
| `LEXI_INKLING_CHAIN_POLL` | How a chained group waits, Inkling 2 (Vulkan): load reads the word it waits for instead of swapping it. Used only with chained steps on. | load | compare and swap | no |
| `LEXI_INKLING_CONTROL_STAGED` | Controller weights through shared memory, Inkling 2 (Vulkan): 1 copies the weights of the controllers through shared memory first, 0 never does. | 1 (on) or 0 (off) | off, on with chained steps | no |
| `LEXI_INKLING_CONTROL_TOKENS` | 8 tokens a group in the controllers, Inkling 2 (Vulkan): 0 takes one token a group. Same answers; prompts are read 7.6% slower. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_INKLING_DEPS` | Print the order of steps once, Inkling 2 (Vulkan): 1 prints which steps of a written token wait for which. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_INKLING_FAST_ROWS` | Fast kernels for quantized rows, Inkling 2 (Vulkan): 0 keeps the general row kernels. Slower. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_INKLING_FUSED_CONTROL` | Joined controller kernels, Inkling 2 (Vulkan): 0 runs five steps for each controller. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_INKLING_INPUT8` | Round inputs to 8 bits, for measuring accuracy, Inkling 2 (Vulkan): Rounds the inputs of the named part when tokens are written, to see what it costs in accuracy. It is not faster. | experts, projections, all | none | yes |
| `LEXI_INKLING_MIX_FIXED` | Mix kernel with fixed loops, Inkling 2 (Vulkan): 0 keeps the kernel before. Same results. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_INKLING_PASS` | Prompt tokens in one pass, Inkling 2 (Vulkan): A multiple of 16. Larger passes read faster and take more card memory. When nothing is set the engine chooses by the memory that is free. | 16 to 2048 | fits the card | yes |
| `LEXI_INKLING_PROJ_BRANCH` | Attention output and branch in one step, Inkling 2 (Vulkan): 0 sends three steps. Same values. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_INKLING_PROJ_ONE` | All attention inputs in one step, Inkling 2 (Vulkan): 1 joins them for a written token when no adapter is loaded. Same bytes. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_INKLING_REPLAY` | Send a recorded token again, Inkling 2 (Vulkan): 0 records the steps of every token anew. Slower. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_INKLING_ROWS_BY_HEAD` | Context stored head by head, Inkling 2 (Vulkan): 0 stores it position by position. Same answers; 1.0% slower with a long context. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_INKLING_STEP_POSITION` | Position of a token in memory, Inkling 2 (Vulkan): 0 puts it in the recorded steps, which can then not be sent again. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_INKLING_W4A8` | 8-bit inputs for 4-bit experts, Inkling 2 (Vulkan): 1 rounds the inputs of the experts to 8 bits when tokens are written. The answer can change. | 1 (on) or 0 (off) | 0 (off) | yes |
| `LEXI_MAXWELL_ATTN_CORES` | Matrix cores for prompt attention, Maxwell (Vulkan): 0 keeps prompt attention off the matrix cores. Slower. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_MAXWELL_ATTN_DIRECT` | Context read straight by the matrix cores, Maxwell (Vulkan): 0 copies the blocks first. Used only with the matrix cores on. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_MAXWELL_PASS` | Prompt tokens in one pass, Maxwell (Vulkan): A multiple of 128. Larger passes read faster and leave less card memory for experts. | 128 to 2048 | fits the card | not known |
| `LEXI_ML_VULKAN_TUNE_DIR` | Folder for what training learned about a card (Vulkan): The engine keeps the fastest settings it measured there. | a path | in the cache folder | no |
| `LEXI_MODEL_VERIFY` | Check the whole model file at every start: full reads the whole file and stops when it is not the one seen before. A start then takes as long as reading the file. | full | only when the file changed | no |
| `LEXI_NEMOTRON_STREAM` | Experts read from computer memory, Nemotron-H (Vulkan): far lets the card read them where they are. Saves card memory; slower. | far | copied to the card first | no |
| `LEXI_NVRTC_PATH` | File of the CUDA compiler library: Only the named file or folder is used, and nothing else is looked for. | a path | looked for in the usual places | no |
| `LEXI_PREFILL_CHUNK` | Prompt tokens in one pass, hybrid Qwen3.5: Larger passes read prompts faster and take more card memory. | 32, 64, 128, 256, 512 | 256 | not known |
| `LEXI_PREFILL_POW2` | Prompt passes in powers of two: 1 splits the rest of a prompt into passes of 512, 256, 128 and so on, as earlier versions did. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_PREFILL_SMALL_ANY` | One pass for a short prompt rest: 1 reads a rest of fewer than 16 tokens in one pass. It helps IQ4_XS models and slows Q4_K models. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_PROMPT_REUSE` | Use working memory again inside a prompt pass (Vulkan): 0 keeps everything until the pass ends, which takes much more card memory. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_QWEN4EXP_ATTN_FINE` | Split attention chunk size (Vulkan): Set to 64 or 128 to use finer chunks in the split attention kernel. Finer chunks change the order of softmax summations, which can alter output bits. Off by default. | 64, 128 | 256 | yes |
| `LEXI_QWEN4EXP_ATTN_HEADS` | Prompt attention query heads per workgroup (Vulkan): Set to 1, 2, or 4 to reduce query heads per workgroup in the prompt attention kernel. Lower values were measured faster at long context lengths but produce identical output. | 1, 2, 4 | 8 | no |
| `LEXI_QWEN4EXP_ATTN_HEADS_Q` | Quantized cache attention heads per workgroup (Vulkan): Set to 4 or 8 to change query heads per workgroup for quantized KV-cache attention. Used for performance comparison; does not affect generated tokens. | 4, 8 | 2 | no |
| `LEXI_QWEN4EXP_ATTN_K4` | Binary16 key cache vector reads (Vulkan): Set to 0 to read each key row one word at a time instead of four words per load in the grouped attention kernels. Produces identical results; only affects throughput. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_QWEN4EXP_ATTN_PVB` | Prompt attention value batch size (Vulkan): Set to 8 or 0 to change how many value cells are loaded per batch in the prompt attention kernel for binary16 caches. Produces identical results regardless of setting. | 0, 8 | 16 | no |
| `LEXI_QWEN4EXP_ATTN_QS` | Prompt attention scalar query reads (Vulkan): Set to 0 to read query values from shared memory instead of as scalars in the prompt attention kernel. Does not change output. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_QWEN4EXP_ATTN_SPLIT` | Split attention across workgroups (Vulkan): Set to 0 to disable splitting a token's attention computation into 256-cell chunks across multiple workgroups. This is a speed optimization path; it does not change model output. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_QWEN4EXP_ATTN_SQ` | Scalar query reads for 4-bit cache attention (Vulkan): Set to 0 to use the first kernel form instead of scalar query reads for 4-bit caches. Both forms produce the same bits; this is a speed path only. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_QWEN4EXP_ATTN_STEP_HEADS` | Decode attention query heads per workgroup (Vulkan): Set to 1, 4, or 8 to change query heads per workgroup during decode, verify, and draft attention. Tuning this affects kernel occupancy and speed but not the generated tokens. | 1, 4, 8 | 2 | no |
| `LEXI_QWEN4EXP_ATTN_VB` | Decode attention value load batching (Vulkan): Set to 0 to issue key and value loads one at a time instead of eight ahead during decode and verify. Produces identical results either way; only affects performance. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_QWEN4EXP_BRIDGE` | Stages run by the processor reference (Qwen4): Names of stages, separated by commas, that run in the processor reference and not on the card. For comparing results only: the start stops unless LEXI_QWEN4EXP_TEST_BRIDGE is 1. | a list separated by commas | Not set | yes |
| `LEXI_QWEN4EXP_DECODE_PROFILE` | Decode stage timing profile (Vulkan): Set to 1 to collect per-pass and per-stage timing data during decode for performance analysis. A profiled pass is slower than an unprofiled one. Does not affect generated tokens. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_QWEN4EXP_EXACT_TRUNK` | Exact trunk activations (CPU): When set to 1, forces exact f32 trunk activations even if int8 activations were requested. This confirms the exact default and overrides int8 quantization of trunk activations. | 1 (on) or 0 (off) | 0 (off) | yes |
| `LEXI_QWEN4EXP_FIRST_BATCH` | First submitted batch block count (Vulkan): Number of blocks submitted in the first batch per token. A smaller value lets the device start sooner while the host records the rest. Set to 0 to use the full batch length. | a whole number | 2 | no |
| `LEXI_QWEN4EXP_HC_AHEAD` | Hyper-connection down kernel pre-load (Vulkan): When on, the down kernel pre-loads data before summing. Set to 0 to revert to inline summing. Produces the same bits either way. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_QWEN4EXP_HC_NORMED` | Stream mix with the norms computed once (Qwen4): 1, 2 or 4 computes the normalized streams once and then that many rows per thread group. The results are the same and writing is slower. | 0, 1, 2, 4 | 0 | no |
| `LEXI_QWEN4EXP_HC_ROWS` | Hyper-connection down rows per workgroup (Vulkan): Number of down-projection rows assigned to each workgroup in the hyper-connection mix kernel. Produces the same bits regardless of value. | a whole number | 4 | no |
| `LEXI_QWEN4EXP_INDEX_PAIRED` | Paired index score scratch buffers (Vulkan): When on, score rows are split into two smaller batches using the same total memory. Set to 0 to use one scratch buffer of twice the rows. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_QWEN4EXP_INDEX_RADIX` | Radix-select index kernel (Vulkan): When on, the radix-select kernel variant is used for index operations. Set to 0 to fall back to the plain kernel. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_QWEN4EXP_INDEX_SCAN` | Scan-based radix select kernel (Vulkan): When on, a scan-based radix select kernel with subgroup sums is used for single-row decode selects. Set to 0 to use the standard radix kernel. Produces the same cells either way. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_QWEN4EXP_INDEX_SCORE_ROWS` | Row-based index scoring kernel (Vulkan): When on, the row-based scoring kernel is used in the index path. Set to 0 to fall back to the plain kernel. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_QWEN4EXP_INDEX_SELECT3` | Three-pass index selection kernel (Vulkan): Set to 1 to enable the three-pass index selection strategy. Off by default. | 1 (on) or 0 (off) | 0 (off) | not known |
| `LEXI_QWEN4EXP_INDEX_SQ` | Scalar query reads in index score kernel (Vulkan): When on, query values are read as scalars from registers in the index score kernel. Set to 0 to read query values from shared memory. The same scores either way. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_QWEN4EXP_INJECT_NORM` | Fused inject and stream norm pass (Vulkan): When on, a branch's inject and the next mix's stream norms run as one fused pass. Set to 0 to split them into two passes. The same values either way. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_QWEN4EXP_INJ_FORM` | Form of the joined stream mix (Qwen4): Chooses which of three compiled forms of the joined stream mix is used. | 0, 1, 2 | 2 | not known |
| `LEXI_QWEN4EXP_LANE_ROWS` | Batched lane-rows kernel (Vulkan): Set to 0 to fall back to the default row kernels instead of the subgroup-based batched lane-rows kernel. The kernel produces the same bits as the row kernels. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_QWEN4EXP_OVERLAP_READS` | Overlapped expert file reads: Set to 0 to write a block's host-tier experts into their streaming slots after file reads complete instead of overlapping them. Only affects timing with parallel mapped writes. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_QWEN4EXP_PASS_GREEDY` | Greedy argmax recorded in model queue: Set to 0 to let the sampler's own one-off dispatch and wait handle greedy decode tokens instead of recording the argmax behind the logits in the model's queue. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_QWEN4EXP_PRE_INJECT` | Folded inject in FFN mix (Vulkan): Set to 0 to prevent the decode step's FFN mix from folding in the mixer's inject logits as a pre-step. The inject is then applied separately. | 1 (on) or 0 (off) | 1 (on) | yes |
| `LEXI_QWEN4EXP_READ_AHEAD` | Speculative read-ahead (Vulkan): Set to 1 to read ahead on the next block's predicted picks during token generation. On some hardware this measured a net loss because only a fraction of predicted reads were used and in-flight reads delayed the block's own misses. | 1 (on) or 0 (off) | 0 (off) | not known |
| `LEXI_QWEN4EXP_REC_FCOLS` | State columns per thread group (Qwen4): 32 uses small thread groups of 32 state columns in the recurrent layers, where 128 uses one group per head. The results are the same. | 32, 128 | 128 | no |
| `LEXI_QWEN4EXP_REC_FREAD` | How the recurrent kernel reads its rows (Qwen4): Four ways for the recurrent layers of a prompt to read their query and key rows. rows is the fastest and the results are the same. | rows, lanes, scalar, lds | rows | no |
| `LEXI_QWEN4EXP_REC_FUSED` | Fused convolution into delta rule (Vulkan): Set to 0 to dispatch the convolution and delta rule separately instead of folding the convolution into the delta rule kernel. The same bits are produced either way. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_QWEN4EXP_REC_POSTNORM` | Post-norm as separate pass (Vulkan): Set to 0 to run the delta pass with the output norm inside instead of as a separate token-parallel pass after it. Requires split and prenorm to also be active. The same expressions on the same values. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_QWEN4EXP_REC_PRENORM` | Pre-normalize q and k rows (Vulkan): Set to 0 to keep q and k normalization in the delta pass instead of the token-parallel convolution pass. Requires split to also be active. The same bits are produced either way. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_QWEN4EXP_REC_REGS` | Register-held state in delta kernel (Vulkan): Set to 0 to use the standard one-token kernel instead of the variant that holds each lane's state column in registers. The same expressions produce the same bits. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_QWEN4EXP_REC_SPLIT` | Split convolution kernel (Vulkan): Set to 0 to use one lane per channel walking the tokens instead of a workgroup per (256 channels, token) with a second dispatch for history. The same bits are produced either way. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_QWEN4EXP_REC_Z_LATE` | Late recurrent gate row recording (Vulkan): Set to 1 to record gate rows after the delta pass so they run beside it instead of interleaved. The same commands and values, just another place in the list. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_QWEN4EXP_ROUTE_FILTER` | Filtered expert candidate placement (Vulkan): Set to 0 to place every expert among all candidates instead of restricting to each block of 32 experts. The same selection is produced either way. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_QWEN4EXP_ROUTE_GLUE` | Expert tables written in a step of their own (Qwen4): 1 writes the tables that name the chosen experts in a separate step. Off, the routing kernel writes them itself. The tables are the same. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_QWEN4EXP_ROUTE_PICK` | Single-subgroup route selection (Vulkan): Set to 0 to use the filtered placing instead of a single-subgroup pick for the one-token route kernel. Only applies when the model has 256 or fewer experts. The same route is produced either way. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_QWEN4EXP_ROUTE_RECORD` | Expert choice log (Qwen4): A file to which the experts chosen for each token are written. A profile for LEXI_QWEN4EXP_ROUTE_PROFILE can be made from it. | a path | Not set | no |
| `LEXI_QWEN4EXP_ROWS` | Batched multi-sequence decode pass (Vulkan): Set to 0 to run each sequence's decode step as a separate pass instead of batching several sequences into one rows pass. The same bits are produced either way. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_QWEN4EXP_ROWS_KERNELS` | Fused recurrent dispatches in rows pass (Vulkan): Set to 0 to run each sequence's recurrent convolution and delta rule as separate one-token dispatches instead of one fused dispatch for all sequences. The same bits are produced either way. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_QWEN4EXP_ROWS_MIXER` | Batched mixer row products in rows pass (Vulkan): Set to 0 to process each sequence's whole block alone instead of running the mixers' row products for all rows at once. The same bits are produced either way. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_QWEN4EXP_SHARED_OVERLAP` | Shared expert dispatch overlap (Vulkan): Set to 0 to place the shared expert's dispatches after the routed experts instead of beside them. The same dispatches and bits are produced either way. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_QWEN4EXP_STEP_IR` | Written tokens in the engine's own kernels (Qwen4, Vulkan): 1 runs one step of every written token in a kernel of the engine's own compiler: writing went from 133 to 140 tokens a second, with drafting from 177 to 184 (RX 7900 XTX, 2026-12-23), with the same answers. 0 runs the shader. | 1, 0 | 1 for Qwen4 35B-A3B with IQ4_XS experts (down in Q6_K or IQ4_XS) on the RX 7900 series (measured on the XTX) with the RADV driver, 0 for every other model, format and card | no |
| `LEXI_QWEN4EXP_STEP_PARTS` | Per-token host timing breakdown: Prints a timing breakdown of host-side work per device-routed token every N tokens. Set to a positive integer to enable; leave at 0 to disable. | 0 or more | 0 | no |
| `LEXI_QWEN4EXP_STICKY_STREAMS` | Skip redundant streaming slot writes (Vulkan): When enabled, an expert already in its streaming slot is not re-uploaded on subsequent writes. Set to 0 to force a write every time regardless of residency. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_QWEN4EXP_SUBMIT_BLOCKS` | Layers sent to the card at a time (Qwen4): How many layers are recorded before they are sent to the card. Fewer lets the card start sooner, more costs the processor less; 0 sends them all together. | 0 or more layers | 8 | no |
| `LEXI_QWEN4EXP_SWEEP` | Prompt read layer by layer (Qwen4): 0 reads the prompt one token at a time, which is much slower. On, many tokens go through each layer together. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_QWEN4EXP_SWEEP_AHEAD` | Experts of the next layer read ahead (Qwen4): 0 reads the experts of a layer from the file only when a prompt reaches that layer. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_QWEN4EXP_SWEEP_CHUNK` | Prompt tokens per pass (Qwen4): A fixed number of prompt tokens per pass. More than the expert cache can lend memory for ends the request with an error. 0 reads the prompt one token at a time. | 0 or more tokens | Chosen for each prompt | no |
| `LEXI_QWEN4EXP_SWEEP_HC_TILES` | Block kernels for the stream mix of prompts (Qwen4): 0 uses the row kernels for the stream mix while a prompt is read, which is slower. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_QWEN4EXP_SWEEP_RESEAT` | A prompt's busiest experts kept on the card (Qwen4): 0 leaves the card's expert cache as it was after a prompt. On, the experts the prompt used most are kept there for the answer. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_QWEN4EXP_TEST_BRIDGE` | Permit the processor reference (Qwen4): 1 permits the stages named in LEXI_QWEN4EXP_BRIDGE to run in the processor reference. For comparing results only. | 1 (on) or 0 (off) | 0 (off) | yes |
| `LEXI_QWEN4EXP_TILES` | Kernel for dense prompt products (Qwen4): Uses one kind of kernel for all dense products of a prompt in place of the automatic choice. | staged, scalar64, matrix | Chosen for each matrix | yes |
| `LEXI_QWEN4EXP_TILES_NT` | Workgroup tokens for narrow matrices (Vulkan): Controls workgroup token count for narrow Q8_0 and BF16 matrices. Affects speed only, not output. | 32, 16, 8 | automatic | no |
| `LEXI_QWEN4EXP_TILES_Q5AL` | Branch-free Q5_K weight reads (Vulkan): When enabled, Q5_K tiles read weight words without an alignment branch, improving speed. The output bits are identical either way. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_QWEN4EXP_TILES_Q5BLK` | Block-level Q5_K tile reads (Vulkan): When set to 1, Q5_K tiles read each block's header, scales, and fifth bits once per block and prefetch the next unit's nibbles ahead. Produces the same bits; intended for speed optimization experiments. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_QWEN4EXP_TILES_Q6NT` | Workgroup tokens for Q6_K matrices (Vulkan): Controls how many tokens each workgroup handles in the Q6_K matmul kernel. Set to "auto" to use 64 tokens past 4,096 tokens and 32 below. | 16, 32, 64, auto | 32 | no |
| `LEXI_QWEN4EXP_TILES_Q8PAIR` | Paired Q8_0 tile reads (Vulkan): When set to 1, uses a 32-token Q8_0 tile kernel that reads two aligned units at a time and prefetches the next pair. Produces identical output; affects only speed. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_QWEN4EXP_TILES_Q8W64` | 64-token workgroups for wide Q8_0 (Vulkan): Selects 64-token or 32-token workgroup tiles for large Q8_0 rows. The same bits are processed either way; this only affects speed. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_QWEN4EXP_TILES_R2` | Two-rows-a-lane scalar tile kernel (Vulkan): Controls which dense tile matrices use the two-rows-a-lane scalar kernel. Set to 0 to disable, 1 for matrices of at least 1,024 rows, or all for every matrix of at least 128 rows. | 0, 1, all | automatic | no |
| `LEXI_QWEN4EXP_TILES_SEL` | Branch-free weight byte selection (Vulkan): Uses select-by-mask SPIR-V kernels instead of branching on weight alignment for Q8_0 and Q6_K tiles. On by default; set to 0 to restore the branching reads. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_QWEN4EXP_TILES_W32` | Matrix-core tiles on 32 lanes, Qwen4 (Vulkan): 0 runs them in stages through shared memory. Slower. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_QWEN4EXP_TILES_WAVE` | Other tiles on 32 lanes, Qwen4 (Vulkan): 32 runs the tile kernels that do not use matrix cores on 32 lanes. | 32 | the driver's size | no |
| `LEXI_QWEN4EXP_UP_AHEAD` | Q6_K up weights loaded ahead, Qwen4 (Vulkan): 0 loads them inside the loop. Same bits. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_QWEN4EXP_UP_SHARED` | Up rows through shared memory, Qwen4 (Vulkan): 1 copies them to shared memory first. Same bits; not shown to be faster. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_QWEN4EXP_VERIFY_HC_TOKENS` | One group for all tokens of a check, Qwen4 (Vulkan): 1 mixes the tokens of a checking pass in one group. Measured slightly slower (14.5 against 14.2 ms). | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_QWEN4EXP_VERIFY_PRE_INJECT` | Joined mix in a checking pass, Qwen4 (Vulkan): 0 sends the inject as a step of its own. Same bits. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_QWEN4EXP_VERIFY_Q8_TOKENS` | Q8 rows of a checking pass together, Qwen4 (Vulkan): 0 runs the tokens of a checking pass one by one. Slower. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_QWEN4EXP_VERIFY_REC_LOOP` | Recurrent layers of a checking pass together, Qwen4 (Vulkan): 0 runs the tokens one by one. Slower. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_QWEN4EXP_VERIFY_ROUTE_PICK` | Quick choice of experts in a checking pass, Qwen4 (Vulkan): 0 uses the general kernel. Same experts. For models with up to 256 experts. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_QWEN4EXP_VERIFY_STEP_MIX` | Checking pass with the kernels of a single token, Qwen4 (Vulkan): 0 keeps the earlier kernels in a checking pass. Same bits. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_QWEN4EXP_VERIFY_TAIL` | Joined end of a checking pass, Qwen4 (Vulkan): 0 sends the last three steps of a layer one by one. Same bits. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_QWEN4EXP_WRITE_WORKERS` | Threads that write experts to the card, Qwen4 (Vulkan): More write several experts at the same time. | 0 to 64 threads | the engine's threads, at most 8 | no |
| `LEXI_QWEN_DECODE_POOL` | Reuse of work buffers while writing: 0 allocates the work buffers of the Qwen route anew at every step. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_RDNA3_TUNE` | Collect kernel times on a Radeon RX 7900 XTX: 1 collects times for tuning. Other cards ignore it. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_REL02_PUSH_DESCRIPTORS` | Buffers named in the command stream (Vulkan): 0 names a kernel's buffers through sets allocated beforehand. On is used when the driver has the extension. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_REL02_RECORD_OVERHEAD` | Cheaper command recording (Vulkan): 0 goes back to the earlier way of recording work for the card, and turns LEXI_REL02_PUSH_DESCRIPTORS off as well. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_REL03_BATCHED` | Batched prompt processing (Vulkan): 0 turns off batched prompt processing on the Qwen and Gemma Vulkan path (one token per step). The batch size is LEXI_REL03_UBATCH. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_REL03_UBATCH` | Prompt tokens in one pass, dense Qwen3 (Vulkan): Smaller passes take less card memory and let other requests in more often. | 1 to 512 | 512 | not known |
| `LEXI_REL05_MATVEC` | Newer Q5_K and Q6_K kernels for written tokens (Vulkan): 0 keeps the kernels before. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_REL07_PREFILL` | Tiles with 16-bit inputs for prompts (Vulkan): 0 turns them off, candidate adds the other formats. | 0, candidate | the formats that were tuned | yes |
| `LEXI_REL11_COOPMAT` | Matrix units for prompt attention (Vulkan): 1 uses the card's matrix units for prompt attention with a 16-bit cache. Scores can differ slightly. | 1 (on) or 0 (off) | 0 (off) | yes |
| `LEXI_REL11_PREFILL_FLASH` | Matrix-core attention for prompts, dense models (Vulkan): 0 keeps the earlier prompt attention. | 1 (on) or 0 (off) | 1 (on) | yes |
| `LEXI_REL15_FUSED` | Joined token choice on the card (Vulkan): 0 uses the kernel that goes through the whole vocabulary, for comparisons. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_REL16_CONTINUOUS_BATCHING` | Share the engine fairly between requests: 0 goes back to the earlier order, where a long prompt can hold up the others. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_REL19_CUDA_GRAPHS` | Recorded graphs allowed (CUDA): 0 never records a graph, whatever the switch for sending a token again says. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_REL19_MMQ_MMVQ` | Newer kernels for quantized weights (CUDA): 0 keeps the earlier ones. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_ROUTE_WAVE` | Choice of experts inside one subgroup (Vulkan): 0 uses the kernel for a whole group. Same experts. For models with up to 128 experts. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_VK_ATTN_DECODE` | Attention kernels for writing and prompts (Vulkan): 0 goes back to the earlier attention kernels that split the keys. On, each query of each head has its own thread group. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_VK_ATTN_LONG` | Attention kernel for long contexts (Vulkan): 0 keeps the split-key kernels past the length the ordinary attention kernel covers. They are much slower there. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_VK_ATTN_MERGE` | Merge step of attention (Vulkan): narrow uses one group of threads per head in the merge step of the Qwen3.5 attention, which is slower. | narrow | Wide | no |
| `LEXI_VK_ATTN_SPLIT` | Attention split over the keys while writing (Vulkan): 0 uses one thread group per head over the whole context, which leaves most of the card idle at long contexts. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_VK_ATTN_TILE` | Query tiles for prompt attention (Vulkan): Queries of a prompt that share one read of keys and values. 0 keeps the kernel without tiles. The results are the same. | 0 or more queries | 1 | no |
| `LEXI_VK_BATCH_PREFILL` | Batched prompt processing (older switch): Older name of LEXI_REL03_BATCHED: 0 turns off batched prompt processing on the Qwen and Gemma Vulkan path. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_VK_BF16` | Kernels for BF16 weights (Vulkan): 0 leaves BF16 products of a few tokens to the general kernel. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_VK_COOPMAT4` | Matrix tile for Q5_0 prompts (Vulkan): off keeps the earlier matrix kernels. A size such as 128x64x256 (rows, tokens, threads) uses that tile where it exists. auto chooses by the size of the matrix. | text | auto | not known |
| `LEXI_VK_COOPMAT_B` | Input order for matrix tiles (Vulkan): kmajor stores the inputs of the matrix tiles the other way round, for comparing the two. | kmajor | Token order | not known |
| `LEXI_VK_DECODE_SPLIT_KEYS` | Keys per attention part while writing (Vulkan): How many keys each part of the attention takes once the context is longer than 64 parts. Fewer keys make more parts. | 1 or more keys | 64 | not known |
| `LEXI_VK_DECODE_SPLIT_MAX` | Most attention parts while writing (Vulkan): The most parts the attention of one new token is split into at long contexts. | 1 or more parts | 512 | not known |
| `LEXI_VK_DELTANET` | Fused DeltaNet kernel (Vulkan): 0 goes back to the earlier kernel for the recurrent layers of Qwen3.5. Drafts then have to replay after a miss. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_VK_DELTANET2` | DeltaNet kernel for several tokens (Vulkan): 0 keeps the one-token form of the recurrent kernel for prompts and draft checks, which is slower. Drafts then have to replay after a miss. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_VK_DEVICE_VARIANTS` | Kernel shapes chosen by card (Vulkan): 1 chooses the shape of the most used kernels by the class of the card. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_VK_FP4` | FP4 and FP8 weight kernels (Vulkan): 1 uses the small-block kernels for NVFP4, MXFP4 and FP8 weights. They need 32-lane subgroups and widths that are a multiple of 256. | 1 (on) or 0 (off) | 0 (off) | not known |
| `LEXI_VK_FP4_ROWS` | Rows per subgroup for FP4 weights (Vulkan): 16 gives each subgroup 16 rows of an FP4 matrix while writing. It counts only when LEXI_VK_FP4 or LEXI_VK_W4A8 is 1. | 8, 16 | 8 | not known |
| `LEXI_VK_FP4_WIDE_CM` | Matrix units for wide-range 4-bit weights (Vulkan): 1 lets MXFP4, Q4_0 and Q4_1 weights use the matrix units, which work in 16 bits. Scales outside that range give wrong answers. | 1 (on) or 0 (off) | 0 (off) | yes |
| `LEXI_VK_FUSE_ADD_RMS` | Fused add and norm (Vulkan): 0 runs the add after a layer and the norm that follows it as two steps. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_VK_FUSE_SWIGLU` | Fused gate and up products (Vulkan): 0 runs the gate product, the up product and their join as three steps while writing. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_VK_GAP40_COOPMAT` | Matrix units for Q6_K and Q8_0 prompts (Vulkan): 1 uses the card's matrix units for Q6_K and Q8_0 weights while a prompt is read, where the shapes fit. | 1 (on) or 0 (off) | 0 (off) | not known |
| `LEXI_VK_IQ4_B8` | Eight lanes per block for IQ4_XS (Vulkan): 0 goes back to the row kernels for IQ4_XS weights while writing. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_VK_LX54_FFN` | One-step feed-forward kernel (Vulkan): candidate runs the whole feed-forward part of a layer as one kernel, where the model's shape allows it. | candidate | Separate steps | not known |
| `LEXI_VK_MATMUL_COOPMAT` | Matrix units for prompts (Vulkan): 0 keeps prompts off the card's matrix units on the Qwen and Gemma route, which is slower on cards that have them. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_VK_MATMUL_TOKENS` | Prompt tokens that share a weight read (Vulkan): How many prompt tokens use one reading of the weights. 0 reads the weights again for every token. | 0, 8, 16 | 16 | not known |
| `LEXI_VK_ONE_ROW` | Four rows per subgroup for one token (Vulkan): 0 goes back to the earlier kernels for one token at a time. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_VK_PREFILL_CHUNK` | Prompt batch size (older switch, Vulkan): Older name of LEXI_REL03_UBATCH, read when that one is not set. | 1 or more tokens | LEXI_REL03_UBATCH | no |
| `LEXI_VK_Q41_ATTN` | Attention kernel for the Q4_1 cache (Vulkan): Another attention kernel for writing with a Q4_1 cache on the Qwen3.5 route: v1 and v2 are earlier forms, v3k4 and v3k16 take 4 or 16 keys at a time. | v1, v2, v3k4, v3k16 | Word per lane, 8 keys at a time | not known |
| `LEXI_VK_Q41_FAST` | Grouped attention kernels for the packed cache (Vulkan): 0 goes back to the general split kernels for a 4-bit or 8-bit cache. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_VK_Q41_STREAM` | Packed cache in the main command stream (Vulkan): 0 gives every attention step on a packed cache its own submission and wait, which is slower. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_VK_Q41_TILE` | Prompt attention for the Q4_1 cache (Vulkan): v1 uses the kernel with one group of threads per head, 0 leaves tiles out. The results of v1 are the same. | 0, v1 | The packed tile kernel | no |
| `LEXI_VK_Q41_TILE_ROWS` | Prompt rests in the tile kernel (Vulkan): any also gives the tile kernel the last rows of a prompt. Faster at long contexts, and answers can change slightly because it works in 16 bits. | any | Multiples of 16 rows | yes |
| `LEXI_VK_Q4K_MODE` | Kernel for Q4_K weights while writing (Vulkan): Uses one kernel for Q4_K weights in place of the automatic choice. | b16, prod, b8, sg4, mix | b16, and sg4 for draft checks | not known |
| `LEXI_VK_Q4K_PREFETCH` | Weights read ahead for Q4_K (Vulkan): 0 turns off reading four blocks ahead for Q4_K weights. The results are the same. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_VK_Q5K` | Kernels for Q5_K weights (Vulkan): 0 goes back to the earlier kernel for Q5_K weights, which is slower. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_VK_Q5K_MLP` | Wide reads for Q5_K feed-forward weights (Vulkan): force4 and force8 read 4 or 8 rows at a time. measured picks by the times in LEXI_VK_Q5K_MLP_TABLE. Another value ends requests with an error. | off, force4, force8, measured | off | not known |
| `LEXI_VK_Q5K_MLP_TABLE` | Measured times for LEXI_VK_Q5K_MLP (Vulkan): Kernel times in the form lanes:columns:rows:kernel:nanoseconds, separated by semicolons. Read only when LEXI_VK_Q5K_MLP is measured. | text | Not set | not known |
| `LEXI_VK_Q5K_ROWS` | Q5_K kernel for draft checks (Vulkan): 0 leaves passes of two and three tokens on Q5_K weights to the single-row kernel. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_VK_Q6K` | Kernels for Q6_K weights (Vulkan): 0 goes back to the earlier kernel for Q6_K weights. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_VK_Q6K_B16` | Half a subgroup per Q6_K block (Vulkan): 0 goes back to the row kernels for Q6_K weights while writing, which is slower on Radeon RX 7900 cards. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_VK_Q6K_PREFETCH` | Weights read ahead for Q6_K (Vulkan): 0 turns off reading four blocks ahead for Q6_K weights. The results are the same. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_VK_Q8_FEW_ROWS` | Kernel for Q8_0 weights in short passes (Vulkan): f32 computes with 32-bit inputs, int and int2 with inputs rounded to 8 bits, which is faster and can change answers. 0 leaves the short-pass kernels out. | 0, f32, int, int2 | Chosen by the model's route | yes |
| `LEXI_VK_RECURRENT_LANES` | Threads per head in the recurrent kernel (Vulkan): How many threads work on one head of the fused recurrent kernel. 128 is the fastest on Radeon RX 7900 cards. | 64, 128, 256 | 128 | not known |
| `LEXI_VK_REL05_MIN_ROWS` | Smallest matrix for the wide Q5_K kernel (Vulkan): Q5_K matrices with fewer rows use the earlier kernel while writing. | 0 or more rows | 1024 | not known |
| `LEXI_VK_SHORT_ROWS` | Largest matrix for the split-row kernel (Vulkan): Q4_K and IQ4_XS matrices with at most this many rows use the kernel that splits each row while writing. 0 turns it off. | 0 or more rows | 512 | not known |
| `LEXI_VK_SIDE_QUEUE` | Second queue on the card (Vulkan): 1 opens a second queue for work beside the main one. The engine itself sends nothing to it while serving. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_VK_SMALLN` | Kernel for narrow outputs (Vulkan): 0 gives products with few output rows to the ordinary prompt kernel, which is slower. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_VK_TWO_TOKEN` | Kernels for two-token draft checks (Vulkan): 0 goes back to the earlier kernels for passes of exactly two tokens. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_VK_W4A8` | Integer products for 4-bit weights (Vulkan): 1 computes Q4_0, Q4_1, NVFP4 and MXFP4 weights with 8-bit integer inputs. It rounds the inputs, so answers can differ. | 1 (on) or 0 (off) | 0 (off) | yes |
| `LEXI_VK_WAVE64` | 64-lane kernels while writing (Vulkan): 0 keeps Q4_K and Q6_K weights on the 32-lane kernels. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_VK_WAVE64_VERIFY` | 64-lane kernels for draft checks (Vulkan): 1 uses the 64-lane kernels for passes of two and three tokens too, which made writing with drafts slower on Radeon RX 7900 cards. | 1 (on) or 0 (off) | 0 (off) | not known |
| `LEXI_VULKAN_BASELINE` | Vulkan with the smallest feature set: 1 opens the card without its optional features, as on the plainest driver. For telling a driver fault from an engine fault; much slower. | 1 (on) or 0 (off) | 0 (off) | not known |
| `LEXI_VULKAN_BATCH_LIMIT` | Operations in one submission, hybrid Qwen3.5 (Vulkan): How many operations are recorded before they are handed to the card. Smaller hands work over sooner; larger has fewer hand-overs. | 1 to 65536 | 64 | no |
| `LEXI_VULKAN_FLASH_SCORES` | Matrix cores for prompt attention scores, DeepSeek (Vulkan): 0 keeps the lane kernel for the scores of a prompt. The matrix-core values kernel needs this one on. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_VULKAN_FLASH_VALUES` | Matrix cores for prompt attention values, DeepSeek (Vulkan): 0 keeps the grouped kernels for the values of a prompt. Works only with the matrix-core scores on. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_VULKAN_FULL_BARRIERS` | A barrier after every command (Vulkan): 1 makes the card finish each command before the next one. Slower; for checking the waits between kernels. | 1 (on) or 0 (off) | 0 (off) | no |
| `LEXI_VULKAN_FUSED_RECURRENT` | One kernel for the recurrent layers, hybrid Qwen3.5 (Vulkan): 0 runs the recurrent layers as separate kernels. Snapshots of the recurrent state need this on. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_VULKAN_FUSED_STEP` | One attention kernel a written token, DeepSeek (Vulkan): 0 runs the attention of a written token as separate kernels. Prompts are not affected. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_VULKAN_GROUPED_MLA` | Grouped attention values, DeepSeek (Vulkan): 0 keeps the earlier values kernel. The streamed, wide and pipelined values kernels need this on. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_VULKAN_LATENT_DECODE` | Attention from the compressed context, DeepSeek (Vulkan): On, long contexts are read in the compressed form when tokens are written. 0 always reads the expanded keys and values. | 1 (on) or 0 (off) | 1 (on) | yes |
| `LEXI_VULKAN_LATENT_DECODE_FROM` | Context length that starts compressed attention, DeepSeek (Vulkan): A context of this many tokens or more is read in the compressed form when tokens are written. Shorter ones are as fast in the expanded form. | 0 to 1048576 | 4096 | yes |
| `LEXI_VULKAN_OPENING_OPS` | Operations in the first submission (Vulkan): The first submission of a pass is this short so the card starts early; the following ones grow to the full size. 0 keeps every submission at the full size. | 0 to 65536 | 16 | no |
| `LEXI_VULKAN_PARALLEL_ROUTE` | Expert choice on 64 lanes, DeepSeek (Vulkan): 0 chooses the experts on one lane, 1 on 64. Same bits; when nothing is set the engine goes by the maker of the card. | 1 (on) or 0 (off) | on, except on Intel cards | no |
| `LEXI_VULKAN_PARTIAL_Q8` | One row a lane for odd-width Q8 weights, DeepSeek (Vulkan): 0 keeps the ordinary kernel for Q8 weights whose width is not a multiple of 256. Same bits. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_VULKAN_PIPELINED_VALUES` | Next values requested while in use, DeepSeek (Vulkan): 0 waits for one run of values before asking for the next. Same bits. Needs the wide values on. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_VULKAN_SOFTMAX_ATTENTION` | Attention weights in a kernel of their own, DeepSeek (Vulkan): 0 keeps the weights inside the older attention kernel. The 16-bit context needs this on. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_VULKAN_SPLIT_MLA` | Split attention for prompts, DeepSeek (Vulkan): 0 runs prompt attention as one kernel. The 16-bit context needs this on, so switching it off also doubles the memory of the context. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_VULKAN_STAGED_ROUTE` | Expert choice staged in shared memory, DeepSeek (Vulkan): 0 reads the gate weights straight from card memory. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_VULKAN_STREAMED_VALUES` | Values loaded ahead, DeepSeek (Vulkan): 0 loads the attention values only when they are used. Same bits. Needs the grouped values kernel. | 1 (on) or 0 (off) | 1 (on) | no |
| `LEXI_VULKAN_TILED_SCORES` | Tiled attention scores, DeepSeek (Vulkan): 0 keeps the untiled scores kernel. The 16-bit context needs this on. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_VULKAN_WAVE_SCORES` | Scores on 32-lane waves, DeepSeek (Vulkan): 0 keeps the kernel that does not count on a wave size. Attention from the compressed context needs this on. | 1 (on) or 0 (off) | 1 (on) | not known |
| `LEXI_VULKAN_WIDE_VALUES` | Two groups a head for values, DeepSeek (Vulkan): 0 keeps one thread group a head. Same bits. Needs the streamed values on. | 1 (on) or 0 (off) | 1 (on) | no |
