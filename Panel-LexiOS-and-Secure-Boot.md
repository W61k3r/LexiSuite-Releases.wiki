# Panel LexiOS and Secure Boot

Use the **LexiOS console** at `/rust/lexios` to confirm first-administrator enrollment, examine firmware Secure Boot evidence, and check what LexiKernel actually reports on this machine. These screens are read-only unless they redirect to the existing protected first-boot form or trusted next-boot owner. They do not write firmware keys or storage devices.

Use [Install From USB](Install-From-USB) for writing and testing the development image, [First Boot](First-Boot) for initial credentials, [Secure Boot](Secure-Boot) for more background, and [Kernels](Kernels) for kernel behavior.

## Enable Secure Boot with the development certificate

1. Sign in as an administrator and open **LexiOS console** > **Open Secure Boot guide** (`/rust/lexios/secure-boot`). Read **Firmware Secure Boot**; `unknown` is not evidence of protection.
2. Under **Download development certificate**, compare the offered certificate's SHA-256 fingerprint to `292771943AD940C7F02F9DB8D69C47BFE6F88F8B6C42E7BCD38E6EDF4D483D8C` (the certificate of images from `45f8ce5`, November 29, 2026, on). Select **Download verified development certificate** when available. If not available, retrieve the public `EFI/LEXIOS/OWNER.DER` file from the matching development USB and have an administrator provision it to this Panel. Never enroll an unverified public certificate. The website never distributes a private signing key.
3. Before changing firmware trust, retain recovery access to any encrypted operating system on the computer.
4. Restart into the firmware setup. Leave existing platform, exchange and allowed-signature keys in place. Under Secure Boot key management open **Authorized Signatures (db)**, choose **Append**, *not* Update, Replace or Delete. Locate `EFI/LEXIOS/OWNER.DER` on the USB, verify the certificate, confirm appending, then enable Secure Boot and save the firmware settings. The menu wording differs across computers.
5. Reboot the development image, return to **Firmware Secure Boot**, and select **Refresh Secure Boot status**. `Secure Boot: on` requires an observed enabled SecureBoot variable and disabled SetupMode variable. If firmware cannot report both, it remains unknown.
6. Enter firmware setup again to verify that the development certificate is present in db alongside the previous trusted entries. **Verify firmware trust** explains this separately because even Secure Boot `on` does not prove db enrollment. Use `/rust/lexios/tasks/lexios.secure-boot` to check each guided step.

**Undo:** Under **Authorized Signatures (db)** remove **only** the appended development certificate. Preserve the original certificates. Firmware enrollment and undo require physical presence; Panel checks cannot perform either action. This is a **development** certificate, not production qualification.

The public development image presents Linux 7.4 and LexiKernel boot entries. Where the boot menu shows it, a third entry, **3 LexiKernel (GPU)**, is the entry for a Radeon RX 7900 series card; without one it runs on the processors. Booting one does not establish that all of the other's capabilities are available.

## Enroll the first administrator from another computer

1. Boot the machine to its first-run console and read the one-time setup code from its screen (six words after `Setup code:`; see [First Boot](First-Boot)). The code is never displayed by the Panel or by a guide.
2. From the other computer, open `/setup` on the running Panel and enter **Temporary setup password or console code**. Every remote enrollment requires this code; only a directly verified loopback connection may omit it.
3. Enter **Root password (12+ characters)** and **Confirm root password**. Choose **Administrator username**, **Administrator password (12+ characters; uppercase, lowercase, digit)** and **Confirm administrator password**. You may leave **LexiOS hostname (optional)** at its default.
4. Select **Complete first-boot setup**. The server validates confirmation fields and the one-time code, then closes enrollment after success. If the code expires, renew it locally at the console rather than placing it in a URL, guide or support request.
5. Sign in with the newly enrolled administrator and open `/rust/lexios/first-boot`. **Enrollment status** should say `completed`. The task `/rust/lexios/tasks/lexios.first-admin` provides reminders and a final owner-state check.

Root credentials and administrator credentials are never collected by the LexiOS guide. Enrollment changes are one-time and cannot be undone by replaying the code; later account changes belong to protected administration.

## Check LexiKernel support on this machine

1. Open `/rust/lexios/kernel` and read **Running kernel**. Linux is explicitly reported as Linux; the Linux compatibility interface alone cannot identify LexiKernel.
2. Inspect **Measured subsystem capabilities**. Each reported subsystem is `available`, `unavailable` with the owner's reason, or `unknown` if malformed or absent. Missing evidence never becomes a support claim.
3. Open **Open detailed kernel status and next-boot selection** (`/rust/kernel`) for additional owner readings and any trusted next-boot control. Requesting next boot does not change the currently running kernel or reboot the machine.
4. Review **Release qualification**. The protected release-gate ledger compares LexiKernel with the Linux reference kernel the ledger names; it is not a result of this image's Linux boot entry. Use `/rust/lexios/tasks/lexios.check-kernel` for the guided checks.

## The LexiKernel page

`/rust/kernel` shows the state of every `lk.*` switch of the running LexiKernel (off, active, or refused with its
reason) and what is set for the next boot, the CPU topology, the NUMA nodes and the huge page pools as the kernel
reports them, and the native GPU status. Under Linux the page says that these readings belong to LexiKernel. What the
switches do: [LexiKernel on many CPUs](LexiKernel-Many-CPUs).

**Devices this kernel found** lists what LexiKernel itself reported about the machine since it started: chipset, USB4
controllers, fast network cards, accelerators it knows but does not drive, devices left out of the start with the
reason, and PCI Express errors that were on record (`lk.pcie_hw=1`). Several kinds appear only when their boot switch
is on. The same list in a terminal: `lexi-ctl kernel hardware`; in a program: `GET /api/kernel/hardware`.

**Build and check tools** lists six programs that a person starts in a terminal: the graphics self-test, the model check
under LexiKernel, the image builder, the LexiKernel build tasks, the LexiOS build tasks and the LexiAgent packages. For each one the card says what it
does, whether it is installed here, its version and the command line. The Panel starts none of them. The same list in a
terminal: `lexi-ctl kernel build-tools`; in a program: `GET /api/kernel/build-tools`.

## Choose the next boot: kernel and LexiKernel switches

The **Choose next-boot kernel** card on `/rust/kernel` appears for administrators when the boot owner (the LexiOS
appliance service) advertises it. Under LexiKernel the page shows **Switches of the next boot**: every switch with its
values and what it does, to read. To set one, start LexiOS
from the same drive and use the card there, or open the drive on another computer and add the word to the line
`cmdline=` of `EFI/LEXIOS/BOOT.CFG`. Under LexiOS the card sets two things for the next start:

- **Kernel.** The boot menu's default: LexiOS (Linux 7.4) or LexiKernel; where the menu shows **LexiKernel (GPU)**, that is a third choice. The default stays until changed. The menu still waits 5 seconds, and pressing 1, 2 or, where the menu shows it, 3 still picks another entry. The default is changed from the LexiOS entry (key 2).
- **Switches.** The `lk.*` switches of the next LexiKernel boot. Each one has its own drop-down with a sentence that says what it does, in six groups: processors and scheduling, memory, graphics cards and inference, direct memory access and faults, storage, network and USB, and sensors and device lists. "not set" keeps the kernel's own default. `lk.isolcpus` takes a CPU list such as `2-5,7`, `lk.hugepages_1g`, `lk.gpu_power_cap_w` and `lk.gpu_power_log_s` take a number. **Not offered here** names the switches this kernel refuses, does not use, or that could end the start, each with the reason and the word to write into `BOOT.CFG` by hand. `lexi-ctl kernel switches` prints the whole list with values. `lk.xe` is still listed, but this version refuses it: the part that drives an Intel Arc card is missing. Keyboards, mice and drives that are plugged in at a USB hub are used only with `lk.usb_hubs=1`; it was tried in an emulator, not with a real hub. `lexi-ctl kernel next-boot` shows the current choice in a terminal, and `lexi-ctl kernel next-boot-set` sets it; `lexi-ctl kernel next-boot-set --help` has an example (in a shell, put the text after `--body` in single quotes).

Start words that are new in this version. The Radeon ones have not been tried on a real card yet:

| Word | What it does |
|---|---|
| `lk.engine=cpu` | The engine on the processor starts with the system. Without it, it waits until the Panel starts it. |
| `lk.gpu_power=on` | Reads the Radeon's temperatures, power, fan and clocks, and writes its power limit when the card starts. |
| `lk.gpu_power_cap_w=WATTS` | The limit that `lk.gpu_power=on` writes. `0` writes none and only reads. |
| `lk.gpu_power_log_s=SECONDS` | Time between two lines about the working card in the boot log: 5 when left out, `0` for none. |
| `lk.syncobj_fast=1` | A program that waits for the card looks again for a microsecond before it sleeps. |
| `lk.memory_truth=1` | Memory figures also count mapped files. |
| `lk.model_store=1` | `/data/models` is also reachable as `/models`. |
| `lk.ssbd=off` | Leaves the processor's store bypass protection off: faster, less safe. |
| `lk.usb_hubs=1`, `lk.usb_report_hid=1`, `lk.usb_rndis=1` | USB hubs; keyboards and mice without the simple boot mode; the network of a phone on USB. Hubs and keyboards were tried in an emulator only, the phone network not with a phone. |
| `lk.xhci_hw=1` | One more try for a USB port that failed, and up to three restarts of a USB controller that stopped. |
| `lk.kfd=native`, `lk.kfd_run`, `lk.kfd_stall_s`, `lk.kfd_aql` | The compute interface of the Radeon and its test words. Not offered in the Panel; written into `BOOT.CFG` by hand. |

The owner writes the stick's `\EFI\LEXIOS\BOOT.CFG` (only the switches of this list; every other boot argument stays) and the menu
default in `DUALBOOT.CFG`. Nothing there can override a signed digest, size or key: the loader refuses such arguments, and
so does the owner before writing. Each change raises a generation number. A form read before another change is refused
("reload"), so two browsers cannot overwrite each other. The running kernel never changes and nothing reboots.

Switches that LexiKernel cannot honor on this machine are reported as refused on the kernel page after the next boot;
they never stop the boot. Spreading user threads over all CPUs needs `lk.shootdown=nmi` as well: a CPU in a long system
call runs with interrupts masked and answers only an NMI.

The Linux boot path cannot report LexiKernel-only subsystem results. The kernel console refuses to infer GPU, inference, recovery or supervisor support without owner evidence.

## LexiOS parts

**LexiOS parts** (`/rust/lexios/parts`) lists what a LexiOS system holds beside the Panel and the engine: the control
and change services and whether they run, the driver domain and card memory words of the boot policy, the runtime
libraries checked against the image, the card files and the card self-test program. From a terminal:
`lexi-ctl lexios parts`.

## Controls and tooltips

Every help marker is attached to a named control or capability. Where the first-boot form is still active, its field markers appear directly next to the labels.

| Control | Tooltip |
| --- | --- |
| LexiOS console | Opens first-boot, firmware trust and kernel-status guidance without changing the machine. |
| Secure Boot status | Reads firmware Secure Boot and setup mode; missing evidence is unknown, not enabled. |
| Download development certificate | Offers only the public certificate whose fingerprint matches the documented development image; it does not enroll a key. |
| Enroll in firmware db | Explains how to append the development certificate to the allowed-signatures list while preserving existing keys. |
| Verify firmware trust | Reminds you to inspect the firmware db; Secure Boot enabled alone does not prove certificate enrollment. |
| Console setup code | Requires the one-time console code for remote enrollment; only a verified loopback connection may omit it. |
| Root password | Sets the separate root password for major system administration during first-boot setup. |
| Administrator username | Names the first administrator; enrollment is a one-time operation. |
| Administrator password | Requires at least twelve characters with uppercase, lowercase and a digit for the initial administrator. |
| Optional machine name | Sets a machine name during first-boot enrollment, or leaves the default when omitted. |
| Complete first-boot setup | Submits the one-time administrator and root credentials to the protected setup owner, never to the guide. |
| Enrollment status | Reports whether first administrator enrollment remains pending, without revealing a code or password. |
| Running kernel | Uses the kernel owner identity to distinguish Linux from LexiKernel rather than guessing from kernel version text. |
| Kernel capabilities | Shows reported LexiKernel subsystems and explains why each missing reading is unavailable or unknown. |
| Qualification gates | Displays protected release-gate results without turning a missing check into a passed qualification. |
| Next-boot kernel | Sets the default kernel of the boot menu. It stays until changed; the menu keys still choose another entry. It does not reboot. |
| Guided tasks | Runs one checked task step at a time using the caller's permissions; firmware and credentials still require manual action. |

## API readouts and permissions

Authenticated administrator requests can read `GET /api/ux/lexios/secure-boot`, `GET /api/ux/lexios/development-certificate`, `GET /api/ux/lexios/enrollment`, and `GET /api/ux/lexios/kernel-capabilities`. They delegate to the protected owners `GET /api/system/security` and `GET /api/kernel/status`. The independent qualification owner remains `GET /api/kernel/release-gates`. The certificate response returns base64-encoded **public** certificate bytes only if a regular, bounded provisioned file has exactly the expected SHA-256 fingerprint. Otherwise the UI says why the download is unavailable.

All new API routes refuse non-administrators. The existing `/setup` endpoint is a distinct, one-time authentication flow and remains available before the first administrator exists. Guides never reveal setup secrets or change firmware settings. Only guide inputs used by the current action are validated and substituted; unused inputs do not invalidate an unrelated read. Route paths still reject unsafe identifiers, and evidence is checked against the current owner response. The LexiOS step form remains separate from `/setup`, where credentials must be entered directly.
