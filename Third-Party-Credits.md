# Third-party credits

What in a LexiSuite image comes from outside the project, under which license, and where its notice is. The image
writes these notices from its own inputs when it is built and the build fails if a program carries code that has no
notice. Inside a running LexiOS the texts are under `/usr/share/licenses`.

## In LexiSuite's own programs (Panel, Engine, LexiOS tools, LexiKernel)

The project's programs depend on no third-party crate of their own choosing: `cargo tree` lists no registry package
for Linux, Windows or macOS. What they carry:

| What | License | Where |
|---|---|---|
| Rust standard library 1.100.1 (with the code it bundles: compiler-builtins, the unwinder, musl libc in the static LexiKernel programs, dlmalloc in the WebAssembly GUI module) | MIT or Apache-2.0 | Linked into every Rust program |
| `hashbrown` 0.17.1, `libc` 0.2.189, `cfg-if` 1.0.4, `rustc-demangle` 0.1.28 | MIT or Apache-2.0 | Built into the standard library |
| mingw-w64 C runtime: program start-up and C runtime support code (from the GCC 13 cross toolchain, win32 thread model, so no POSIX thread library), and GCC's low-level runtime support (`libgcc`) | mingw-w64: ZPL-2.1 and other permissive terms, full text in `windows/licenses/mingw-w64-runtime.txt` on the image; `libgcc`: GPL-3.0 with the GCC Runtime Library Exception 3.1 | Linked into the four Windows programs on the image (`LexiSuite-Setup.exe`, `lexisuite-flash.exe`, `lexi.exe`, `lexi-engine.exe`) |
| llama.cpp / ggml (Copyright (c) 2023-2026 The ggml authors) | MIT | IQ quantization codebooks (GGUF format data, unmodified), GGUF identifiers and block geometry, the Panel's descriptions of llama.cpp server options; the sampler chain follows llama.cpp's behavior and was written independently |
| OpenBSD `if_rge.c` (Copyright (c) 2019, 2020, 2023-2026 Kevin Lo) | ISC | Register sequences in LexiKernel's Realtek RTL8125 network driver |

The standard library is compiled without its backtrace feature, so `addr2line`, `gimli`, `object` and `miniz_oxide`
are not in the programs. Notices: `/usr/share/licenses/rust-dependencies/`.

## In the LexiOS image, beside LexiSuite's programs

| What | License | Notice in the image |
|---|---|---|
| Linux kernel v7.4-rc4, unmodified upstream, with its modules | GPL-2.0-only | `/usr/share/licenses/linux/` (license text and source offer) |
| linux-firmware (GPU, network and wireless firmware) | per file, see WHENCE | `/usr/share/licenses/linux-firmware/` |
| Mesa Vulkan drivers (RADV, ANV, NVK) | MIT | `/usr/share/licenses/Mesa .../` |
| Vulkan loader | Apache-2.0 | `/usr/share/licenses/Vulkan loader/` |
| glibc | LGPL-2.1-or-later | `/usr/share/licenses/glibc/` |
| LLVM, libdrm, libxcb, Wayland client, zlib, zstd, libelf, expat, libffi, libstdc++, libgcc and the other libraries the Vulkan drivers load | each its own | `/usr/share/licenses/host-library/` |
| CA certificates | MPL-2.0 | `/usr/share/licenses/ca-certificates/` |
| pci.ids | BSD-3-Clause or GPL-2.0-or-later | `/usr/share/licenses/pci.ids/` |

## Source of the Linux kernel

The kernel in the image is built from the unmodified upstream tag `v7.4-rc4` (commit `b6a9fa34ce4187cb69d3c588a4bbffc31ce5db8f`)
(<https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git>). The complete corresponding source, with the
build configuration and build scripts, is provided on request for at least three years after an image was last
distributed: write to `source@lexipanel.com`. The offer, with the exact commit and configuration hash, is in the
image at `/usr/share/licenses/linux/source-offer.txt`.

## Engines and front ends the Panel can run or connect to

llama.cpp, vLLM, Camelid, audio.cpp, stable-diffusion.cpp, ComfyUI, Open WebUI, Hermes and the servers the Panel can
attach to are not part of the image. The Panel downloads or connects to them when asked; each is its authors' work
under its own license.

## Comparison engines in the benchmarks

llama.cpp b12531 and Strata 0.2.16 (MIT) are run unmodified as comparison engines for the November 18–19, 2026 benchmarks. For the Inkling-2-Mini comparisons of November 27–28, 2026, llama.cpp b12722 (MIT, built from source with a 26-line loader change; its kernels unmodified) and Strata 0.2.23 (MIT, unmodified) are run; on November 25, 2026, llama.cpp b12722 and Strata 0.2.21 were. For the earlier Inkling-2-Mini comparisons, llama.cpp b12600 (November 20–21, 2026) and its build `1f8baae` (November 23, 2026), both MIT, were run with the patch printed on the [Inkling 2 runtime page](LexiEngine-Inkling-2), and its converter wrote the model file both engines read. Neither
is part of LexiSuite.

## Earlier images

Images up to `ae24156` carried a license folder from a build of 10/30/2026 that listed crates no longer in the image,
did not list the Rust standard library, and a kernel source offer that named Linux 7.3 without a contact. The table
above is what those images contained as well, except that their programs also carried the standard library's backtrace
crates (`addr2line`, `gimli`, `miniz_oxide`, `rustc-demangle`, MIT or Apache-2.0).
