# Benchmarks: LexiEngine against llama.cpp, and how to reproduce it

**LexiEngine is measured against llama.cpp and Strata on the same card, with the same model files and the same settings; every table says on which version, when, and against which build.** This page has the Qwen4-35B figures of the current version `5b5d65a` (December 23, 2026), the tables of `d85535a` (December 14–15, 2026), `f13f84e` (December 12, 2026) and `4431349` (December 10, 2026), the list of version `ad31b74` (December 5–6, 2026: Qwen4-35B and MedGemma 2 against llama.cpp b13023, Inkling-2-Mini against Strata 0.2.28, Flash-Next), the short lists of versions `996260c` (December 1, 2026), `2922c5c` (November 30, 2026) and `45f8ce5` (November 29, 2026), the full release list of version `d484004` (November 27–28, 2026), the cases where other engines are ahead, and the method.

## The current version (`5b5d65a`)

Version `5b5d65a` gives the same Qwen4 answers as `780bccb`: 151 of 151 test answers identical, December 23, 2026, on the same card and model file. It reads and writes faster. Qwen4-35B-A3B UD-IQ4_XS on one Radeon RX 7900 XTX capped at 291 W, a prompt of 30,105 tokens, 200 tokens written, the same file and settings on both versions, `5b5d65a` measured on an engine built from the engine source of this version, the rotated 4-bit cache q4_0h, in tokens a second:

| Context and mode | Reads, `780bccb` | Reads, `5b5d65a` | Writes, `780bccb` | Writes, `5b5d65a` |
|---|---:|---:|---:|---:|
| 262,144, plain (mean of two runs) | 1,616 | **2,165** | 130 | **137** |
| 131,072, plain (one run) | 1,817 | **2,276** | 131 | **137** |
| 131,072, drafting one token (one run) | 1,618 | **2,259** | 168 | **177** |

The figures below were measured on `d85535a` and keep that label.

**Accuracy on `d85535a`.** Measured on December 14, 2026 on the engine as shipped in the image (Qwen4-35B-A3B UD-IQ4_XS, one Radeon RX 7900 XTX):

| Check | LexiEngine `d85535a` |
|---|---:|
| Ten facts recalled from a 57,204-token prompt | 10 of 10 |
| Ten facts recalled from a 130,591-token prompt | 10 of 10 |
| Ten facts recalled from a 234,993-token prompt | 10 of 10 |
| Ten facts recalled from a 467,827-token prompt | 10 of 10 |
| Agent coding tasks completed (4 tools, up to 12 turns, end state checked), plain | 24 of 24 |
| The same with the draft head | 24 of 24 |
| The same transcript with the draft head as without it | 24 of 24 |
| Tool calls valid against their schemas, plain and drafting | 113 of 113 each |
| Structured requests answered with the right tool and every value right | 90 of 90 |
| Plain questions answered without a tool call | 10 of 10 |

Recall rows: 262,144-token context (524,288 for the 467,827-token prompt) with the rotated 4-bit cache (q4_0h). Agent and structured rows: 65,536-token context, q4_1 cache.

**Speed on `d85535a`.** Measured on the engine as shipped in the image, model files read from NVMe; one Radeon RX 7900 XTX capped at 291 W, one request at a time, nothing else running. Qwen4-35B-A3B UD-IQ4_XS at a 65,536-token context, 256 tokens written after each prompt, medians of 3 runs. LexiEngine and llama.cpp draft one token ahead with the model's own draft head; on LexiEngine the text is the same as without it. LexiEngine `d85535a` on December 14, 2026 and `f13f84e` on December 12; llama.cpp b13335 on December 15, 2026, with the same file, card and prompts.

| Writes after a prompt of | LexiEngine `d85535a`, drafting | plain | LexiEngine `f13f84e`, drafting | plain | llama.cpp b13335, drafting | plain |
|---|---:|---:|---:|---:|---:|---:|
| 45 tokens | **198.7 tok/s** | **162.7 tok/s** | 199.1 tok/s | 162.4 tok/s | 115.9 tok/s | 101.8 tok/s |
| 3,659 tokens | **189.4 tok/s** | **155.0 tok/s** | 189.5 tok/s | 154.7 tok/s | 114.6 tok/s | 100.6 tok/s |
| 14,339 tokens | **188.3 tok/s** | **151.5 tok/s** | 188.9 tok/s | 152.2 tok/s | 112.0 tok/s | 98.5 tok/s |
| 57,549 tokens | **181.1 tok/s** | **145.7 tok/s** | 178.6 tok/s | 147.0 tok/s | 103.6 tok/s | 91.7 tok/s |

LexiEngine `d85535a` reads prompts of 3,659, 14,339 and 57,549 tokens at 2,783, 2,851 and 2,796 tok/s (`f13f84e`: 2,452, 2,462 and 2,432; llama.cpp b13335: 2,561, 2,726 and 2,527). Large Q8_0 weight products now take 64 prompt tokens per GPU workgroup, which is where the faster reading against `f13f84e` comes from.

**Long context on `d85535a`.** LexiEngine and llama.cpp b13335, one after another on December 15, 2026, on the same card and model file: 262,144-token context, 256 tokens written, one run a cell, a 4-bit cache on each: rotated q4_0h on LexiEngine, q4_0 on llama.cpp. First token and reads are from the runs without drafting. Against `f13f84e` (December 12), `d85535a` gives the first token sooner: 57.7 s instead of 63.8 after 129,877 tokens, 117.8 instead of 129.1 after 250,348 and 261.2 instead of 291.5 after 503,973 (December 14).

| Prompt tokens | First token: LexiEngine | llama.cpp | Reads: LexiEngine | llama.cpp | Writes, drafting: LexiEngine | llama.cpp | Writes: LexiEngine | llama.cpp |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 31,093 | 12.8 s | **11.4 s** | 2,440 tok/s | **2,770 tok/s** | **184.7 tok/s** | 104.8 tok/s | **149.6 tok/s** | 93.3 tok/s |
| 62,383 | 26.3 s | **24.4 s** | 2,388 tok/s | **2,591 tok/s** | **183.6 tok/s** | 102.4 tok/s | **145.9 tok/s** | 91.5 tok/s |
| 129,877 | 56.3 s | **54.5 s** | 2,316 tok/s | **2,400 tok/s** | **164.4 tok/s** | 99.1 tok/s | **136.6 tok/s** | 87.9 tok/s |
| 250,348 | **115.1 s** | 115.2 s | **2,188 tok/s** | 2,184 tok/s | **150.0 tok/s** | 88.0 tok/s | **125.5 tok/s** | 80.4 tok/s |

After a 503,973-token prompt (524,288-token context, December 15, 2026) LexiEngine gives the first token in 261.8 s and writes 116.2 tok/s with the draft head (101.9 without it).

**MedGemma 2 E4B on `d85535a`.** Q4_K_M, 65,536-token context, December 15, 2026, the better of two runs:

| What | LexiEngine `d85535a` | LexiEngine `f13f84e` |
|---|---:|---:|
| Writes after a 31 / 3,554 / 13,970 / 56,123-token prompt | 150.1 / 141.9 / 127.2 / 87.4 tok/s | 152.1 / 143.0 / 127.2 / 87.2 tok/s |
| Reads a 3,554 / 13,970 / 56,123-token prompt | 6,070 / 5,090 / 3,080 tok/s | 6,109 / 5,049 / 3,047 tok/s |

## Version `f13f84e` (December 12, 2026)

**Drafting.** Measured on December 12, 2026 on the engine as shipped in `f13f84e`, with Qwen4-35B-A3B UD-IQ4_XS: 24 agent coding sessions (4 tools, up to 12 turns, 65,536-token context), once plain and once with the model's own draft head one token ahead. Every tool call was valid against its schema (121 of 121 plain, 120 of 120 drafting).

**Accuracy on `f13f84e`.** Measured on December 12, 2026 on the engine as shipped in the image, with the same model file, card, requests and settings as the `4431349` run below (Qwen4-35B-A3B UD-IQ4_XS, one Radeon RX 7900 XTX):

| Check | LexiEngine `f13f84e` |
|---|---:|
| Ten facts recalled from a 57,204-token prompt | 10 of 10 |
| Ten facts recalled from a 130,591-token prompt | 10 of 10 |
| Ten facts recalled from a 234,993-token prompt | 10 of 10 |
| Ten facts recalled from a 467,827-token prompt | 10 of 10 |
| Tool calls valid against their schemas, 24 agent coding sessions, plain | 121 of 121 |
| The same with the draft head | 120 of 120 |
| Structured requests answered with the right tool and every value right | 90 of 90 |
| Plain questions answered without a tool call | 10 of 10 |

Recall rows: 262,144-token context (524,288 for the 467,827-token prompt) with the rotated 4-bit cache (q4_0h). Agent and structured rows: 65,536-token context, q4_1 cache.

**Speed on `f13f84e`.** Measured on December 12, 2026 on the engine as shipped in the image, with the same scripts, prompts, settings and model files (read from NVMe) as the `4431349` tables below; one Radeon RX 7900 XTX capped at 291 W, nothing else running. Qwen4-35B-A3B UD-IQ4_XS at a 65,536-token context, 256 tokens written after each prompt, medians of 3 runs; the draft head runs at depth 1. The llama.cpp b13132 column is from December 10, 2026 (same file, card and settings; tables below).

| Writes after a prompt of | LexiEngine `f13f84e` | with the draft head | LexiEngine `4431349` | with the draft head | llama.cpp b13132 |
|---|---:|---:|---:|---:|---:|
| 45 tokens | 162.4 tok/s | **199.1 tok/s** | 158.7 tok/s | 193.4 tok/s | 98.0 tok/s |
| 3,659 tokens | 154.7 tok/s | **189.5 tok/s** | 152.2 tok/s | 185.2 tok/s | 96.5 tok/s |
| 14,339 tokens | 152.2 tok/s | **188.9 tok/s** | 151.2 tok/s | 182.1 tok/s | 93.9 tok/s |
| 57,549 tokens | 147.0 tok/s | **178.6 tok/s** | 145.8 tok/s | 174.4 tok/s | 85.0 tok/s |

It reads prompts of 3,659, 14,339 and 57,549 tokens at 2,452, 2,462 and 2,432 tok/s (2,435, 2,490 and 2,448 with the draft head).

**Long context on `f13f84e`.** The same day, 262,144-token context (524,288 for the last row), 256 tokens written, one run a cell, with the rotated 4-bit cache (q4_0h) and with q4_1:

| Prompt tokens | Cache | First token: `f13f84e` | `4431349` | Reads: `f13f84e` | `4431349` | Writes: `f13f84e` | `4431349` | Writes, drafting: `f13f84e` | `4431349` |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 129,877 | q4_0h | **63.8 s** | 64.2 s | **2,052 tok/s** | 2,040 tok/s | **136.9 tok/s** | 133.2 tok/s | **169.1 tok/s** | 167.8 tok/s |
| 250,348 | q4_0h | **129.1 s** | 130.1 s | **1,947 tok/s** | 1,934 tok/s | **125.3 tok/s** | 122.9 tok/s | 146.1 tok/s | **149.4 tok/s** |
| 503,973 | q4_0h | 291.5 s | **287.6 s** | 1,760 tok/s | **1,766 tok/s** | **102.4 tok/s** | 102.0 tok/s | 115.4 tok/s | |
| 129,877 | q4_1 | **60.3 s** | 60.9 s | **2,169 tok/s** | 2,152 tok/s | **137.4 tok/s** | 133.5 tok/s | **167.1 tok/s** | 164.4 tok/s |
| 250,348 | q4_1 | **123.1 s** | 124.0 s | **2,044 tok/s** | 2,028 tok/s | **126.5 tok/s** | 116.6 tok/s | **145.6 tok/s** | 142.6 tok/s |
| 503,973 | q4_1 | **294.9 s** | 296.5 s | **1,739 tok/s** | 1,731 tok/s | **102.5 tok/s** | 99.7 tok/s | **117.9 tok/s** | 116.8 tok/s |

**Qwen3.8 Flash-Next (94 GB) on the same 24 GB card, `f13f84e`.** UD-IQ4_XS at a 262,144-token context with the 4-bit cache, 32 tokens written after each prompt, two runs each on December 12, 2026 (`4431349`: one run, December 10):

| Prompt tokens | First token: `f13f84e` | `4431349` | Prompt rate: `f13f84e` | `4431349` | Writes: `f13f84e` | `4431349` |
|---:|---:|---:|---:|---:|---:|---:|
| 15,998 | 27.5 / 27.2 s | 26.2 s | 582 / 588 tok/s | 610 tok/s | 7.3 / 7.3 tok/s | 7.7 tok/s |
| 31,997 | 45.0 / 43.6 s | 43.0 s | 711 / 734 tok/s | 744 tok/s | 19.1 / 19.0 tok/s | 20.5 tok/s |
| 63,988 | 87.7 / 81.7 s | 80.9 s | 730 / 783 tok/s | 791 tok/s | 14.3 / 14.3 tok/s | 15.1 tok/s |

**MedGemma 2 E4B on `f13f84e`.** Q4_K_M, 65,536-token context, the model file the all-in-one image carries, read from NVMe; the better of two runs, as in the `ad31b74` row below (December 6, 2026):

| What | LexiEngine `f13f84e` | LexiEngine `ad31b74` |
|---|---:|---:|
| Writes after a 31 / 3,554 / 13,970 / 56,123-token prompt | **152.1 / 143.0 / 127.2 / 87.2 tok/s** | 148.8 / 140.9 / 125.1 / 86.4 tok/s |
| Reads a 3,554 / 13,970 / 56,123-token prompt | **6,109 / 5,049 / 3,047 tok/s** | 5,834 / 4,798 / 2,942 tok/s |

## Measured on version `4431349` (December 10, 2026)

`4431349` changes how Qwen4-35B-A3B runs on Vulkan. Measured on December 10, 2026 on `0cb62e8` on one Radeon RX 7900 XTX (Qwen4-35B-A3B UD-IQ4_XS, 65,536-token context, 3 runs a cell, medians): 158.9 tokens a second writing after a 45-token prompt and 146.1 after 57,549 tokens; 194.3 and 176.7 with the model's own draft head; reading a prompt at 2,426 to 2,452 tokens a second. `ad31b74`, measured again the same day on this file, wrote 19.2 to 19.6 and read 701 to 757 tokens a second. This table uses the UD-IQ4_XS file of the model. It is not comparable with the table published for `ad31b74`, which used UD-Q4_K_M; `ad31b74` was measured again here, on the same UD-IQ4_XS file, the same day. The figures were measured on `0cb62e8`; `4431349` differs from it only in how prompts are read for models wider than 2,048 values, which this model is not. Measured again on `4431349` the same day, the Qwen4-35B-A3B figures are within 2% of those of `0cb62e8`: 158.7 and 145.8 tokens a second writing, 193.4 and 174.4 with the draft head, 2,423 to 2,457 reading. Qwen3.8 Flash-Next (94 GB, on the same 24 GB card, 262,144-token context) was measured on `4431349` on December 10, 2026: the first token came 26.2, 43.0 and 80.9 seconds after prompts of 16k, 32k and 64k tokens (`ad31b74`, measured on another day, December 6: 36.3, 70.1 and 136.4 seconds), and it read those prompts at 610, 744 and 791 tokens a second (441, 456 and 469). With drafting on both engines at depth 1 on `4431349`, LexiEngine wrote 174.4 to 193.4 tokens a second and llama.cpp b13132, with its own draft mode, 100.2 to 110.9. At long context on `4431349`, with a 4-bit cache of the same size on both engines (rotated q4_0h on LexiEngine, q4_0 on llama.cpp) and one run a cell: after a 250,348-token prompt LexiEngine gave the first token in 130.1 seconds and wrote 122.9 tokens a second, llama.cpp b13132 429.0 seconds and 67.9; after 129,877 tokens, 64.2 seconds and 133.2 against 164.6 and 78.4; after 503,973 tokens at a 524,288-token context LexiEngine gave the first token in 287.6 seconds and wrote 102.0 tokens a second.

**Long context, version `4431349`.** LexiSuite is tuned for long context. Measured on December 10, 2026: Qwen4-35B-A3B UD-IQ4_XS at a 262,144-token context (524,288 for the last row), with a 4-bit cache of the same size on both engines: rotated (q4_0h) on LexiEngine, q4_0 on llama.cpp, which has no rotated type. The same model file, one Radeon RX 7900 XTX capped at 291 W, nothing else running, 256 tokens written after each prompt, one run a cell. Drafting is one token ahead on both engines, each with the head inside the model file.

| Prompt tokens | First token: LexiEngine | llama.cpp b13132 | Reads: LexiEngine | llama.cpp | Writes: LexiEngine | llama.cpp | Writes, drafting: LexiEngine | llama.cpp |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 129,877 | **64.2 s** | 164.6 s | **2,040 tok/s** | 792 tok/s | **133.2 tok/s** | 78.4 tok/s | **167.8 tok/s** | 89.3 tok/s |
| 250,348 | **130.1 s** | 429.0 s | **1,934 tok/s** | 586 tok/s | **122.9 tok/s** | 67.9 tok/s | **149.4 tok/s** | 82.4 tok/s |
| 503,973 | 287.6 s | | 1,766 tok/s | | 102.0 tok/s | | | |

**Long context with q4_1 on both engines, version `4431349`.** The same measurement with the same 4-bit cache type, q4_1, on both engines (December 10, 2026, one run a cell).

| Prompt tokens | First token: LexiEngine | llama.cpp b13132 | Reads: LexiEngine | llama.cpp | Writes: LexiEngine | llama.cpp | Writes, drafting: LexiEngine | llama.cpp |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 129,877 | **60.9 s** | 156.1 s | **2,152 tok/s** | 846 tok/s | **133.5 tok/s** | 77.2 tok/s | **164.4 tok/s** | 93.0 tok/s |
| 250,348 | **124.0 s** | 408.5 s | **2,028 tok/s** | 618 tok/s | **116.6 tok/s** | 66.9 tok/s | **142.6 tok/s** | 81.4 tok/s |
| 503,973 | 296.5 s | | 1,731 tok/s | | 99.7 tok/s | | 116.8 tok/s | |

In both tables the 503,973-token prompt ran on LexiEngine at a 524,288-token context.

Measured on December 10, 2026 on version `0cb62e8`. Qwen4-35B-A3B UD-IQ4_XS at a 65,536-token context, served over the chat API: 256 tokens written after each prompt, temperature 0, thinking off. One Radeon RX 7900 XTX capped at 291 W, Intel i7-9700, one request at a time, nothing else running, the model read from NVMe. Each cell is the median of 3 runs; the draft head ran at depth 1 (at most one drafted token a round). llama.cpp b13132 is the official Vulkan release build (on this box since December 9, 2026); b13141 came out on December 10 and was not used, so that every llama.cpp row of the day is the same build. This table uses the UD-IQ4_XS file of the model. It is not comparable with the table published for `ad31b74`, which used UD-Q4_K_M; `ad31b74` was measured again here, on the same UD-IQ4_XS file, the same day.

| What | LexiEngine `0cb62e8` | with the draft head | LexiEngine `ad31b74`, same day | llama.cpp b13132 |
|---|---:|---:|---:|---:|
| Writes after a 45-token prompt | 158.9 tok/s | **194.3 tok/s** | 19.6 tok/s | 98.0 tok/s |
| Writes after a 3,659-token prompt | 152.4 tok/s | **185.3 tok/s** | 19.3 tok/s | 96.5 tok/s |
| Writes after a 14,339-token prompt | 151.1 tok/s | **185.5 tok/s** | 19.3 tok/s | 93.9 tok/s |
| Writes after a 57,549-token prompt | 146.1 tok/s | **176.7 tok/s** | 19.2 tok/s | 85.0 tok/s |
| Reads a 3,659-token prompt | 2,450 tok/s | 2,414 tok/s | 757 tok/s | **2,533 tok/s** |
| Reads a 14,339-token prompt | 2,452 tok/s | 2,472 tok/s | 724 tok/s | **2,603 tok/s** |
| Reads a 57,549-token prompt | 2,426 tok/s | **2,441 tok/s** | 701 tok/s | 1,812 tok/s |

On `0cb62e8` LexiEngine writes at 146.1 to 158.9 tok/s (176.7 to 194.3 with the draft head) after prompts of 45 to 57,549 tokens and reads prompts at 2,426 to 2,452 tok/s. Against `ad31b74`, measured the same day on the same card: writing +661% to +711%, reading +224% to +246%. Against llama.cpp b13132, the same day, same file and card: LexiEngine is ahead in writing at 4 of 4 prompt lengths and in reading at 1 of 3. Where llama.cpp is ahead the table shows it in bold.

**Drafting on both engines, version `4431349`.** Measured on December 10, 2026, the same file, card and settings as above; each engine drafts with the head inside the model file, at depth 1 (at most one drafted token a round); medians of 3 runs. llama.cpp b13132 ran with its own draft mode (`--spec-type draft-mtp`). Its plain column was measured the same morning (December 10, 05:44), with the same build, file and card.

| Writes after a prompt of | LexiEngine `4431349`, plain | llama.cpp b13132, plain | LexiEngine `4431349`, drafting | llama.cpp b13132, drafting |
|---|---:|---:|---:|---:|
| 45 tokens | 158.7 tok/s | 98.0 tok/s | **193.4 tok/s** | 109.1 tok/s |
| 3,659 tokens | 152.2 tok/s | 96.5 tok/s | **185.2 tok/s** | 110.9 tok/s |
| 14,339 tokens | 151.2 tok/s | 93.9 tok/s | **182.1 tok/s** | 108.5 tok/s |
| 57,549 tokens | 145.8 tok/s | 85.0 tok/s | **174.4 tok/s** | 100.2 tok/s |

### Qwen3.8 Flash-Next (94 GB) on one 24 GB card, version `4431349`

Measured on December 10, 2026 on version `4431349`: Qwen3.8 Flash-Next UD-IQ4_XS at a 262,144-token context with the 4-bit key/value cache, served over the chat API, 32 tokens written after each prompt, one run each, the same card and machine as the table above, nothing else running. The model is four times the card's memory; the engine keeps the experts it needs on the card and reads the rest from the drive. The right-hand columns are version `ad31b74`, measured on December 6, 2026 the same way; its 16k cell is the second of two runs that day (the first gave 56.9 s, 281 and 4.5 tok/s).

| Prompt tokens | Time to the first token | Prompt rate | Writes after it | `ad31b74`: first token | `ad31b74`: prompt rate | `ad31b74`: writes |
|---:|---:|---:|---:|---:|---:|---:|
| 15,998 | 26.2 s | 610 tok/s | 7.7 tok/s | 36.3 s | 441 tok/s | 7.8 tok/s |
| 31,997 | 43.0 s | 744 tok/s | 20.5 tok/s | 70.1 s | 456 tok/s | 19.4 tok/s |
| 63,988 | 80.9 s | 791 tok/s | 15.1 tok/s | 136.4 s | 469 tok/s | 14.6 tok/s |

Flash-Next was also served on the engine binary taken from the published image itself on December 10, 2026, with the same settings: four of four requests were answered correctly (an arithmetic question, a Rust function of 424 tokens, a three-turn conversation, and a tool call returned as a structured call), with no error in the server's log. The first build of this image, `0cb62e8`, could not answer with this model; see the release notes.

### Accuracy against llama.cpp b13132, version `4431349`

**LexiEngine `4431349` recalled every planted fact from prompts of 57,204 to 467,827 tokens, and every tool call it made in 24 agent coding sessions was valid.** The same model file, card and requests on both engines: Qwen4-35B-A3B UD-IQ4_XS on one Radeon RX 7900 XTX, temperature 0, thinking off, measured on December 10 and 11, 2026.

| Check | LexiEngine `4431349` | llama.cpp b13132 |
|---|---:|---:|
| Ten facts recalled from a 57,204-token prompt | 10 of 10 | 10 of 10 |
| Ten facts recalled from a 130,591-token prompt | 10 of 10 | 10 of 10 |
| Ten facts recalled from a 234,993-token prompt | 10 of 10 | 10 of 10 |
| Ten facts recalled from a 467,827-token prompt | 10 of 10 | |
| Tool calls valid against their schemas, in 24 agent coding sessions (4 tools, up to 12 turns) | 120 of 120 | 115 of 115 |

Recall rows: ten notes are spread through the prompt and all ten are asked for at the end. 262,144-token context (524,288 for the 467,827-token prompt, which ran on LexiEngine), with a 4-bit cache of the same size on both engines: rotated (q4_0h) on LexiEngine, q4_0 on llama.cpp, which has no rotated type. Tool-call row: 65,536-token context, q4_1 cache on both engines. One run a row.

## Older version: `ad31b74` (December 6, 2026)

Everything in this section was measured on version `ad31b74` (December 6, 2026), or on code it shares unchanged with `990f5c8`, as each table says. One Radeon RX 7900 XTX capped at 291 W, Intel i7-9700, one request at a time, nothing else running. Each engine read the same model file. **Bold** marks the faster engine in each row.

### Qwen4-35B-A3B against llama.cpp b13023

Qwen4-35B-A3B UD-Q4_K_M at a 65,536-token context, served over the chat API: 256 tokens written after each prompt, temperature 0, thinking off. LexiEngine `ad31b74` on December 6, 2026; llama.cpp b13023 (Vulkan, the newest release that day) on December 5, 2026. The draft head is the one inside the model file. With it on, every drafted token is checked by the full model, so the text is the same, token for token.

| What | LexiEngine | LexiEngine with the draft head | llama.cpp b13023 |
|---|---:|---:|---:|
| Writes after a 45-token prompt | 99.5 tok/s | **134.9 tok/s** | 92.5 tok/s |
| Writes after a 3,659-token prompt | 92.6 tok/s | **120.9 tok/s** | 90.8 tok/s |
| Writes after a 14,339-token prompt | 91.9 tok/s | **120.3 tok/s** | 89.6 tok/s |
| Writes after a 57,550-token prompt | 89.8 tok/s | **117.7 tok/s** | 80.8 tok/s |
| Reads a 3,659-token prompt | 845 tok/s | 869 tok/s | **2,427 tok/s** |
| Reads a 14,339-token prompt | 1,066 tok/s | 1,080 tok/s | **2,566 tok/s** |
| Reads a 57,550-token prompt | 1,217 tok/s | 1,028 tok/s | **1,808 tok/s** |

LexiEngine writes faster than llama.cpp at every prompt length, without the draft head and more so with it. llama.cpp reads long prompts faster, 1.5 to 2.9 times; prompt reading on this model is the next piece of engine work. Strata 0.2.28 was not run on this model: its general engine does not read this file.

### MedGemma 2 against llama.cpp b13023

The same test as the Qwen4 table: 65,536-token context, Q4_K_M files we converted from the published weights. LexiEngine `ad31b74` on December 6, 2026; llama.cpp b13023 on December 6, 2026.

| What | LexiEngine | llama.cpp b13023 |
|---|---:|---:|
| MedGemma 2 E4B: writes after a 31-token prompt | **148.8 tok/s** | 130.5 tok/s |
| Same, after a 3,554-token prompt | **140.9 tok/s** | 125.2 tok/s |
| Same, after a 13,970-token prompt | **125.1 tok/s** | 118.0 tok/s |
| Same, after a 56,123-token prompt | 86.4 tok/s | **97.5 tok/s** |
| MedGemma 2 E4B: reads a 3,554 / 13,970 / 56,123-token prompt | **5,834** / 4,798 / 2,942 tok/s | 5,535 / **5,257** / **3,329** tok/s |
| MedGemma 2 26B-A4B: writes after a 35 / 3,558 / 13,974 / 56,127-token prompt | 94.3 / 90.6 / 85.9 / 70.1 tok/s | **136.3 / 126.1 / 119.8 / 104.0 tok/s** |
| MedGemma 2 26B-A4B: reads a 3,558 / 13,974 / 56,127-token prompt | 196 / 193 / 182 tok/s | **2,591 / 2,530 / 1,501 tok/s** |

On the small E4B model LexiEngine writes faster up to about 14,000 tokens of prompt. On the 26B mixture-of-experts model llama.cpp is clearly ahead: LexiEngine still computes that model's experts one token at a time while it reads a prompt. Grouping them is the work that closes this gap. Both engines ran the same chat, tool-call and thinking tests to the end.

### Inkling-2-Mini against Strata 0.2.28

Inkling-2-Mini (the 18.9 GB NVFP4exp-Q8 file with its draft head and picture tower) on LexiEngine's own Inkling runner, whose code is the same in `ad31b74` as in `990f5c8`; measured on `990f5c8` on December 5, 2026. Strata 0.2.28 (its Inkling engine 0.1.73, the newest release that day) was measured on December 6, 2026. Strata's 4-bit cache is refused on this card ("not supported on the HIP backend"), so it ran with its 8-bit cache; LexiEngine is shown with both.

| What | LexiEngine, 4-bit cache | LexiEngine, 8-bit cache | Strata 0.2.28, 8-bit cache |
|---|---:|---:|---:|
| Reads a 4,096-token prompt | **2,589 tok/s** | 2,534 tok/s | 2,302 tok/s |
| Writes after it | **75.6 tok/s** | 73.0 tok/s | 64.9 tok/s |
| Reads a 16,384-token prompt | **2,443 tok/s** | 2,410 tok/s | 2,121 tok/s |
| Writes after it (with the draft head) | **74.0 tok/s (143.2)** | 71.1 tok/s (141.2) | 54.2 tok/s |
| Reads a 261,632-token prompt | **1,228 tok/s** | 1,228 tok/s | 828 tok/s |
| Writes after it | **57.9 tok/s** | 49.6 tok/s | 12.7 tok/s |

With the draft head on, the text was identical to plain generation in every run.

### Qwen3.8 Flash-Next (94 GB) on one 24 GB card

LexiEngine `ad31b74` at a 262,144-token context on December 6, 2026. The model is four times the card's memory; the engine keeps the experts it needs on the card and reads the rest from the drive.

| Prompt tokens | Time to the first token | Prompt rate | Writes after it |
|---:|---:|---:|---:|
| 16k | 36.3 s | 441 tok/s | 7.8 tok/s |
| 32k | 70.1 s | 456 tok/s | 19.4 tok/s |
| 64k | 136.4 s | 469 tok/s | 14.6 tok/s |
| 128k | 274.4 s | 466 tok/s | 10.6 tok/s |
| 256k | 572.1 s | 448 tok/s | the model ended its answer at the first token |

Strata was not run on Flash-Next on this version: the model pack it converts for itself has to be rebuilt first. The last comparison, on version `d484004`, is further down this page under its own date.

## Measured on version `996260c` (December 1, 2026)

LexiEngine only. One Radeon RX 7900 XTX, one run each, December 1, 2026, version `996260c`. The right column is the same run on version `2922c5c` (November 30).

| | `996260c` | `2922c5c` |
|---|---:|---:|
| Inkling-2-Mini, 4-bit cache: reads a 16,384-token prompt | 2,572.3 tok/s | 2,471.4 tok/s |
| Same, generates after it (with the draft head) | 65.4 tok/s (141.7) | 62.9 tok/s (137.0) |
| Same, reads a 261,632-token prompt | 1,568.4 tok/s | 1,525.7 tok/s |
| Same, generates after it (with the draft head) | 52.0 tok/s (67.4) | 50.1 tok/s (64.9) |
| Inkling-2-Mini, 8-bit cache: reads a 16,384-token prompt, then generates (with the draft head) | 2,538.9 tok/s, 63.6 tok/s (139.9) | 2,436.8 tok/s, 61.0 tok/s (135.2) |
| Same, a 261,632-token prompt | 1,554.0 tok/s, 45.4 tok/s | 1,483.8 tok/s, 43.7 tok/s |
| Qwen3.8 Flash-Next, 262,144-token context: generates after a 16k / 64k / 128k prompt | 7.39 / 12.54 / 9.46 tok/s | 6.90 / 12.73 / 9.54 tok/s |
| Same, time to the first token at 16k / 64k / 128k | 36.5 / 135.2 / 279.0 s | 37.5 / 132.2 / 266.7 s |
| Same, a 256k prompt (255,999 tokens): time to the first token, prompt rate | 574.2 s, 446 tok/s | 559.6 s, 457 tok/s |

Drafted output was identical to plain output in every Inkling run. Flash-Next is level within the about 3% this machine drifts between runs, except the first token after the 128k prompt, 4.6% later in this run; neither version was run twice. At 256k the prompt fills the context and the reply ends at its first token, as before.

Inkling-2-Mini at 4,096 tokens on this version: 4-bit cache 2,632.6 tok/s on the prompt, 66.6 tok/s generating (143.3 with the draft head); 8-bit cache 2,585.6, 65.4 (143.1). Flash-Next prompt processing in these runs: 439 / 473 / 459 / 446 tok/s at 16k / 64k / 128k / 256k.

## Measured on version `2922c5c` (November 30, 2026)

LexiEngine only. One Radeon RX 7900 XTX, one run each, November 30, 2026, version `2922c5c`. The right column is the same run on version `45f8ce5` (November 29).

| | `2922c5c` | `45f8ce5` |
|---|---:|---:|
| Inkling-2-Mini, 4-bit cache: reads a 16,384-token prompt | 2,471.4 tok/s | 2,177.6 tok/s |
| Same, generates after it (with the draft head) | 62.9 tok/s (137.0) | 61.2 tok/s (132.6) |
| Same, reads a 261,632-token prompt | 1,525.7 tok/s | 1,152.7 tok/s |
| Same, generates after it (with the draft head) | 50.1 tok/s (64.9) | 50.0 tok/s (68.1) |
| Inkling-2-Mini, 8-bit cache: reads a 16,384-token prompt, then generates (with the draft head) | 2,436.8 tok/s, 61.0 tok/s (135.2) | 2,155.7 tok/s, 61.0 tok/s (131.6) |
| Same, a 261,632-token prompt | 1,483.8 tok/s, 43.7 tok/s | 1,140.4 tok/s, 43.4 tok/s |
| Qwen3.8 Flash-Next, 262,144-token context: generates after a 16k / 64k / 128k prompt | 6.90 / 12.73 / 9.54 tok/s | 7.64 / 12.49 / 9.56 tok/s |
| Same, time to the first token at 16k / 64k / 128k | 37.5 / 132.2 / 266.7 s | 36.4 / 145.3 / 295.8 s |

Drafted output was identical to plain output in every Inkling run. Drafted generation after the 261,632-token prompt was 64.9 tok/s in this run against 68.1 on `45f8ce5`; drafted speed follows how many proposals the text accepts, and neither run was repeated. These are single runs on a machine that drifts about 3% between runs. Flash-Next after the 16k prompt generated at 6.90 tok/s in this run against 7.64 on `45f8ce5`, and its first token came 1.1 s later; the generation code did not change between the versions, and the cause was not separated from run-to-run drift. At 256k the prompt fills the context and the reply ends at its first token, as before.

Inkling-2-Mini at 4,096 tokens on version `2922c5c`: 4-bit cache 2,541.9 tok/s on the prompt, 65.0 tok/s generating (138.2 with the draft head); 8-bit cache 2,497.5, 62.9 (138.3). Flash-Next prompt processing in these runs: 426 / 484 / 480 / 457 tok/s at 16k / 64k / 128k / 256k.

## Measured on version `45f8ce5` (November 29, 2026)

This table was measured on version `45f8ce5` on November 29, 2026: LexiEngine only, one run each, Radeon RX 7900 XTX capped at 291 W, Intel i7-9700, the engine compiled with Rust 1.100.1. It covers what changed in that version; the right column is the same run on version `d484004`. At 4,096 and 16,384 tokens the 4-bit Inkling figures of this run are a few percent under those of `d484004`; both are single runs on a box that drifts about 3% between runs, and the cause was not separated from that drift. The 8-bit Inkling runs, the 4-bit run at 261,632 tokens and the Flash-Next runs at 64k and 128k shared the machine with a large file upload, which can only have lowered them. Drafted output was identical to plain output in every Inkling run.

| What (version `45f8ce5`, November 29, 2026) | `45f8ce5` | `d484004` (November 27–28) |
|---|---:|---:|
| Inkling-2-Mini, 4-bit K/V cache: prompt processing at 16,384 tokens | 2,177.6 tok/s | 2,244 tok/s |
| Same, generation after it (with the model's draft head) | 61.2 tok/s (132.6) | 64.6 tok/s (131.1) |
| Same, prompt processing at 261,632 tokens | 1,152.7 tok/s | 1,157 tok/s |
| Same, generation after it (with the draft head) | 50.0 tok/s (68.1) | 48.7 tok/s (63.2) |
| Inkling-2-Mini, 8-bit K/V cache (new): 16,384-token prompt, then generation (with the draft head) | 2,155.7 tok/s, 61.0 tok/s (131.6) | not available |
| Same, 261,632-token prompt, then generation | 1,140.4 tok/s, 43.4 tok/s | not available |
| Qwen3.8 Flash-Next (94 GB) at a 262,144-token context, 4-bit K/V cache, through the server: generation after a 16k prompt | 7.64 tok/s | 5.31 tok/s |
| Same, generation after a 64k prompt | 12.49 tok/s | 9.43 tok/s |
| Same, generation after a 128k prompt | 9.56 tok/s | 6.58 tok/s |
| Same, time to first token at 16k / 64k / 128k | 36.4 / 145.3 / 295.8 s | 37.4 / 143.6 / 295.7 s |

Inkling-2-Mini at 4,096 tokens on version `45f8ce5`: 4-bit cache 2,296.7 tok/s on the prompt, 64.2 tok/s generating (131.7 with the draft head); 8-bit cache 2,166.4, 57.8 (129.5). Flash-Next prompt processing in these runs: 439 / 440 / 433 tok/s at 16k / 64k / 128k.

## Full release list (version `d484004`, November 28, 2026)

All tables in this part were measured on version `d484004` on November 28, 2026 (Inkling-2-Mini: November 27–28), against
**llama.cpp b12823** and, on Qwen3.8 Flash-Next, **Strata 0.2.23** (its Linux RX 7900 engine 0.1.69, the build that the 0.2.23 release installs on this card). llama.cpp b12823 (published November 27, 2026) was the most recent llama.cpp release when the run started on November 28; it ran as the official Vulkan build on the RX 7900 XTX and the official CUDA 12.8 build on the RTX 2060. A short check on the 27B before the run put it level with b12722 on this card (2,048-token prompt 892.5 against 889.9 tok/s, generation 38.52 against 37.72 tok/s). Generation is tokens per second after the first
token; each value is one run. The LexiEngine binary for these runs was compiled with Rust 1.100.0-beta.7; the image carries the same source compiled with Rust 1.100.1.

### Qwen3.8 27B Q4_K_M at a 262,144-token context, 4-bit K/V cache, draft-head speculation on both

One fixed TurboFCFusion configuration, the one this model is served with every day (batch 2048/512, at most 2 drafted tokens). Radeon RX 7900 XTX capped at 291 W, Intel i7-9700, one slot, nothing else running.

| Prompt tokens | Generation, LexiEngine | Generation, llama.cpp b12823 | First token, LexiEngine | First token, llama.cpp b12823 |
|---:|---:|---:|---:|---:|
| 62 (story) | **75.18 tok/s** | 56.37 tok/s | **0.192 s** | 0.357 s |
| 76 (code) | **73.55 tok/s** | 66.30 tok/s | **0.173 s** | 0.598 s |
| 3,631 | **70.10 tok/s** | 59.90 tok/s | **4.116 s** | 5.138 s |
| 33,002 | **67.77 tok/s** | 61.68 tok/s | **41.3 s** | 54.1 s |
| 133,561 | **48.32 tok/s** | 36.79 tok/s | **226.8 s** | 439.2 s |
| 253,291 | **38.13 tok/s** | 27.76 tok/s | **566.3 s** | 1,378 s |
| 261,896 | **37.87 tok/s** | 25.70 tok/s | **598.1 s** | 1,463 s |

LexiEngine was ahead in every one of the 14 comparisons in this table that both engines finished.

### An agentic coding session on the same configuration

32 turns on one conversation, with cached history growing to 71,517 tokens. Radeon RX 7900 XTX capped at 291 W, Intel i7-9700, one slot, nothing else running.

| | LexiEngine | llama.cpp b12823 |
|---|---:|---:|
| Whole session | **207.5 s** | 295.4 s |
| Mean generation | **63.4 tok/s** | 50.0 tok/s |

LexiEngine was ahead in both comparisons of this table.

### Default settings, three models, both cards

4,096-token context, each engine's defaults, no speculation. Generation is listed in story / mid / long order. Radeon RX 7900 XTX capped at 291 W, Intel i7-9700, one slot, nothing else running. The RTX 2060 rows use CUDA.

| Card, model | Measure | LexiEngine | llama.cpp b12823 |
|---|---|---:|---:|
| RX 7900 XTX, Qwythos 9B Q4_K_M | Generation | **123.35 / 116.96 / 113.40 tok/s** | 109.30 / 107.54 / 105.02 |
| RX 7900 XTX, Gemma 4 E4B Q4_K_M | Generation | **160.85 / 150.73 / 147.07 tok/s** | 138.76 / 132.35 / 129.15 |
| RX 7900 XTX, Gemma 4 31B Q4_K_M | Generation | **38.66 / 37.55 / 36.37 tok/s** | 37.13 / 36.23 / 34.78 |
| RTX 2060, Qwythos 9B Q4_K_M | Generation | 47.23 / 46.39 / 40.46 tok/s | **49.64 / 49.69 / 48.26** |
| | Prompt processing, mid / long | 369 / 325 tok/s | **1,000 / 1,180** |
| RTX 2060, Gemma 4 E4B Q4_K_M | Generation | 67.06 / 64.02 / 62.96 tok/s | **69.60 / 69.11 / 66.37** |
| | Prompt processing, mid / long | 1,154 / 1,230 tok/s | **2,471 / 2,835** |

LexiEngine was ahead in 9 of the 19 comparisons that both engines finished. Another engine was ahead in these: llama.cpp b12823 (CUDA) in generation on Qwythos 9B Q4_K_M, RTX 2060, story / mid / long prompts (49.6 / 49.7 / 48.3 against 47.2 / 46.4 / 40.5 tok/s); llama.cpp b12823 (CUDA) in prompt processing on Qwythos 9B Q4_K_M, RTX 2060, mid / long prompts (1,000.0 / 1,180.4 against 368.7 / 324.7 tok/s); llama.cpp b12823 (CUDA) in generation on Gemma 4 E4B Q4_K_M, RTX 2060, story / mid / long prompts (69.6 / 69.1 / 66.4 against 67.1 / 64.0 / 63.0 tok/s); llama.cpp b12823 (CUDA) in prompt processing on Gemma 4 E4B Q4_K_M, RTX 2060, mid / long prompts (2,471.1 / 2,835.2 against 1,153.5 / 1,230.3 tok/s).

### A 9B Qwen-family model (Qwythos 9B Q4_K_M) at a 524,288-token context, no speculation

4-bit K/V cache, batch 2048/512, on both engines. Radeon RX 7900 XTX capped at 291 W, Intel i7-9700, one slot, nothing else running.

| Prompt case | Prompt tokens | Generation, LexiEngine | Generation, llama.cpp b12823 | First token, LexiEngine | First token, llama.cpp b12823 |
|---|---:|---:|---:|---:|---:|
| story | 50 | **125.1 tok/s** | 107.0 tok/s | **0.090 s** | 0.102 s |
| long | 3,619 | **121.8 tok/s** | 104.3 tok/s | **1.319 s** | 1.366 s |
| xl | 32,990 | **110.8 tok/s** | 93.6 tok/s | **13.2 s** | 16.3 s |
| d128 | 133,549 | **87.7 tok/s** | 67.0 tok/s | **74.1 s** | 142.5 s |
| d240 | 253,279 | **70.8 tok/s** | 49.8 tok/s | **187.4 s** | 454.7 s |

LexiEngine was ahead in every one of the 10 comparisons in this table that both engines finished.

### Gemma 4 31B Q4_K_M at a long context, 4-bit K/V cache

Gemma 4 runs with the 4-bit K/V cache at contexts up to the model's 262,144 tokens. The engine computes the limit from the card. The 31B was measured at a 204,800-token context, each prompt on a freshly started server on both engines. Radeon RX 7900 XTX capped at 291 W, Intel i7-9700, one slot, nothing else running.

| Prompt case | Prompt tokens | Generation, LexiEngine | Generation, llama.cpp b12823 | First token, LexiEngine | First token, llama.cpp b12823 |
|---|---:|---:|---:|---:|---:|
| long | 3,595 | **35.9 tok/s** | 33.3 tok/s | **4.542 s** | 5.666 s |
| xl | 32,966 | **30.9 tok/s** | 29.4 tok/s | **61.3 s** | 80.5 s |
| d128 | 133,525 | **23.5 tok/s** | 20.9 tok/s | **515.5 s** | 778.1 s |
| d200 | 201,371 | **20.3 tok/s** | 17.5 tok/s | **1,059 s** | 1,662 s |

LexiEngine was ahead in every one of the 8 comparisons in this table that both engines finished.

**Known fault:** a later prompt on the same server at the largest contexts can be refused with an out-of-memory error when it needs a working buffer of a different size. The server stays up and reports the refusal. This is why each prompt above ran on a fresh server.

Gemma 4 E4B at its full 131,072-token context with the same cache:

| Prompt case | Prompt tokens | Generation, LexiEngine | Generation, llama.cpp b12823 | First token, LexiEngine | First token, llama.cpp b12823 |
|---|---:|---:|---:|---:|---:|
| long | 3,595 | **137.4 tok/s** | 119.5 tok/s | **0.671 s** | 0.984 s |
| xl | 32,966 | **119.2 tok/s** | 105.4 tok/s | **7.849 s** | 8.414 s |

LexiEngine was ahead in every one of the 4 comparisons in this table that both engines finished.

### Qwen3.8 Flash-Next (94 GB mixture of experts) on one 24 GB card

Qwen3.8 Flash-Next (architecture `qwen4exp`, the file as shipped at UD-IQ4_XS, 94 GB) does not fit a 24 GB card: its routed experts are cached in video memory, then in system memory, and the rest are read from the drive. The run used a 262,144-token context (524,288 for the 500k prompt), the q4_1 K/V cache in LexiEngine and the q4_0 cache in Strata and llama.cpp, with identical prompt token IDs on all engines. Strata 0.2.23 (its Linux RX 7900 engine 0.1.69, the build that the 0.2.23 release installs on this card) used its draft head. LexiEngine generated one token at a time. First-token time runs from the request to the first generated token.

Radeon RX 7900 XTX capped at 291 W, Intel i7-9700, one slot, nothing else running.

| Prompt tokens | First token, LexiEngine | First token, Strata | Prompt rate, LexiEngine | Prompt rate, Strata | Generation, LexiEngine | Generation, Strata |
|---:|---:|---:|---:|---:|---:|---:|
| 16k | **49.2 s** | 58.7 s | **325 tok/s** | 321 tok/s | **5.35 tok/s** | 3.02 tok/s |
| 32k | **71.5 s** | 106.0 s | **448 tok/s** | 337 tok/s | **13.07 tok/s** | 8.33 tok/s |
| 64k | **143.4 s** | 210.1 s | **446 tok/s** | 322 tok/s | **9.49 tok/s** | 6.04 tok/s |
| 128k | **298.2 s** | 404.1 s | **429 tok/s** | 326 tok/s | **6.59 tok/s** | 5.07 tok/s |
| 256k | **655.7 s** | 782.3 s | **390 tok/s** | 332 tok/s | no generation rate: the model ended its answer at the first token | 4.10 tok/s |
| 500k (524,288-token context) | 1,603 s | not run on this version | 312 tok/s | not run on this version | 6.14 tok/s | not run on this version |

LexiEngine was ahead in every one of the 14 comparisons in this table that both engines finished.

On the same prompts, llama.cpp b12823 ran with Vulkan, 18 of the model's 48 blocks on the card (the most that fit). Radeon RX 7900 XTX capped at 291 W, Intel i7-9700, one slot, nothing else running.

| Prompt tokens | Prompt processing, LexiEngine (first token) | Prompt processing, llama.cpp b12823 (first token) | Generation, LexiEngine | Generation, llama.cpp b12823 |
|---:|---:|---:|---:|---:|
| 16k | **325.1 tok/s** (49.2 s) | 57.6 tok/s (277.5 s) | **5.35 tok/s** | 4.47 tok/s |
| 32k | **447.7 tok/s** (71.5 s) | 54.3 tok/s (589.2 s) | **13.07 tok/s** | 4.28 tok/s |
| 64k | **446.3 tok/s** (143.4 s) | 62.0 tok/s (1,033 s) | **9.49 tok/s** | 3.98 tok/s |
| 128k | **429.2 tok/s** (298.2 s) | 60.8 tok/s (2,106 s) | **6.59 tok/s** | 3.28 tok/s |

LexiEngine was ahead in every one of the 8 comparisons in this table that both engines finished. llama.cpp was not run at 256k and 500k: at its measured prompt rate (about 61 tok/s at 128k) the 256k prompt alone takes about 70 minutes, more than the one-hour limit of a run.

### Nemotron 3.5 Bolt on the RX 7900 XTX

Radeon RX 7900 XTX capped at 291 W, Intel i7-9700, one slot, nothing else running. The E4B runs used a 4,096-token context. The 74B-A9B (42.6 GB of experts, more than the card holds) was started cold; its first requests read experts from the drive, and the code and story prompts were then sent again. Each value is one request.

| Model and prompts | Generation, LexiEngine (tok/s) | Generation, llama.cpp b12823 (tok/s) |
|---|---:|---:|
| Nemotron 3.5 Bolt E4B Q8, no draft model (code / story / mid / long) | 103.5 / 103.9 / 101.7 / 98.8 | **108.5 / 107.9 / 105.7 / 103.4** |
| Nemotron 3.5 Bolt E4B Q8, DFlash draft model (code / story / mid / long) | **267.3 / 224.1 / 261.4 / 193.7** | 249.4 / 214.1 / 206.2 / 179.4 |
| Nemotron 3.5 Bolt 74B-A9B Q4, repeated requests (code / story) | **20.31 / 20.98** | 16.04 / 15.77 |

LexiEngine was ahead in 6 of the 14 comparisons that both engines finished. Another engine was ahead in these: llama.cpp b12823 in generation on Nemotron 3.5 Bolt E4B without a draft model, RX 7900 XTX, code / story / mid / long prompts (108.5 / 107.9 / 105.7 / 103.4 against 103.5 / 103.9 / 101.7 / 98.8 tok/s); llama.cpp b12823 in generation on Nemotron 3.5 Bolt 74B-A9B, first request after loading, RX 7900 XTX, code / story / t1 / t2 prompts (9.7 / 15.8 / 15.9 / 16.0 against 2.4 / 4.5 / 5.5 / 12.9 tok/s).

### Inkling-2-Mini (looped mixture of experts) at up to a 524,288-token context on one 24 GB card (November 27–28, 2026, version `d484004`)

Inkling-2-Mini (Thinking Machines, Apache-2.0, released November 20, 2026) is a looped mixture-of-experts model:
24 layers of which the middle 12 run three times with shared weights (48 layer applications), 128 experts per
layer of which 8 run per token, 20 layers with a 1,024-token window and 4 that see the whole context, and a
context of up to 1,048,576 tokens. LexiEngine has had a runtime for it since version `e2184ab`, has served it at
a context of 524,288 tokens on one 24 GB card since `b753bf3`, reads the model's draft head from the model file
since `3a376f8`, and takes pictures since `8f6f542`.

**Measured on November 27–28, 2026, on version `d484004`**, against the other engines, measured the same day: **llama.cpp b12722** (commit `e6443bd`, built from source with a 26-line loader change so that it opens a file that also holds the draft head and image tower; its kernels are unmodified; llama.cpp is measured with b12722 of November 25: the newest build, b12823, was fetched and built the same way on November 28 and ran this file at 31.9 tok/s on the prompt and 7.6 tok/s generating on this card, which looks like a fault of that build, so its figures are not used) and **Strata 0.2.23** (its Inkling engine 0.1.70, HIP). Radeon RX 7900 XTX capped at 291 W, Intel i7-9700, one slot, all layers on the card, each value one run, greedy, nothing else running.

- **Weights.** LexiEngine and llama.cpp b12722 read the same file: the experts on the vendor's own 4-bit grid (bit-identical to the published checkpoint), the rest at 8 bits, 17.6 GB of weights, with the model's draft head and image tower inside (llama.cpp uses neither). Strata reads the vendor's checkpoint as published: the experts on the same
  4-bit grid, the rest in BF16.
- **Caches.** 4-bit key/value caches in LexiEngine and llama.cpp (`-ctk q4_0 -ctv q4_0`). Strata 0.2.23 refuses its 4-bit cache (`--kv k8v4`) on this card, so it runs with its 8-bit cache (`--kv fp8`), the nearest it accepts. Strata's Inkling-2-Mini figures come from its own `--bench` mode, which reports rates without showing the generated text, so its Inkling output was not inspected; its Flash-Next output was read and matches at 16k.
- **How each engine was run.** LexiEngine: a runner built from this version's engine source (the runner was
  compiled with Rust 1.100.0, the image with 1.100.1). llama.cpp: `llama-bench -b 2048 -ub 512`, generation is 64
  tokens after the prompt. Strata: its own `--bench` with its drafter off and on, generation 256 tokens after 4,096 and 16,384, 128 beyond.

Tokens per second; the highest value of each measure in **bold**:

| Prompt (tokens) | Prompt, LexiEngine | Prompt, llama.cpp b12722 | Prompt, Strata 0.2.23 | Generation, LexiEngine | Generation, llama.cpp b12722 | Generation, Strata 0.2.23 | With the draft head, LexiEngine | With its drafter, Strata 0.2.23 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 4,096 | **2,386.2** | 1,255.6 | 2,304.2 | **66.5** | 44.4 | 64.9 | **132.0** | 65.1 |
| 16,384 | **2,244.5** | 1,059.7 | 2,074.6 | **64.6** | 42.9 | 53.9 | **131.1** | 53.7 |
| 261,632 (262,144 context) | **1,157.4** | did not finish in 55 min | 793.9 | **48.7** | did not finish in 55 min | 12.0 | **63.2** | 11.9 |
| 523,264 (524,288 context) | **765.7** | not run on this version | not run on this version | **39.5** | not run on this version | not run on this version | **46.8** | not run on this version |

- llama.cpp b12722 did not finish the 261,632-token prompt within a run's 55-minute limit; llama.cpp b12722 did not finish generation at a depth of 261,632 tokens within a run's 55-minute limit (it first has to read the prompt); llama.cpp was not run on the 523,264-token prompt.
- Strata 0.2.23 was not run on the 523,264-token prompt on this version.
- **LexiEngine is ahead in every one of the 13 comparisons both engines finished**, at every prompt length measured.
- After a 16,384-token prompt LexiEngine processes the prompt 2.12 times as fast as llama.cpp and 1.08 times as fast as Strata, and generates 1.51 and 1.20 times as fast without drafting.
- With the draft head LexiEngine generates 3.1 times as fast as llama.cpp (run without drafting) and 2.4 times as fast as Strata's best generation figure at 16,384.
- Strata's own drafter raised its speed on this card (65.1 against 64.9 tok/s at 4,096).
- Only LexiEngine was run on the 523,264-token prompt on this version.
- **With the model's draft head: 132.0 tok/s after a 4,096-token prompt and 131.1 after 16,384**
  (256 generated tokens). The draft head never changes a greedy answer: the generated tokens were identical to plain
  greedy decoding in every run. It is read from the model file and is on by default; requests with a temperature
  are drafted too. llama.cpp was run without drafting.
- **Two plain LexiEngine figures appear at each depth.** The generation column is a 64-token run after the prompt.
  The drafting runs measure plain decoding again over their own tokens (256 at 4,096 and 16,384, 128 beyond), and
  that is the figure the draft head is compared with: 57.6 at 4,096, 56.5 at
  16,384, 44.5 at 262,144 and 36.5 at 524,288.
- **How much the draft head gives depends on the text.** The model checks each proposed run of tokens and keeps the
  part that matches; predictable text is accepted in longer runs:

| Text generated after a 16,384-token prompt | With the draft head (tok/s) | Plain (tok/s) | Tokens accepted per pass of the main model |
|---|---:|---:|---:|
| English technical prose | 92.3 | 56.6 | 3.31 |
| Rust source code | 119.0 | 56.4 | 5.06 |
| JSON records | 155.1 | 56.2 | 7.00 |

- **At a 524,288-token context the whole model is on the card:** weights 17.62 GB, caches 5.02 GB, scratch 0.60 GB (0.31 GB with the draft head loaded, when prompts are processed in passes of 1,024 tokens), and the draft head (2.01 GB). A 523,264-token prompt is processed in 11.4 minutes. Nothing is moved to system memory.
- **Against the figures published for version `8f6f542` (measured November 25 on the same card), every figure here is within 1.1%** (after 16,384 tokens: prompt 2,244 against 2,248, generation 64.6 against 64.7, with the draft head 131.1 against 131.6 tok/s).
- **It finds what it read:** ten facts planted at 1% to 99% of the prompt were answered exactly, at
  260,864 tokens (10 of 10, at about 47.7 tok/s) and at 523,264 tokens (10 of 10).
- **Accuracy against a reference implementation of the published weights** (F32, 510 positions of one text, 4-bit
  caches, measured on this version's engine source on November 27): token by token mean KL divergence
  0.0037, in 16-token passes 0.0038, same most likely token at 98.6% of
  positions. With unrounded caches LexiEngine matches the reference computed from the same file exactly (KL
  0.00000 over 1,024 positions); a second sequence after a reset equals the same sequence alone, and the
  same prompt twice gives the same output.
- **Pictures.** A file that carries the model's image tower (`Inkling-2-Mini-NVFP4exp-Q8-draft-vision.gguf`, 18,900,312,800 bytes, the file measured above) takes PNG and JPEG pictures in `/v1/chat/completions` and in the Panel chat; the server encodes each picture with the model's own tower on the processor. Details and limits: [the runtime page](LexiEngine-Inkling-2).
- **New in this version, behind switches that are off by default:** lookup drafts beside the draft head
  (`LEXI_INKLING_LOOKUP=1`: when the end of the context repeats an earlier stretch, a step may check the tokens that
  followed it instead of the head's proposals; the output is unchanged) and two more forms of the attention of a
  drafted run (`LEXI_INKLING_ATTN_TOKEN_Y=3` or `=4`, `LEXI_INKLING_ATTN_RUN_BLOCKS=1`; the same sums per token).
  Neither is measured on the RX 7900 XTX yet, and the default path is unchanged. The runtime also loads on integrated
  graphics (its few host buffers fall back to device memory the processor can see; checked for correctness on an
  Intel UHD 630, not for speed), and a forced prompt pass size (`LEXI_INKLING_PASS`) is accepted only when it fits.
- **Files made with the Panel's own tools:**
  [Inkling-2-Mini-8Q-RCO-GPTQ](https://huggingface.co/Wa1k3r/Inkling-2-Mini-8Q-RCO-GPTQ), 18.3 GB with the draft head
  inside, its attention matrices fitted by Quant Forge (measured on `cce75e0`). The file measured here is published
  as [Inkling-2-Mini-NVFP4exp-Q8-draft-LexiSuite-AIO-for-AMD-RDNA](https://huggingface.co/Wa1k3r/Inkling-2-Mini-NVFP4exp-Q8-draft-LexiSuite-AIO-for-AMD-RDNA).
- **Typed decisions and adapters:** the engine's decision API runs on this runtime (it takes token ids only, no
  pictures). Adapter files load with `--lora`, in the older GGUF LoRA layout or the version-2 format; on this runtime
  the card applies LoRA and rsLoRA terms on the attention projections (q, k, v and output), and a DoRA, per-pass or
  per-expert adapter is refused at load with a message saying so. The trainer for this model runs on the processor
  and also trains the routed experts and each pass of the looped layers, as QLoRA on the shipped file; a tool that
  merges an adapter into a model file is included. No trained adapter is published.
- **Not in this version:** an image encoder on the card; WebP pictures and picture URLs (pictures are sent inline);
  pictures in `/v1/responses`; the vendor's 4-bit inputs to the experts (LexiEngine uses more precise inputs there);
  Quant Forge formats below 8 bits for this model's attention matrices; adapter training on the card; serving across
  several cards. A 1,048,576-token context does not fit a 24 GB card. Numerical accuracy is verified against the
  reference at up to 1,024 positions; beyond that the evidence is the retrieval results.

### Maxwell-V1-Flash (35B mixture of experts) on one 24 GB card (November 21, 2026, version `e2184ab`)

Maxwell-V1-Flash is a 35B mixture-of-experts model (45 layers, 256 experts per layer of which 12 run per token,
four residual streams mixed by hyper-connections, block-sparse attention with a learned indexer, a 524,288-token
context and a draft layer for speculative decoding). LexiEngine has had a runtime and its own quantizer for it since
version `a30bac8`: the file measured here is 20.7 GB (experts IQ4_XS, the rest Q8_0, output head Q6_K, mixing
matrices F32), written by `maxwell-quantize` from the published weights. Version `e2184ab` processes prompts about
twice as fast as `a30bac8` (646.8, 460.9 and 477.2 tok/s at these three lengths) and keeps 4-bit key/value caches
by default.

Radeon RX 7900 XTX (24 GB) capped at 291 W, Intel i7-9700, one slot, 4-bit caches, nothing else running, November 21, 2026, on version `e2184ab`. Each value is one run; generation is 256 tokens, greedy.

| Prompt length (tokens) | Prompt processing (tok/s) | Generation (tok/s) | Generation with the model's draft layer (tok/s) | Drafts accepted |
|---:|---:|---:|---:|---:|
| 4,096 | 1,381.9 | 62.4 | 76.2 | 89% |
| 16,384 | 933.4 | 61.8 | 71.2 | 77% |
| 65,536 | 772.4 | 58.9 | 70.5 | 88% |

- **The whole model is on the card** at these sizes: every expert of all 43 expert layers, the trunk and the caches.
- **It runs the attention the model was trained with:** per group of heads, 8 prefix blocks, 8 local blocks and the
  16 remote blocks its indexer picks, at every context length.
- **Drafts never change the answer:** with the draft layer the generated tokens were identical to plain greedy
  decoding at all three lengths, and a replay of 64 accepted and 64 rejected drafts at 16,384 tokens gave the same
  logits as single steps at every position.
- **Quality of the 4-bit file against the full-precision weights:** the same most likely next token at 88.95% of
  16,384 positions of code and documentation (mean KL divergence 0.103), computed by our reference implementation
  in F32 on November 20 (the file has not changed). The engine's logits match that reference on the same file
  (KL 3.4e-5 at the end of a 2,048-token prompt with 4-bit caches).
- **llama.cpp does not load this model** (`unknown model architecture`, builds 12531 and 12600). A third-party
  llama.cpp port exists as a patch; by its own description it runs dense attention at every position and drops the
  draft layer. Measured on this card on November 20, 2026 with 4-bit caches on the same weights, that port is
  **ahead of LexiEngine without drafts**: prompts at 2,557 and 1,515 tok/s (4,096 and 16,384 tokens) and generation
  at 78.6 and 71.1 tok/s.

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
