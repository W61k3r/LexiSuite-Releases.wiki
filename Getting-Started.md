# Getting Started

**Outcome:** Boot a verified development USB image, complete the Panel's one-time setup and run a model. Allow a dedicated 8 GB-or-larger USB drive; its contents will be destroyed.

## 1. Choose the image

The **`051033e` Secure Boot development image** is the latest image identified in the supplied November 7, 2026 release context. It contains LexiKernel and LexiOS on **Linux 7.4-rc1** and can boot with Secure Boot enabled *after* the owner development certificate is enrolled in firmware `db`.

- On the project's [Releases page](https://github.com/W61k3r/LexiSuite-Releases/releases), select `LexiSuite-051033e-secureboot-dev.img.xz`, its corresponding compressed-image `.sha256` file, and, when needed, the decompressed `.img.sha256` file.
- Older documentation refers to `LexiSuite-testing.img.xz`, Linux 7.3 and `SHA256SUMS`. These describe the earlier testing image, **not** the `051033e` Secure Boot image; do not mix their checksum files or boot instructions.
- The earlier development image was reported as approximately **3 GiB** before expansion; do not assume the current compressed archive has the same size. The image has **no preloaded models**. Use a USB drive of **at least 8 GB**.

## 2. Verify before writing

Keep the image and the checksum file for **that exact image** in one download folder. On a system with `sha256sum`, verify the archive:

```sh
sha256sum -c LexiSuite-051033e-secureboot-dev.img.xz.sha256
```

If the checksum file is supplied without an embedded filename, calculate `sha256sum LexiSuite-051033e-secureboot-dev.img.xz` and compare the **entire** printed digest with the published digest. A mismatch means **stop**; redownload from the release and do not boot or flash the unverified image. The decompressed-image digest, if used, is a separate check on the `.img` bytes (see [Install from USB](Install-From-USB)). A checksum protects against accidental or unauthorized changes *only to the extent the published checksum source itself is trusted*.

## 3. Write and boot

Choose **one** of [balenaEtcher, Raspberry Pi Imager or a guarded `dd` procedure](Install-From-USB). In UEFI firmware, boot the USB device. On systems with Secure Boot on, complete [development certificate enrollment](Secure-Boot) before booting; **append** the certificate without removing existing trusted keys. Windows disk encryption may require its recovery key after changing firmware state.

The boot menu offers **1 LexiKernel** and **2 LexiOS on Linux 7.4**. For the broadest chance of first-boot success, start with **2**; the Linux version in this particular image is **7.4-rc1**. LexiKernel needs active VT-d/AMD-Vi, compatible network/USB hardware and has experimental limitations. [Compare them](Kernels).

## 4. Finish enrollment promptly

On first boot, the `LEXIDATA` partition expands to the USB drive's available space. Read the console status page for the **actual Panel address** (port **8090**) and any setup code it displays. Open the address from a browser on a network you trust.

The setup page presents **Secure enrollment** and **Complete first-boot setup**. Set the root password and administrator credentials. **A code field appears only when the owner-enabled setup-code requirement is active**; the current default has **no setup code**. This means the first visitor to the unconfigured setup page can create the administrator account. Complete setup immediately, without placing an unconfigured device on an untrusted LAN. See [First Boot](First-Boot) and [Security](Security).

## 5. Find your way around the Panel

Once signed in, open `/` to see **Overview**. The same page is available at `/rust` and `/rust/overview` even before any instance exists. There is one **Primary navigation**, grouped **Chat**, **Models**, **Run**, **Tune**, **Measure**, **System**, **Fleet**, and **Help**. Use **Search features, settings and tasks** to find the exact page or a step-by-step task. Search is read-only; a registered task never bypasses normal administrator requirements.

The page guide explains what the current controls are for; **Help and explanations** leads to offline documentation. Status and telemetry summaries may refresh automatically on supported pages, while the page's static snapshot and **Refresh this page** link work with JavaScript disabled. See [Navigation and Help](Panel-Navigation-and-Help).

## 6. Import a model and run it

1. In LexiPanel, open **Models** and use the library/download or upload controls to add a GGUF. A network download is optional; offline import is also supported by the model-management APIs.
2. If integrity matters, review the model's SHA-256/verification state and select verified-only admission. The optional hash-at-load switch trades startup time for additional verification.
3. Open **Instances**. Select the model, an available engine, CPU or GPU device, and an appropriate memory/context plan. Save and start the instance.
4. Open **LexiChat**, select the running model and send a prompt. If startup fails, check the [troubleshooting matrix](Troubleshooting) and [hardware support](Hardware).
5. For an apples-to-apples speed comparison, follow the [benchmark method](Benchmarks), not a single first-run number.

## First-run controls and meaning

| On-screen control | Effect or consequence |
|---|---|
| **Boot menu: 1 LexiKernel** | Loads the experimental kernel and refuses unsupported IOMMU/hardware conditions. |
| **Boot menu: 2 LexiOS on Linux 7.4** | Loads the Linux 7.4-rc1 appliance entry in the current development image. |
| **Secure enrollment → Temporary setup password or console code** *(conditional)* | Accepts the locally shown enrollment credential only when setup-code gating is enabled. |
| **Secure enrollment → Complete first-boot setup** | Records the initial root and administrator credentials; it is a privileged, one-time operation. |
| **Models → download/upload** | Adds user-supplied model data; storage and verification requirements apply. |
| **Instances → Start** | Launches a configured model server; a failed launch should report its reason. |

Next: [Hardware](Hardware) · [Panel Navigation](Panel-Navigation-and-Help) · [FAQ](FAQ) · [Licence](Licence).
