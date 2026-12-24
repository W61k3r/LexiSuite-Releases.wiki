# Choose your kernel

## Boot entries in the current image

| Boot menu | Description | Recommended use |
|---|---|---|
| **1 LexiKernel** | Rust kernel with Linux-ABI compatibility, strict IOMMU requirements and partial device/telemetry coverage. | Testing, qualification and experiments on supported hardware. |
| **2 LexiOS on Linux 7.4** | LexiOS userland over the **Linux 7.4** entry of the USB image. | First installation, broader hardware coverage and GPU workloads. |
| **3 LexiKernel (GPU)** | On the menu of images built with it. The LexiKernel entry for a Radeon RX 7900 series card; without one it runs on the processors. | A Radeon RX 7900 series card under LexiKernel. |

Entry **2** (LexiOS) starts by itself after 5 seconds, unless another entry was made the default in the Panel; that choice stays until changed.

Do not infer the kernel version from an older README or install instructions; the image build matters. An existing Linux host running the engine is not the same as running the USB appliance.

## Requirements and practical differences

- **LexiKernel refuses to boot without an active IOMMU** (Intel VT-d or AMD-Vi). Ensure IOMMU translation is enabled in firmware, a supported network device is connected and the boot medium uses xHCI USB. Refer to the [hardware matrix](Hardware).
- **LexiKernel has booted a physical Intel ThinkPad P71** and brought up network/Panel service. It has also booted a physical Ryzen desktop (MSI X570, November 12, 2026) with AMD-Vi active: address over DHCP on its RTL8125B, Panel served to another machine (carried over from earlier images). These are two tested machines, not a general compatibility claim.
- **Many CPUs.** Since `d484004` boot switches, all off by default, spread user threads, kernel work and timers over every CPU and add huge pages; with all of them on, LexiKernel booted in a virtual machine at 2, 4 and 8 CPUs (November 27, 2026, carried over) and served the Panel with no fault and no failed request: see [LexiKernel on many CPUs](LexiKernel-Many-CPUs). LexiKernel's own RDNA3 driver starts a physical Radeon RX 7900 XTX (passed through to LexiKernel in a virtual machine) as far as running a command buffer from a user address space with an interrupt-delivered fence. In `d484004` the native AMD, NVIDIA and Intel Xe drivers and the DRM core are linked into the kernel behind switches (`lk.amdgpu`, `lk.nouveau`, `lk.xe`, `lk.drm`), off by default. GPU compute under LexiKernel uses a Linux driver-domain guest; entry **3 LexiKernel (GPU)** is the entry for LexiKernel's own Radeon driver. A 64-bit ARM boot chain boots in QEMU.
- **Linux programs.** LexiKernel follows the program interface of Linux 7.4 and gives that version when a program asks (`uname -r` says `7.4.0-lexikernel`). It answers 291 of the 386 calls in the 64-bit list; a program that uses one of the others is told that it is not available and may stop there.
- **Processor time.** LexiKernel counts the processor time of every program and of the whole computer, and the load averages, where `ps`, `top`, `uptime` and `time` look for them. All of a program's time is shown as its own; time spent in the kernel for it is not shown apart.
- **USB hubs.** Keyboards, mice and drives behind a USB hub, also one inside a monitor, are used only with the boot switch `lk.usb_hubs=1`. It was tried in an emulator, not with a real hub. Without it, plug the keyboard and the start medium straight into the computer.
- **System features.** LexiKernel's Panel says **unavailable with a reason** for a Linux service it does not offer.
- Secure Boot works with the **development-signed** image after owner certificate append; qualification of entries 1 and 2 was in a VM. Follow [Secure Boot](Secure-Boot).

## How to decide

1. Need to install a model, check GPU visibility or assess stable operational coverage? Choose **2 LexiOS on Linux 7.4**.
2. Need to test the Rust kernel? Confirm the IOMMU, USB and NIC entries on [Hardware](Hardware), then choose **1 LexiKernel**.
3. At the local console read the selected kernel, signing state and Panel address. Open the Panel and check supported controls. Record **unavailable** messages accurately rather than forcing operations.
4. If a feature is missing under LexiKernel, reboot and choose the Linux entry. This changes the booted kernel; it does not make a missing driver available on LexiKernel.

## Kernel controls

| Choice / control | Consequence |
|---|---|
| **1 LexiKernel** | Attempts kernel boot and refuses unsafe/unsupported IOMMU state. |
| **2 LexiOS on Linux 7.4** | Boots the image's Linux 7.4 environment, with wider driver coverage. |
| **3 LexiKernel (GPU)** | Boots the LexiKernel entry for a Radeon RX 7900 series card; without one it runs on the processors. |
| **Secure Boot: Enabled** | Requires the appropriate development certificate in firmware `db` for this image. |
| **Panel capability: unavailable with a reason** | Signals no supported kernel-side implementation; do not retry as an unauthorized mutation. |

See [Hardware](Hardware), [First Boot](First-Boot), [Security](Security) and [Troubleshooting](Troubleshooting).
