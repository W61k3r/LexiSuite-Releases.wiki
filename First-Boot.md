# First Boot and administrator enrollment

**Outcome:** Finish the one-time LexiOS enrollment without exposing an unclaimed Panel on an untrusted network.

## What appears after selecting a kernel

1. From the USB boot menu select **1 LexiKernel**, **2 LexiOS on Linux 7.4** or, where the menu shows it, **3 LexiKernel (GPU)**; entry 2 starts by itself after 5 seconds. The Linux entry is the released **Linux 7.4**, unmodified. Entry 3 is the entry for a Radeon RX 7900 series card; without one it runs on the processors.
2. The first boot expands the `LEXIDATA` data partition and filesystem to fill the stick (verified for both kernels).
3. Read the **local status console**. It reports the signing/Secure Boot state, the **setup code** and the **Panel address**. In the USB appliance the Panel listens on **port 8090**; the actual network address is displayed locally. Do not guess an address. On the **2 LexiOS on Linux 7.4** entry the address starts with `https://`, and below it the console prints `Certificate SHA-256 (compare with the browser's warning):` followed by the fingerprint in two rows of colon-separated pairs.
4. Use another browser on the **trusted local network** to open that displayed address. The Panel made its own certificate, so the browser warns once: open the certificate details, check that its SHA-256 fingerprint matches the console, and only then continue. A plain `http://` request from another machine is redirected to `https://`; clear text is answered only for the machine itself. On the LexiKernel entries (1 and 3) the Panel still uses plain `http://` on the local network. Before enrollment, the browser shows a standalone **First-boot setup** page with the **Secure enrollment** form, not the normal authenticated dashboard.

## The local console keyboard

The status console reads the machine's own USB keyboard. Type a letter and press **Enter**:

| Key | Under LexiKernel | 
|---|---|
| **N** | Shows the address and that the Panel's port is open to the network. |
| **U** | Shows the Panel URL. |
| **Y** | Shows the version, Panel health and whether the data volume is mounted. |
| **R** / **P** | Reboot / power off. Each asks you to type `YES REBOOT` or `YES POWER OFF` (either letter case) and press Enter; anything else cancels. Services are stopped first. |
| Other letters | Under LexiKernel these actions are done from the Panel; the console says so. The Linux 7.4 entry performs them at the console. |

**Esc** clears the line. USB keyboards and mice are on by default; the boot option `lexios.usb_hid=0` turns them off.

## Create the administrator

1. Review the **hardware security summary** above the form, including any critical or unknown status; stop to investigate unexplained failures.
2. In **Temporary setup password or console code**, enter the **setup code** shown on the machine's own screen after `Setup code:`: six words, for example `valet field opposite clouds divided word`. Type it in either letter case, with single or several spaces between the words. A code is valid for 30 minutes; after that the screen shows a new one. The code unlocks this form only and is discarded after enrollment. (A Panel installed on a computer you already use takes its temporary setup password here instead: `Lp1-` and four groups of four characters, typed in either case, with or without the `Lp1-` and the dashes.) The fifth wrong code from one address makes that address wait a minute, and the wait doubles with each further miss, up to 15 minutes. Wrong codes typed from other addresses do not make you wait.
3. Enter **Root password (12+ characters)** and **Confirm root password**.
4. Review **Administrator username** (the installed default is supplied in the form), choose **Administrator password (12+ characters; uppercase, lowercase, digit)**, and confirm it.
5. Optionally set **LexiOS hostname (optional)** according to your local naming policy.
6. Select **Complete first-boot setup**. Do not interrupt a credential or network write. After enrollment, sign in as the administrator and review **Access**, **System**, **Network** and **Models** in the Panel.

### Who needs the setup code

Every browser on another machine needs the setup code: someone who can reach the Panel over the network but cannot see the machine's screen cannot create the administrator. Only a browser on the machine itself (a loopback connection) may enroll without it. Complete first boot on a network you trust all the same.

If you do not have the code, do not try values: read it from the machine's screen or ask whoever installed it.

## After enrollment

- Open [Models](Panel-Models), add an appropriately verified model and configure it under [Instances](Panel-Instances).
- Use [Network and Access](Panel-Network-and-Access) to review users, permissions, token scopes, firewall and network exposure. An admin-only terminal and password vault are documented in [Files, Terminal and Passwords](Panel-Files-Terminal-Passwords).
- Inspect [Diagnostics](Panel-Diagnostics) when the Console or Panel reports errors. The debug kit records failed UI requests but does not intentionally collect credentials.
- When the kernel reports that storage usage or CPU usage cannot be measured under LexiKernel, **do not interpret empty metrics as zero utilization**; see [Kernels](Kernels).

## Enrollment form reference

| Control (label as shown) | What it does / consequence |
|---|---|
| **Temporary setup password or console code** | The setup code from the machine's screen (six words), or on a Panel installed on an existing system its temporary setup password (`Lp1-xxxx-xxxx-xxxx-xxxx`); proves you can see the machine. Required from any other machine. |
| **Root password (12+ characters)** | Sets the privileged system credential used for major system work. |
| **Confirm root password** | Must match the root password; prevents an accidental unrepeatable value. |
| **Administrator username** | Names the first Panel administrator. |
| **Administrator password (12+ characters; uppercase, lowercase, digit)** | Sets the initial administrator login credential. |
| **Confirm administrator password** | Must match the administrator password. |
| **LexiOS hostname (optional)** | Sets an optional local machine label; it is not a network address to enter in the browser. |
| **Complete first-boot setup** | Submits a privileged, one-time enrollment; do not allow an untrusted visitor to reach this page first. |

If the page does not appear, the network fails or setup does not complete, follow [Troubleshooting](Troubleshooting). See also [Secure Boot](Secure-Boot) and [Security](Security).
