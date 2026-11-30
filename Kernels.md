# Choose your kernel

**Outcome:** Select the USB image's Linux entry for the widest current feature coverage, or LexiKernel to test the experimental Rust kernel with clear expectations.

## Boot entries in the current image

| Boot menu | Description | Recommended use |
|---|---|---|
| **1 LexiKernel** | Rust kernel with Linux-ABI compatibility, strict IOMMU requirements and partial device/telemetry coverage. | Testing, qualification and experiments on supported hardware. |
| **2 LexiOS on Linux 7.4** | LexiOS userland over the **7.4-rc4** Linux entry of the current USB image. | First installation, broader hardware coverage and GPU workloads. |

Earlier testing images used **Linux 7.3**. Do not infer the kernel version from an older README or install instructions; the image build matters. An existing Linux host running the engine is not the same as running the USB appliance.

## Requirements and practical differences

- **LexiKernel refuses to boot without an active IOMMU** (Intel VT-d or AMD-Vi). Ensure IOMMU translation is enabled in firmware, a supported network device is connected and the boot medium uses xHCI USB. Refer to the [hardware matrix](Hardware).
- **LexiKernel has booted a physical Intel ThinkPad P71** and brought up network/Panel service. It has also booted a physical Ryzen desktop (MSI X570, November 12, 2026) with AMD-Vi active: address over DHCP on its RTL8125B, Panel served to another machine. These are two tested machines, not a general compatibility claim. (evidence from an older version; not repeated on `2922c5c`)
- **By default LexiKernel runs all threads of a process on one CPU**, which makes its CPU inference far slower than Linux on relevant workloads. Since `d484004` boot switches, all off by default, spread user threads, kernel work and timers over every CPU and add huge pages; with all of them on, LexiKernel booted in a virtual machine at 2, 4 and 8 CPUs (November 27, 2026) and served the Panel with no fault and no failed request. They have not run on a physical machine yet, and most system calls still take one machine-wide lock: see [LexiKernel on many CPUs](LexiKernel-Many-CPUs). LexiKernel's own RDNA3 driver now starts a physical Radeon RX 7900 XTX (passed through to LexiKernel in a virtual machine) as far as running a command buffer from a user address space with an interrupt-delivered fence; **it has not run a shader or inference yet**. In `d484004` the native AMD, NVIDIA and Intel Xe drivers and the DRM core are linked into the kernel behind switches (`lk.amdgpu`, `lk.nouveau`, `lk.xe`, `lk.drm`); none of them has run on a card yet. GPU compute under LexiKernel still relies on a Linux driver-domain guest. A 64-bit ARM boot chain boots in QEMU; it is not yet the production kernel.
- **System feature availability differs**. LexiKernel's Panel should explicitly say **unavailable with a reason** for unsupported Linux services; storage-usage and CPU-usage measurement are known incomplete areas. Do not treat missing numbers as proof of success.
- **Version `2922c5c` (November 30, 2026):** LexiKernel refuses the Panel's no-replace rename, and uploads, the file manager and the scheduled-update claim still use it on this boot entry. Two LexiKernel faults found in this version's audit are open and affect this boot entry only: a forked child's file descriptors are copied late, and the page cache can zero bytes that another open wrote.
- Secure Boot works with the **development-signed** image after owner certificate append; qualification of both entries was in a VM. Follow [Secure Boot](Secure-Boot).
- Open, not re-tested: in the last recorded series (November 7, 2026) one of five LexiKernel browser boots froze just after the console appeared. It has not been re-tested since; root cause unresolved.

## How to decide

1. Need to install a model, check GPU visibility or assess stable operational coverage? Choose **2 LexiOS on Linux 7.4**.
2. Need to test the Rust kernel? Confirm the IOMMU, USB and NIC entries on [Hardware](Hardware), then choose **1 LexiKernel**.
3. At the local console read the selected kernel, signing state and Panel address. Open the Panel and check supported controls. Record **unavailable** messages accurately rather than forcing operations.
4. If a feature is missing under LexiKernel, reboot and choose the Linux entry. This changes the booted kernel; it does not make a missing driver available on LexiKernel.

## Kernel controls

| Choice / control | Consequence |
|---|---|
| **1 LexiKernel** | Attempts experimental kernel boot and refuses unsafe/unsupported IOMMU state. |
| **2 LexiOS on Linux 7.4** | Boots the image's Linux 7.4-rc4 environment, with wider driver coverage. |
| **Secure Boot: Enabled** | Requires the appropriate development certificate in firmware `db` for this image. |
| **Panel capability: unavailable with a reason** | Signals no supported kernel-side implementation; do not retry as an unauthorized mutation. |

See [Hardware](Hardware), [First Boot](First-Boot), [Security](Security) and [Troubleshooting](Troubleshooting).
