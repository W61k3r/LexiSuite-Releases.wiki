# Install from USB

**Outcome:** Create a bootable development stick without modifying internal disks. **All data on the selected destination USB device is erased.** Unplug any other removable drives before selecting a destination.

## Prepare and verify

1. Get the current `LexiSuite-051033e-secureboot-dev.img.xz` from [Releases](https://github.com/W61k3r/LexiSuite-Releases/releases), plus its matching `.img.xz.sha256` file. Choose an **8 GB or larger** USB stick. The development image includes **no model weights**.
2. Confirm the archive checksum **before** writing. See [Getting Started](Getting-Started) for the verified command and the difference between compressed and decompressed hashes.
3. Take note of any files you want to preserve, then identify the **entire removable device**, not a partition. Writing the wrong target can irreversibly destroy another operating system or data drive.

## Option A — balenaEtcher

1. Select **Flash from file** and choose the verified `.img.xz` archive; the application handles decompression.
2. Select the intended USB device, verifying its capacity and identity.
3. Select **Flash**, approve the disk write and wait until the application finishes its verification/ejection procedure.
4. Safely remove the stick. Do **not** copy the `.xz` file onto a normal filesystem expecting it to boot.

## Option B — Raspberry Pi Imager

1. Choose the **custom image** option and open the verified `.img.xz` archive.
2. Select **Storage** and verify the intended USB drive.
3. Select **Write**, confirm the destructive action and allow the operation to finish. The application accepts the compressed image directly.
4. Eject the stick. Do not select unrelated operating system presets.

## Option C — Linux command line (`dd`)

Identify the device before writing:

```sh
lsblk -o NAME,SIZE,MODEL,TRAN,RM,MOUNTPOINTS
```

**Replace `/dev/sdX` only after independently verifying its model, capacity and removable status.** `/dev/sdX` is a descriptive placeholder, **not** a real drive to copy literally. Unmount partitions of the selected stick if they were automounted, and check the selected whole-disk destination again. Then run:

```sh
xz -dc LexiSuite-051033e-secureboot-dev.img.xz | sudo dd of=/dev/sdX bs=4M conv=fsync status=progress
sync
```

Because this is a pipe, `dd` can finish after `xz` fails. For a safer script, enable `set -o pipefail` in a Bash shell, and treat **any** nonzero exit as failure:

```bash
set -o pipefail
xz -dc LexiSuite-051033e-secureboot-dev.img.xz | sudo dd of=/dev/sdX bs=4M conv=fsync status=progress
```

For extra integrity assurance, compare the SHA-256 of the decompressed `.img` stream with `LexiSuite-051033e-secureboot-dev.img.sha256` *before flashing*. Do not confuse it with the archive's `.img.xz.sha256` digest.

## Boot and verify

1. Reboot into the machine's **UEFI boot-device menu** and choose the USB entry, not the internal system disk.
2. With Secure Boot enabled, the development certificate must first be [appended to the trusted `db`](Secure-Boot). A refusal before enrollment is expected and protects against unknown signing keys.
3. Choose **1 LexiKernel** or **2 LexiOS on Linux 7.4**. The latter runs 7.4-rc1 in the `051033e` image.
4. On first boot the `LEXIDATA` partition and filesystem grow to fill the stick; this behavior was verified on a physical stick and in a virtual machine.
5. Continue to [First Boot](First-Boot) and create the administrator account immediately. Do not assume the one-time code is required on a default image.

## Write and boot controls

| Control | Meaning |
|---|---|
| **Flash from file / custom image** | Picks the downloaded compressed disk image; must match the checksum. |
| **Select target / Storage** | Picks the device to erase; recheck model and size before confirmation. |
| **Flash / Write** | Destroys the selected device's existing data and installs the disk image. |
| **UEFI boot menu** | Starts the USB's loader rather than the installed internal operating system. |
| **1 LexiKernel / 2 LexiOS on Linux 7.4** | Selects the experimental or Linux-backed runtime. |

If a device is not detected, fails to boot, or will not enroll a key, see [Troubleshooting](Troubleshooting), [Hardware](Hardware) and [Secure Boot](Secure-Boot).
