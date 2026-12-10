# Install LexiOS to an internal disk

> **Status, 12/10/2026 (image `0cb62e8`): in the image, proven in a virtual machine only.** On the plain image of `ad31b74` (12/6/2026) the whole path ran in a virtual machine (18 steps; that run has not been repeated on `0cb62e8`): install through the Panel from the booted stick, power off, start from the installed disk alone, data kept across a restart. It has not been run on a physical machine, and an interrupted install has not been tested. Do not use it on a machine whose data matters.

**Warning: this erases the whole selected disk.** Every partition on it is lost: other operating systems, recovery partitions, model files. Back up what you need to other storage first.

## What you need

- A PC with UEFI, booted from the LexiSuite USB stick (image `45f8ce5` or later; earlier images do not carry the installer).
- First-boot setup completed, and the **root** Panel account. An administrator account cannot install.
- An internal disk of **8 GiB or more** (SATA or NVMe) that reports a serial number.
- With Secure Boot on: the development certificate in the firmware's `db` ([Secure Boot](Secure-Boot)).

The installer refuses: the stick itself, any USB or removable disk, a disk under 8 GiB, a read-only disk, a disk in use (mounted, swap, or the one the system runs from), a disk holding VMware VMFS volumes, and a disk whose partition table is damaged (a backup GPT header without a readable primary one). Since `2922c5c` the installer always reads the disk's raw partition table for the VMware check, so a disk with a damaged table that may hold VMware storage is refused even when the system lists no partitions on it.

## Steps

1. Sign in to the Panel as root and open **Storage**. The card **Install LexiOS on an internal disk** lists every disk with its model, size, serial and, where it applies, the reason it is refused.
2. Choose the disk and select **Preview installation**. The plan lists everything that will be written: the partition table, the two system slots with their integrity data, the boot files, the state partition.
3. Check the serial shown against the label on the disk itself.
4. Tick the box that says the disk will be erased, **type the disk's serial**, and select **Install LexiOS (erases the disk)**. A wrong serial is refused and nothing is written.
5. Wait until the card reports the install as done (about half a minute in the test; 226 MB are written). Keep the stick in until then.
6. Power off, remove the stick, start the PC from the internal disk. First-boot setup runs once on the installed system: it shows a one-time code on the console, and you set the root and administrator passwords again.

## What ends up on the disk

| Partition | Purpose |
|---|---|
| `LEXIOS_ESP` (FAT32) | Signed boot files for slot A and slot B |
| `LEXIOS_A`, `LEXIOS_A_HASH` | System slot A (read-only, checked with dm-verity on every read) and its integrity data |
| `LEXIOS_B`, `LEXIOS_B_HASH` | System slot B, the same system, for updates |
| `LEXIOS_STATE` (ext3 layout, mounted with the ext4 driver) | Everything that changes: settings, accounts, models, logs. It fills the rest of the disk and is mounted at `/data`. |

The installer checks the signature of each boot file and the integrity tree of each system slot before it writes, and reads back what it wrote. Since `2922c5c` it verifies the very bytes it then uses, writes the firmware fallback boot file last, and derives the identifiers it writes from the target disk, so two disks installed from one stick get different identifiers. Partitioning, formatting, mounting and the signature checks are done by LexiOS's own code; no outside disk tool is on the image.

## Limits of this version

- **Linux only.** The installed disk starts LexiOS on Linux. LexiKernel is not installed to the disk; it stays on the stick.
- **No updater configuration.** The installed system's Update page reports "Not configured: No publisher trust anchor is configured". To move to a newer version, install again from a newer stick (this erases the state partition).
- **No resume.** An install that is interrupted (power loss, stick removed) leaves the disk in an unknown state; this case has not been tested. Run the install again from the start.
- **No undo.** Nothing of the disk's earlier contents is kept. Restoring them means restoring your own backup.
- **No dual boot.** The whole disk is taken.
- **Firmware boot entry.** The boot file is also placed at the standard fallback path (`EFI/BOOT/BOOTX64.EFI`), which firmware finds without a boot entry. Whether a particular PC's firmware starts it has not been tested on physical machines.

The LexiSuite programs for Windows, macOS and Linux desktops are a different thing: they install the Panel and engine on an existing system and never touch its disks ([Install on Windows](Install-On-Windows), [Install on Linux](Install-On-Linux)).
