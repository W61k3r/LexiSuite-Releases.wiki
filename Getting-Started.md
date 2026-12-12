# Getting Started

**From download to a running model in five steps.** You need a PC with a 64-bit UEFI firmware, a USB stick of 8 GB or more (everything on it is erased), and a second device with a browser. A GPU is optional but is the point: AMD, Intel and NVIDIA cards are used through Vulkan, NVIDIA also through CUDA.

## 1. Download the newest image

The newest image, `f13f84e` (December 12, 2026), is on the [download page](https://lexipanel.com/download/); [huggingface.co/Wa1k3r/LexiSuite](https://huggingface.co/Wa1k3r/LexiSuite) carries the image as well. All-in-one images have a model already in their model folder, so the stick serves a model with no download. One with Qwen4-35B-A3B and the speech models (this version, 36.0 GB to download, 42.7 GB when written, so a 64 GB stick or larger) is at [Wa1k3r/Qwen4-35B-A3B-LexiSuite-AIO-Image](https://huggingface.co/Wa1k3r/Qwen4-35B-A3B-LexiSuite-AIO-Image). One with MedGemma 2 26B-A4B, its picture encoder and the speech models (this version, 18.8 GB to download, 24.8 GB when written, so a 32 GB stick or larger) is at [Wa1k3r/MedGemma-2-26B-A4B-it-LexiSuite-AIO-Image](https://huggingface.co/Wa1k3r/MedGemma-2-26B-A4B-it-LexiSuite-AIO-Image). One with Inkling-2-Mini, its image tower and the speech models (this version, 19.4 GB to download, 25.8 GB when written, so a 32 GB stick or larger) is at [Wa1k3r/Inkling-2-Mini-NVFP4exp-Q8-draft-LexiSuite-AIO-for-AMD-RDNA](https://huggingface.co/Wa1k3r/Inkling-2-Mini-NVFP4exp-Q8-draft-LexiSuite-AIO-for-AMD-RDNA), where the model files are also published by themselves. One with MedGemma 2 E4B, its picture encoder and the speech models (this version, 6.9 GB to download, 12.1 GB when written, so a 16 GB stick or larger) is at [Wa1k3r/medgemma-2-E4B-it-LexiSuite-AIO-Image](https://huggingface.co/Wa1k3r/medgemma-2-E4B-it-LexiSuite-AIO-Image). Earlier images are on the [Releases page](https://github.com/W61k3r/LexiSuite-Releases/releases); there, take the newest release. It has three kinds of file:

| File | What it is |
|---|---|
| `LexiSuite-<id>-secureboot-dev.img.xz` | The USB image (about 1,000 MB compressed, 3 GiB written). `<id>` is the source commit it was built from. |
| `LexiSuite-<id>-secureboot-dev.img.xz.sha256` | Its checksum. Keep it in the same folder as the image. |
| `install-to-usb.sh` | The Linux installer script (when the release includes it). |

The image contains LexiOS on Linux 7.4 and LexiKernel, the Panel and LexiEngine. It contains no models; you add your own in step 5. What changed in each image is on [Release Notes](Release-Notes).

## 2. Write it to a USB stick

**Linux, one command.** With the image, its `.sha256` file and `install-to-usb.sh` in one folder:

```sh
sudo bash install-to-usb.sh
```

The script checks the image against its checksum, lists only USB disks, refuses a disk that is in use or too small, makes you type the disk's name, writes the image, reads it back to compare, and ejects. `bash install-to-usb.sh --dry-run` runs every check and writes nothing.

**Windows or macOS.** Use balenaEtcher or Raspberry Pi Imager and give it the `.img.xz` file directly. Details and the manual `dd` method are on [Install from USB](Install-From-USB).

## 3. Boot it

Restart the PC, open its boot-device menu (often F12, F11 or Esc) and choose the USB stick.

- **Secure Boot on:** enroll the LexiSuite development certificate first (images from `45f8ce5`, November 29, 2026, on use a new certificate, and every image since uses the same one (`f13f84e` included); a PC that enrolled the earlier one needs the new one once), by *appending* it to the firmware's allow-list; the existing keys stay. Steps are on [Secure Boot](Secure-Boot).
- **Secure Boot off:** the stick boots as it is. A development image asks before starting LexiKernel unverified.

The boot menu offers two systems. Start with **2 LexiOS on Linux 7.4**: it supports the widest range of hardware and runs the GPU natively. **1 LexiKernel** is LexiSuite's own Rust kernel; it needs an active IOMMU (Intel VT-d or AMD-Vi) and is still limited. [Kernels](Kernels) compares them.

On the first boot the data partition grows to fill the stick.

## 4. Open the Panel and create the administrator

The machine's own screen shows a status page with the **Panel address** (`https://` and port **8090** on the Linux entry), the **certificate fingerprint** to compare with the browser's warning and, when one is required, a **setup code** (six words after `Setup code:`; type them in either case; a code is valid for 30 minutes, then the screen shows a new one). Open that address from a browser on the same network, enter the setup code if the page asks for one, and set the administrator and root passwords. Do this straight away and on a network you trust: until it is done, the setup page is open. More on [First Boot](First-Boot).

## 5. Add a model and chat

The Panel has tabs across the top: **Status, Chat, Models, Parameters, Workload, Engines, Media, Optimize, Bench, Fit, GPU, Fleet, Files, System, Help**. A tab with several pages opens a menu of them.

1. **Models → Download:** download a GGUF model (a model in one file, the format LexiEngine and llama.cpp read), or upload one you have.
2. **New instance** (at the end of the row of instances under the header): an instance is one model served by one engine on the cards you choose. Choose the model, the engine (LexiEngine) and the GPU, create it, then press **Start**; [Instances](Panel-Instances) has the exact steps. The engine sizes its memory from the card; there is no budget to set. For Qwen4-35B-A3B see [LexiEngine: Qwen4](LexiEngine-Qwen4).
3. **Chat:** pick the running model and send a prompt. Any OpenAI-compatible or Anthropic-compatible client can use the same instance; see [OpenAI-compatible API](API-OpenAI-Compatible).

**Help → Find a feature** searches every page and setting by name, and **Help → Guided tasks** walks through jobs such as "serve your first model" step by step.

If something does not start, the Panel names the reason; [Troubleshooting](Troubleshooting) lists the common ones. For speed comparisons use the method on [Benchmarks](Benchmarks).

Next: [Hardware](Hardware) · [Panel Overview](Panel-Overview) · [FAQ](FAQ) · [License](License).
