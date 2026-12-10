# Install LexiSuite on Windows

> **Status, 12/10/2026 (image `4431349`): on the image, built and tested on Linux, not yet run on a Windows PC.** The `windows/` folder of the `4431349` image carries `LexiSuite-Setup.exe` and the stick writer `lexisuite-flash.exe`; `suite/windows-x86_64/` carries the Panel, the engine and the seven programs the Panel starts (listed below under What is installed). All are built from this version's source by the release build for 64-bit Windows, import only Windows system libraries, and their license notices are in `windows/licenses/`. The Windows build of the Panel and the installer is compiled and its tests run on Linux in this version's release gate; none of these programs has yet been run on a Windows PC, so treat an install as a first test and report what happens.

The Windows installer runs on **Windows 10 or Windows 11, x64**. It installs the Panel and Engine from the `LEXISUITE` USB volume without booting that volume. GPU drivers are supplied by Windows and your GPU vendor; this installer does not install or change them.

## From the USB stick

Open `windows/LexiSuite-Setup.exe` on the `LEXISUITE` drive. Its menu offers:

1. **Install**: choose the Panel, Engine, or both, then **This user** or **All users**. Only an all-users installation requests administrator elevation. The optional “reachable from other computers” selection opens TCP 8090 on *private* Windows networks; the default is loopback only.
2. **Run from the stick**: starts the portable Panel and Engine from `suite/windows-x86_64/`, creates a data folder in `Documents/LexiSuite` (or the folder supplied with `--data`), and opens the local Panel. No services, logon tasks, registry entries, firewall rules, or program files are installed. The separate data folder holds models and settings.
3. **Upgrade**: stages a new copy of selected programs before replacing the installed version. Data stays in its existing folder and the previous program generation is saved alongside the current generation. Start the setup executable on the **new** USB medium for upgrades rather than running the setup copy inside the current installation.
4. **Roll back**: restores the saved program generation, including its previous component and network selections. Models, settings, and keys are not rolled back.
5. **Uninstall**: unregisters startup entries, removes the program generations, shortcut, uninstall entry and the owned firewall rule. By default models, settings, and keys remain. If you explicitly choose to delete data, the installer displays the folder to be deleted and asks for confirmation.
6. **Check (doctor)**: lists CPU, available RAM, display adapters and adapter-reported memory and drivers, free disk space, Vulkan loader presence, and NVIDIA/AMD display-driver presence. Some Windows adapter memory values use a 32-bit field and can under-report cards with large VRAM; confirm their true capacity using the vendor's driver utility.

The installer expects `windows/LexiSuite-Setup.exe` and `suite/windows-x86_64/lexi.exe` and/or `suite/windows-x86_64/lexi-engine.exe` on the same media root. An install does not proceed if a selected component is missing.

## What is installed

An install copies the programs in `suite/windows-x86_64/` into the install folder. The Panel finds each program it starts beside `lexi.exe`, so **Run from the stick** uses the same set from the stick itself.

| Program | Installed with | What it does |
|---|---|---|
| `lexi.exe` | Panel | The Panel. |
| `lexi-agent.exe` | Panel | LexiAgent. |
| `lexi-engine.exe` | Engine | The engine (Vulkan, with speech and picture models on Radeon cards). |
| `lexi-launch.exe` | every install | Starts the engine instances the Panel's **Instances** tab runs. |
| `lexi-terminal-worker.exe` | every install | The **Terminal** tab's session. |
| `lexi-mcp.exe` | every install | LexiAgent's tool connection to the Panel. |
| `lexi-engine-quantize.exe` | every install | Model conversion for **Fit** and Quant Forge. |
| `lexi-train.exe` | every install | The **Training** tab's runs. |
| `lexi-utility.exe` | every install | Embedding and reranking instances. |

## Panel tabs on Windows

These work on Windows as on Linux: Status, Monitoring, Models, Downloads, Instances, Benchmarks, Fit, Chat, Files, Terminal, Logs, Backup and restore, Access, Fleet, TokenGate and Training. Starting and stopping the LexiSuite services uses the Windows service manager.

These control a Linux system and are not offered on Windows; where one is reached, the Panel shows the reason instead of the control:

| Feature | Reason shown |
|---|---|
| Virtual machines | KVM virtual machines require Linux |
| Firewall management | netlink firewall management requires Linux |
| Network configuration | network configuration is unavailable on Windows |
| Storage mounts and disks | Linux storage mount control is unavailable on Windows |
| Install media and partitioning | install media and partitioning require Linux |
| Secure Boot | Secure Boot appliance controls require Linux |
| LexiOS appliance | LexiOS appliance management requires Linux |
| Power helpers | Linux power helpers require Linux |
| Graphics card tuning | Linux sysfs is not available on this OS |
| Diagnostics bundle | diagnostics bundle requires Unix |

The Panel's reachability on the network is set by the installer's "reachable from other computers" choice and Windows Firewall, not by the Panel's network page.

## Installed locations

| | This user | All users |
|---|---|---|
| Programs | `%LOCALAPPDATA%\Programs\LexiSuite` | `%ProgramFiles%\LexiSuite` |
| Data | `%LOCALAPPDATA%\LexiSuite` | `%ProgramData%\LexiSuite` |
| Startup | `LexiSuite-Panel-<profile-id>` and/or `LexiSuite-Engine-<profile-id>` logon tasks | `LexiPanel` and/or `LexiEngine` automatic Windows services |
| Start menu | User Start menu `LexiSuite.url` | All-users Start menu `LexiSuite.url` |
| Uninstall registry | `HKCU\Software\Microsoft\Windows\CurrentVersion\Uninstall\LexiSuite` | Corresponding `HKLM` key |

The Start menu shortcut opens `http://127.0.0.1:8090`. It is created only when the Panel is installed. Current-user task names carry a stable profile-derived suffix so different users do not overwrite each other's scheduled tasks. All-users services are registered with the program command lines `"<path>\lexi.exe" --service` and `"<path>\lexi-engine.exe" --service serve --models-dir "<data>\models"`, with automatic start and restart-on-failure recovery. Both programs carry their own Windows service entry: the Panel reports running once its listener is up and drains its connections on a stop.

Machine services are configured through a small audited Windows system interface in `lexi-sys` rather than shelling out to `sc.exe`. It calls `CreateServiceW` for new services, `ChangeServiceConfigW` for upgrades, and `ChangeServiceConfig2W` for restart-on-failure recovery and the non-crash failure flag. Startup, shutdown and removal use `StartServiceW`, `ControlService` and `DeleteService`. The installer remains safe Rust. Services are registered to start automatically; recovery requests restart after five seconds, with a 24-hour reset interval. The Engine is configured and started before the Panel. Old services are removed if a later install deselects their component; uninstall removes both possible registrations.

User tasks use Task Scheduler, firewall changes use the built-in `netsh advfirewall` interface, and Apps & Features entries use the Windows uninstall registry. For an all-users install, administrator privileges are required to use the service manager. Cleanup failures are reported rather than silently implying that a registration was removed.

Only all-users installations can request the inbound firewall exception. To change exposure, upgrade/reinstall with the chosen selection. Remote Panel access additionally requires the Panel's own authentication policy; enabling the rule does not bypass that policy. Avoid plaintext remote access on untrusted networks.

## Command line

From the USB root's `windows` directory:

```text
LexiSuite-Setup.exe install --scope user
LexiSuite-Setup.exe install --scope all --reachable
LexiSuite-Setup.exe install --scope user --no-engine
LexiSuite-Setup.exe run --data "D:\AI Data"
LexiSuite-Setup.exe doctor
LexiSuite-Setup.exe upgrade --scope all
LexiSuite-Setup.exe rollback --scope all
LexiSuite-Setup.exe uninstall --scope user
LexiSuite-Setup.exe uninstall --scope all --delete-data
```

For a relocated payload, pass `--media "D:\"` to install or upgrade. Installation is refused if the named media root does not contain the expected Windows payload folder. A current-user installation does not change system firewall rules; use all-users installation for optional LAN reachability.

**Current limitations:** This is a text-mode Windows installer, not a graphical wizard. On Windows, large GPU memory values may be under-reported by the built-in adapter interface. The Linux release programs cannot be copied to Windows; the Windows programs are the ones in `suite/windows-x86_64/`. The programs are not code-signed, so Windows SmartScreen may ask before the first start.

## Build and qualification status

The release build compiles every Windows program on this page for 64-bit Windows from the version's own source, with the Rust standard library and the mingw-w64 start-up code (notices in `windows/licenses/`). The installer's plans (install, upgrade, rollback, uninstall, service order and removal) and the Panel's service states are tested on Linux in the release gate. Running on Windows itself (service start and stop, logon tasks, elevation, firewall rule, rollback, the Panel tabs listed above) has not been done yet.
