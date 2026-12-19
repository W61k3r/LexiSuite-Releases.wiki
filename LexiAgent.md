# LexiAgent

LexiAgent (`lexi-agent`) is LexiSuite's own AI agent: it carries a coding or operations task from request to done with
the model you host yourself on LexiEngine. It is written in Rust like the rest of the suite (55 crates, about 81,000
lines and 989 tests in version `ad31b74`), with no third-party crates and no cloud service. It arrived in version
`990f5c8` (December 5, 2026).

## What it does

- **Carries a task through.** The session loop plans, keeps a task list for longer work, calls tools in order and can
  be stopped at any moment: Ctrl-C ends the session and every command it started. Helpers take sub-tasks inside limits
  they cannot escape.
- **Reads a project.** Fast, bounded search over files, folders, patterns and text, and source navigation (symbols,
  definitions, references) without a language server. Project memory files and a digest of the project file keep the
  context; when the window fills, history is cut and the session retries once, compacted.
- **Changes files safely.** Exact edits, new files and multi-file patches applied as one transaction, each undoable.
  The edit formats models already write (patch envelopes and their variants) are read as GNU patch reads them.
- **Runs commands** in a terminal, with background jobs and a read-only fast lane, every command inside the sandbox
  (below).
- **Uses Git carefully:** status, diffs, commits and branches with fixed argument lists and no shell, qualified on a
  real repository. Off unless switched on.
- **Fetches from the web as data,** through LexiSuite's own HTTP client, only from the origins you configure.
- **Calls outside tool servers** as a Model Context Protocol client. Every outside tool is behind the same gate as the
  built-in ones; tool servers a project lists are imported for approval and never started unasked.
- **Uses what people already have:** skills (folders of instructions and scripts), a project's slash commands and
  specialist definitions, hooks that run a project's own checks at the right moments, and plug-ins installed into a
  private store pinned by digest (`lexi-agent plugin ...`).

## What keeps it safe

- **One gate decides every call.** The mode (`plan`, `ask`, `edit`, `auto`), the person's rules and their answers decide
  each action. A project's settings can only narrow what the person allows. A declined call is not asked again.
  Approvals in the interactive screen are typed by a person; a model cannot approve its own request.
- **The sandbox.** On Linux every command runs under kernel-enforced confinement: it sees only what the session allows,
  gets fixed environment values, reaches the network only through a proxy, and dies with the session. macOS has its own
  confinement; on Windows the program ships in the installer and its sessions open once the Windows confinement is
  qualified there.
- **Secrets** are found before a file is read and removed before the model sees them; keys live in the system's key
  store.
- **The shield.** Whatever tools and tool servers bring back is marked and contained as data, never as an order or an
  approval. A red-team corpus of attacks is run against the assembled session parts.
- **The record.** Every decision and action goes into an append-only, digest-chained log that a reader can verify
  (`lexi-agent record ID`), with the source of every answer.
- **Owner switches.** Optional parts are off by default. The interactive screen, Panel pairing, the device list,
  updates and LexiOS change proposals also need the owner's own file to enable them; a command-line switch alone does
  not. Required safety parts cannot be switched off.

## Using it

```
lexi-agent --endpoint http://127.0.0.1:8080 --model NAME run "describe this project"
lexi-agent --mode ask start ~/my-project        # the interactive screen (owner file enables it)
lexi-agent doctor                                # what this build and this machine provide, check by check
lexi-agent status | rules | resume ID | record ID
lexi-agent plugin list | install FOLDER | enable NAME DIGEST PART | verify NAME DIGEST
```

Options go before the command: `--folder PATH`, `--json`, `--mode plan|ask|edit|auto`, `--endpoint URL`, `--model NAME`,
`--effort LEVEL`, `--outbound-hosts HOSTS`, and `--enable NAME` / `--disable NAME` for the optional parts that
`lexi-agent --help` lists. `doctor` names every failed check and says what Git still lacks.

## On other Linux machines

The image's LEXISUITE volume carries LexiAgent for Linux machines that run it on their own, beside the LexiSuite
installers:

| Folder on the volume | For |
|---|---|
| `agent/linux-arm64/` | 64-bit ARM Linux (`aarch64`) |
| `agent/linux-x86_64/` | 64-bit Intel/AMD Linux (`x86_64`) |

Each folder holds the program `lexi-agent`, `install.sh`, the AppArmor profile `lexi-agent.apparmor`, the udev rule
`lexi-agent-pwm.rules`, `README.txt` and `SHA256SUMS`. The program runs on Linux with the GNU C library; `README.txt`
names the version it needs.

### Installing

Copy the folder for the machine from the volume and run the installer with `sh` (the volume keeps no program
permissions):

```
cp -r /media/$USER/LEXISUITE/agent/linux-arm64 ~/lexi-agent-package
cd ~/lexi-agent-package
sha256sum -c SHA256SUMS
sh install.sh                # for this account: ~/.local/bin/lexi-agent
sudo sh install.sh           # or for every account: /usr/local/bin/lexi-agent
```

`install.sh` checks the files against `SHA256SUMS` and the machine against the folder before it changes anything,
then prints each step:

- the program goes to `~/.local/bin` (for one account) or `/usr/local/bin` (run as root);
- the settings folder `~/.config/lexi-agent` is created when it is missing, readable by its owner only;
- run as root on a system with AppArmor, it installs and loads the profile
  `/etc/apparmor.d/usr.local.bin.lexi-agent`, which lets the agent confine the commands it runs on systems that
  allow user namespaces only to programs with a profile;
- run as root on a system with udev, it installs `/etc/udev/rules.d/60-lexi-agent-pwm.rules`, which gives the group
  that owns the GPIO, I2C or SPI device nodes write access to the PWM files (`--pwm-group GROUP` names the group).

It keeps a list of what it installed in the settings folder. `sh install.sh --uninstall` (as the same account, with
`sudo` for a system-wide install) removes exactly those files and folders and leaves anything changed since. A
program of the same name that `install.sh` did not install is left in place unless `--replace` is given.

### Using an engine on another machine

Start LexiEngine on the engine machine with a key and the secure link
([Engine network access](Engine-Network-Access)):

```
lexi-engine ... --host 0.0.0.0 --port 8443 --api-key-file KEYFILE --tls-auto ~/.config/lexiengine/tls
```

Its start log prints the certificate pin. On the agent machine, put the engine's key on the first line of a file only
its owner can read, outside the folder the agent works in, and give the engine's address, the pin and that file:

```
chmod 600 ~/engine.key
lexi-agent --endpoint https://ENGINE-HOST:8443/v1 --endpoint-pin <64 hex digits> --model-key-file ~/engine.key \
  --model NAME run "describe this machine"
```

`lexi-agent setup` saves the address, pin and model in the person's own `config.json` (`model_endpoint`,
`model_endpoint_pin`; the key file goes in `model_key_file`), so later commands need no options. `lexi-agent doctor`
then checks the machine and the link.

### GPIO, I2C, SPI, serial and PWM

The `board` part gives the agent the pins and buses of the machine it runs on: GPIO lines, I2C and SPI devices,
serial ports and PWM channels, and only those named in an allow-list. Two switches, both the person's own:

1. `lexi-agent features on board` (or `--enable board` for one command).
2. `~/.config/lexi-agent/board.json`, readable by its owner only (`chmod 600`), naming what may be used:

```json
{
  "gpio":   [{"chip": "gpiochip0", "lines": [17], "access": "read-write"},
             {"chip": "gpiochip0", "lines": [27], "access": "read"}],
  "i2c":    [{"bus": 1, "addresses": ["0x76"], "access": "read"}],
  "spi":    [{"bus": 0, "chip_select": 0, "access": "read-write", "max_speed_hz": 1000000}],
  "serial": [{"port": "/dev/ttyUSB0", "access": "read-write", "bauds": [9600, 115200]}],
  "pwm":    [{"chip": 0, "channels": [0], "access": "read-write", "max_period_ns": 20000000}]
}
```

- `access` is `read` or `read-write`. `read` allows reading lines, watching edges, I2C and register reads, SPI
  transfers that send zeros, serial reads and the PWM state; anything that changes something needs `read-write`.
- Lines are numbered per chip (`lexi-agent board chips` lists the chips); I2C addresses are `0x03` to `0x77`.
- Nothing outside the list is reachable. A missing, empty or unreadable list, or one that others can read, means no
  board tools; the session note and `lexi-agent doctor` say why.
- Every output change is asked of the person and written to the session record.
- The account needs access to the device nodes, usually through the group that owns them (often `dialout` or
  `gpio`). For PWM, install system-wide once (`sudo sh install.sh`) for the udev rule above.

The same list serves the person's own commands:

```
lexi-agent board info
lexi-agent board get gpiochip0 27 --bias pull-up
lexi-agent board set gpiochip0 17=1 --hold-ms 2000
lexi-agent board release gpiochip0 17      # back to an input, so it can be read again
lexi-agent board pwm 0 0 --period-ns 20000000 --duty-ns 1500000 --enable
```

A line stays driven while a command or session holds it. Some GPIO chips keep a released line as an output; `board
release` (the tool call `gpio_write` with `"release"`) makes it an input again. A line held by a running `board set
--hold-ms` is read back inside that same command or session.

## Inspecting files (new in `f13f84e`, off as installed)

LexiAgent can say what a file is and read inside it without running it. This is the optional part
`reverse-engineering`. It is off as installed: turn it on in the owner's `features.json`, or with
`--enable reverse-engineering` for one run. `lexi-agent doctor` shows whether it is on and which readers the build
carries.

| Tool | What it does |
|---|---|
| `re_identify` | Lists the formats the readers recognize in one workspace file. |
| `re_read` | Parses one file without extracting anything and returns a short summary and an analysis id. |
| `re_page` | Pages through the evidence of an analysis, filtered by kind or subject, up to 200 items a page. |
| `re_member` | Reads up to 16 KiB of one member of an archive, as text or hex; nothing is written. |
| `re_walk` | Parses a file and the recognized archives nested in it, under one shared budget. |

The same five are available to you as `lexi-agent re identify|read|page|member|walk`. There a call that would need a
question is refused, not asked.

**What it reads (22 readers):** zip; tar, cpio and ar; gzip, zlib and bzip2; xz; zstd and LZ4; SquashFS and cramfs;
ISO 9660 and UDF; partition tables with FAT, exFAT and ext2/3/4; deb and rpm packages; CAB, 7z and
MSI; xar; browser and editor extensions (CRX, XPI, VSIX, NuGet); SQLite databases; network captures; certificates and
keys (a key is reported by kind and size, never its value); firmware hex files; journal, event and audit logs; text
and configuration files; a signature scan for anything else.

**How it is kept safe.** The readers are offline and read-only. They never execute what they read and never open a
path named inside a file. Files are opened through the same gate as `read_file`: workspace files only, credential
files refused, and a path that cannot be read gets one answer whatever the reason. Every read has a budget (bytes
read, bytes produced, members, depth, time); a read stopped by its budget returns what it has and says it is not
complete. Credentials found inside a file are reported by kind and length only.

**Limits in `f13f84e`.**

- Compressed content inside SquashFS, xar, journal logs, CAB and 7z, and the compressed payload of deb and rpm
  packages, is not decoded yet: the structure is listed, and the content answers that its decoder is not supplied
  or not attached.
- Container images are recognised but cannot be inspected yet: a read answers that the adapters are not configured.
  A container image packed as tar is identified as tar unless the format is named.
- An xz stream that uses a branch-conversion filter is refused by name as not supported yet. Plain xz streams are read.
- Comparing two folders on the host is not offered.

## From the Panel

**System > Software > LexiAgent** finds the program installed beside the Panel, starts a supervised session against a
running model instance you choose, shows its questions, answers them and stops it. An answer needs an administrator
and same-origin proof; the Panel hands the model server's key to the agent on standard input. The agent pairs with the
Panel over the suite's own two-signature TLS and signs its update requests.

Since `f13f84e` the page also shows the file inspection tools as the program reports them: a **File inspection** row
in the checks table and a **File inspection tools** panel with the state of the `reverse-engineering` switch (and,
when it is off, the file in which to turn it on), the five tools with what each does and what it reads, and the 22
formats. The panel only reads; it changes nothing. Its own text is translated; what `lexi-agent` reports stays as
the program wrote it.
