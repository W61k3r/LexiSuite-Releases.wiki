# Troubleshooting — symptoms, causes and fixes

**Outcome:** Identify the failure point, avoid destructive workarounds and collect enough non-secret evidence to report an issue. Start with the local status console, then the Panel's **Diagnostics**, **Logs**, **Crashes** and hardware/capability views once enrollment is complete.

## Boot, firmware and installation

| Symptom | Likely cause / what to check | Safe recovery |
|---|---|---|
| USB drive is not listed as a boot option | USB writer selected wrong device, firmware is not starting the UEFI entry, or image is corrupt. | Recheck archive checksum, reflash the correct removable drive and choose its **UEFI** boot entry. Avoid writing the internal disk. |
| `dd` finished but stick will not boot | Pipeline decompression failed, incomplete write or wrong destination. | Recheck `.img.xz.sha256`; repeat the [pipefail-protected procedure](Install-From-USB) after verifying the device. |
| Secure Boot rejects both entries | Development owner certificate not present in firmware `db`, different signing key, or a tampered image. | Verify exact image/checksum and append the matching `OWNER.DER`/`.esl`; **do not replace factory keys**. Refuse to use a checksum-mismatched image. |
| Secure Boot menu offers only reset/delete keys | Firmware cannot append a certificate through that UI, or an administrator has locked key management. | **Stop**. Do not clear existing platform or Microsoft keys. Use firmware with supported append, consult its administrator, or use a non-Secure-Boot test environment under your policy. |
| Windows asks for its recovery key after enrollment | Firmware trust database change triggered disk encryption recovery. | Retrieve the saved recovery key; resume protection afterward. Do not alter disks, reinstall Windows or clear Secure Boot keys to bypass recovery. |
| LexiKernel refuses boot because IOMMU is absent | Intel VT-d / AMD-Vi not enabled or not functional. | Enable the supported IOMMU mode in firmware, or boot the **Linux 7.4** entry. Do not bypass DMA isolation. |
| LexiKernel boots but cannot get network link | Unsupported NIC or revision, unplugged cable, or driver initialization mismatch. | Verify link and model/revision against [Hardware](Hardware). Boot Linux entry for a wider set of drivers; include NIC details in a report. |
| No available Panel address on console | Network did not configure, service did not start, or boot incomplete. | Read local boot/status messages, verify physical link and DHCP, and use [Diagnostics](Panel-Diagnostics) if accessible. Do not invent an address or assume another port. |
| USB data partition seems smaller than the stick | First-boot expansion is incomplete or usage reporting is unavailable (especially under LexiKernel). | Allow first boot to complete. Compare capacity using the Linux entry; missing LexiKernel storage metrics are a **known gap**. Do not repartition live evidence media impulsively. |
| Secure Boot status displays development signing | Expected development signing, **not** a production certificate. | Read [Security](Security); do not present development-signed media as production-qualified. |

### "LEXIKERNEL STOPPED" on a blue page

The large text names the stage and the reason. Smaller yellow lines underneath, when present, are the diagnosis: `LK:USB:INITIAL_SCAN_ERROR` lines describe each USB controller that failed (its status registers and connected ports), and `LK:IOMMU:AMD-VI` lines report what the IOMMU refused. Photograph the whole page and include it in a report. The Linux entry (2) still boots on the same stick.

## First boot, account and Panel

| Symptom | Likely cause / what to check | Safe recovery |
|---|---|---|
| No setup code on the machine's screen | Enrollment is already complete, or the data volume is not mounted. | Sign in with the administrator account; if the screen reports the data volume missing, see [Diagnostics](Panel-Diagnostics). |
| Setup form requires a code not known to the browser user | Every remote enrollment needs the code shown on the machine's own screen (six words after `Setup code:`; on a Panel installed on an existing system, the temporary setup password `Lp1-xxxx-xxxx-xxxx-xxxx`). | Read it from the screen or obtain it from the device operator; type it in either case. A code is valid for 30 minutes, then the screen shows a new one. Five wrong codes lock that address out for a while. Do not share it in support logs. |
| Sign-in or the setup form says to wait | The fifth failed sign-in from one address within 15 minutes starts a wait that doubles with each further failure, up to 15 minutes; the fifth wrong setup code makes that address wait a minute or more. Only the address that failed waits (for IPv6, a whole /64 network waits after 64 failures). | Wait for the time shown, then use the right credentials. Another machine is not affected. A lost administrator password is reset from the machine's console. |
| Keys do nothing at the local console | A keyboard that is not a standard USB (boot-protocol) keyboard, or `lexios.usb_hid=0` on the boot line. | Try another USB keyboard or port; use the Panel from another machine. Type a letter, then Enter. |
| Setup reports password validation failure | Root/admin confirmation mismatch or administrator password fails length/complexity. | Use the exact form labels: root 12+ characters; admin 12+ with uppercase, lowercase and a digit; match confirmation values. |
| Setup page is visible to an unexpected visitor | Unenrolled Panel reachable from a shared network. | Isolate the device, have the legitimate operator complete enrollment before reconnecting, and assess whether another account was already created. |
| Browser cannot open the Panel | Wrong displayed address, network isolation, firewall or incomplete enrollment. | Read the **console's address and setup state**; appliance Panel uses **port 8090**. Developer installs have different defaults. |
| Browser warns that the Panel's certificate is not trusted | The Panel on the Linux entry serves HTTPS with a certificate it made itself. | Compare the certificate's SHA-256 fingerprint in the browser with the one on the console; continue only if they match. |
| `http://` address jumps to `https://` | Clear text from another machine is answered only with a redirect to `https://`; clear text is served to the machine itself only. | Use the `https://` address the console shows. |
| The console's fingerprint changed | The machine got an IPv4 address the Panel's own certificate did not name, so the Panel made a new one. | Compare the new fingerprint before you accept it; a certificate you supplied with `LEXI_TLS_CERT` and `LEXI_TLS_KEY` is never replaced. |
| Native page says **unavailable with a reason** | Feature depends on Linux services or an unsupported LexiKernel capability. | Keep the reported reason and switch to Linux if the operation is required. Do not mistake the refusal for a successful action. |
| Browser freezes just after LexiKernel console | Open, not re-tested: intermittent LexiKernel browser-boot freeze (1 of 5 boots in the last recorded series, November 7, 2026). | Record boot kernel and logs, retry via Linux for functional work, report reproducible diagnostics; there is no confirmed root-cause fix yet. |
| A Panel operation fails but no detailed toast appears | API, permission or service failure recorded in the failed-request log. | Collect **Diagnostics → debug kit** and **Logs**, scrub for secrets before transfer; do not assume an unreported mutation succeeded. |
| Cannot open an admin-only feature | Session has insufficient role, or privileged route rejected the request. | Ask an authorized administrator to grant the required role. Never bypass controls with a direct API call. |

## Models, performance and updates

| Symptom | Likely cause / what to check | Safe recovery |
|---|---|---|
| No models to select | Development image ships without model weights. | Use [Models](Panel-Models) to download, upload or import a model; verify its integrity before serving. |
| Verified-only import refuses a model | Model SHA-256 missing, incorrect or admission policy does not accept the artifact. | Recalculate and compare its real digest; use a trusted, complete model. Do **not** disable verification solely to conceal a mismatch. |
| Instance fails to start | Missing engine runtime/library, invalid flags, model/device mismatch or insufficient memory. | Review explicit launch error, [Builds and Engines](Panel-Builds-and-Engines), model metadata and [Fit Lab](Panel-Fit-Lab); don't invent extra flags. |
| GPU unavailable on LexiKernel | The native GPU drivers are linked in but have not run on a card; a Linux driver-domain guest is used for GPU work. | Use **Linux 7.4** on the USB, or record a kernel capability refusal; no native LexiKernel Vulkan guarantee exists yet. |
| Slow CPU inference under LexiKernel | By default a process's threads run on one CPU; the boot switches `lk.user_cpus=all` and `lk.shootdown=nmi` spread them (tested in virtual machines only), and most system calls still share one machine-wide lock. | Run comparable workloads under Linux; [benchmark](Benchmarks) each environment independently. |
| GPU/CPU power or storage counter is blank | Telemetry not implemented for that kernel/device. | Read capability status; do not report blank as zero. Use Linux where supported. |
| Faster engine result cannot be reproduced | Different image/kernel, model quant, MTP, power cap, KV cache, context, temperature or insufficient repeats. | Follow the full [benchmark protocol](Benchmarks), including fresh random prefixes, three runs and honest one-run long-context labels. |
| TLS download fails on older endpoint | Native runtime deliberately rejects older TLS, TLS 1.2 without extended master secret or unsupported certificate/private-key options. | Use a supported, certificate-verifying TLS endpoint; **do not disable verification**. |
| An update or rollback is refused | Signature/rollback validation, inconsistent backup or failed preflight. | Preserve signed evidence, use [Storage, Backup and Updates](Panel-Storage-Backup-Updates) to inspect/restore a verified backup; never overwrite rollback evidence by force. |

## Reporting a reproducible problem

Record **image identity** (the `<id>` in the image file name), boot choice, observed signing state, device model/revision, engine/model quantization, exact **error text**, successful/failed steps and whether the behavior repeats. Capture local logs and a diagnostic bundle through [Diagnostics](Panel-Diagnostics). **Remove secrets and personal data** before sharing: passwords, enrollment codes, API tokens, private model prompts and unrelated files. Hardware qualification requires real-device evidence; virtual-machine results cannot be described as physical runs.

## Troubleshooting controls

| Control | Effect / caution |
|---|---|
| **Boot menu: 2 LexiOS on Linux 7.4** | Uses the Linux 7.4-rc6 runtime where experimental-kernel services are missing. |
| **Diagnostics / Debug kit** | Collects bounded failure evidence; review contents before sharing. |
| **Access / Roles** | Lets authorized administrators grant the minimum required permissions. |
| **Models → Verify** | Reports integrity status; a failed hash comparison requires a trustworthy source artifact. |
| **Storage / Backup / Restore** | Works with saved recovery evidence; follow the review/confirmation path for destructive restores. |

[Home](Home) · [First Boot](First-Boot) · [Secure Boot](Secure-Boot) · [FAQ](FAQ)
