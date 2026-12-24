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
lexi-agent plugin list | inspect FOLDER | install FOLDER | update FOLDER | enable NAME DIGEST PART | verify NAME DIGEST
lexi-agent rules
lexi-agent rules explain run "cargo test"
```

`lexi-agent pair URL` pairs this machine with a LexiPanel, `lexi-agent devices` shows the paired device and
`lexi-agent unpair` ends the pairing. These are optional parts that the owner switches on. They refuse by name until the
machine is enrolled.

Options go before the command: `--folder PATH`, `--json`, `--mode plan|ask|edit|auto`, `--endpoint URL`, `--model NAME`,
`--effort LEVEL`, `--max-output-tokens N`, `--secret-filter MODE`, `--secret-refusals N`, `--outbound-hosts HOSTS`, and `--enable NAME` / `--disable NAME` for the optional parts that
`lexi-agent --help` lists. `doctor` names every failed check and says what Git still lacks.

Every session starts with two switches, both on. With auto mode on, the agent reads, changes files and runs confined
commands inside the session folder without asking. With the folder lock on, a call that reaches outside that folder
follows your rules and is otherwise asked. `--auto on|off` and `--folder-lock on|off` set them for one session (`mode`
and `folder_lock` in `config.json` set them for every session); without either option, a session in a terminal shows
both and asks before it starts. System changes, computer input and Git changes are always asked, and sending data out
needs a rule that names the host. A session started from the Panel runs in `plan` or `ask` mode.

The top row of the interactive screen shows the mode, the tokens used, the context that is left and the model.
`--status-line TEXT` (`status_line` in `config.json`) chooses what follows the mode; `{tokens}`, `{context}`, `{model}`,
`{folder}` and `{session}` stand for their values, for example `"{model} | {context} left | {folder}"`.
In the Panel it is the Status line section of the LexiAgent page, or `lexi-ctl agents agent-status-line-set --line TEXT`.

One model reply may be as long as an eighth of the model's context, at least 2048 and at most 16384 tokens.
`--max-output-tokens N` (`max_output_tokens` in `config.json`) sets another limit. A reply that reaches the limit is
discarded and asked for again in smaller parts, twice at most; after that the session ends as failed, with exit code 4.

The secret filter keeps possible secret material away from the model, the screen and the record. It has two modes:

| Mode | What counts |
|---|---|
| `balanced` (default) | key blocks, known key shapes, Wi-Fi keys, netrc lines, passwords in settings files, addresses and headers with a login, names or values that look like a credential, and writing a file named like a secrets file (`.env`, `credentials`, `secrets`, `*.pem`, `*.key`, `id_rsa`) |
| `strict` | all of that, and any two lines `NAME = value`, whatever they hold |

A match refuses only that call, or withholds only the matching lines of the task or of a result; the session goes on.
After 5 refused calls the session ends as failed. `--secret-filter MODE` and `--secret-refusals N` (`secret_filter` and
`secret_refusals` in `config.json`) change both. Balanced can miss a short password or a hexadecimal key whose name says
nothing, such as `CODE = "..."`; name it for what it is, or use `strict`.
In both modes a line that assigns to a name such as `password` or `token` counts even when it holds no secret, as in
`password = getpass()`. A project folder cannot change these settings; such keys in its file are ignored with a warning.

## Your rules and hooks

`~/.config/lexi-agent/rules.jsonl` holds your permission rules, one JSON object per line. `lexi-agent rules` lists them and
the checks that no rule changes: the agent's own folders, file changes outside the session folder, files whose names say
they hold a password or key, and sending to a host no rule names. When several rules fit a call, deny wins over ask and
ask over allow.

`lexi-agent rules explain KIND SUBJECT` says what a session would decide about one call before you rely on a rule. KIND is
`read` or `write` (a path), `run` (a command in quotes) or `fetch` (a web address). It names the rule or the check that
decides, and the hooks of enabled plug-ins that fit the call. The call is not run. `--mode` and `--folder` before the
command choose the session it is asked for.

The Panel shows the same under **LexiAgent, Hooks and rules**. Plug-ins are looked at, installed and switched part by part
under **LexiAgent, Plug-ins**; `plugin-store` must be on. An administrator who signed in with name and password installs,
updates and turns on a plug-in and approves a proposed call; an API key can look, turn off, remove, decline and stop.

## Several agents at once

`lexi-agent swarm start` runs several agents at the same time on one engine. Options go before `swarm`, as for `run`:

```
lexi-agent --model NAME swarm start "Summarize a.md" "Summarize b.md"      # one agent for each task
lexi-agent --model NAME swarm start --agents 3 "Write part {agent} of {agents} to part-{agent}.md"
lexi-agent swarm list                 # the runs, newest first
lexi-agent swarm show RUN 2           # what agent 2 answered, or why it has no answer
lexi-agent swarm stop RUN 2           # stop one agent; without a number the whole run, without a run every run
```

- With one task, `--agents N` gives it to N agents; `{agent}` and `{agents}` in the text become each one's number and
  how many there are. With several tasks, `--agents N` runs N of them at a time.
- The agents work in the session folder: they read files there, and in `ask`, `edit` and `auto` mode they also create and
  change them. They run no commands and ask nothing.
- In `ask` mode one question comes before they start. In `plan` mode they only read.
- The run is one session: its secret filter, its record (`lexi-agent record ID`) and its stop key cover every agent.
  Ctrl-C stops them all.
- A run may take up to an hour. An agent whose answer cannot be used is tried once more.
- `list`, `show` and `stop` work from another terminal while a run goes on; with `--json` before `swarm` they print JSON.

All agents share one graphics card, so each gets slower as their number grows. More than 8 at the same time are started
with a warning.

`lexi-agent swarm measure` tells you whether splitting work costs accuracy with your model. It makes small tasks whose
answers it knows (counting, adding, listing over short made-up files), asks the model each one whole, then split among
several agents at once, and prints how many were right each way, the time and the tokens. It joins the split answers
itself, so it does not measure how well a model plans the split. The model has no tools in it.

```
lexi-agent --model NAME swarm measure --tasks 20 --agents 4
```

A model can also split a task among agents by itself, with the tool `swarm_plan`. That needs the optional part `swarm`:
`lexi-agent features on swarm`, or **Turn swarm on** on the Panel's Swarm page. `swarm start` needs no switch, unless
`features.json` names `swarm` under `disabled`.

In the Panel, **Swarm** (under LexiAgent) starts agents, shows each one's state, answer, tokens and speed while they work,
and stops one or all. Under **Card work of this run** it shows, where the engine reports its steps, what a step took on the
card, the tokens it gave and its expert reads. `lexi-ctl swarm list|show|start|stop` does the same from a terminal.

## Prompt chains

`lexi-agent chain FILE [TEXT]` asks the model the prompts of a JSON file one after another. `{{input}}` in a prompt is TEXT,
and `{{ID}}` is the answer of the step with that id. The model gets no tools in a chain: it reads and changes nothing.

```
{"start": "draft", "max_calls": 6,
 "steps": [
  {"type": "prompt", "id": "draft", "template": "Write a short notice about: {{input}}"},
  {"type": "check", "id": "review", "template": "Answer PASS if this notice names a date, or say what is missing: {{draft}}",
   "pass_word": "PASS", "back_to": "draft", "max_rounds": 2},
  {"type": "prompt", "id": "short", "template": "Give this notice in one sentence: {{draft}}"}],
 "edges": [["draft", "review"], ["review", "short"]]}
```

| Step | What it does |
|---|---|
| `prompt` | asks once; with `output_tag`, only the text inside that tag of the answer is kept |
| `route` | the first line of the answer picks the next step from `routes`, a list of `[label, step]`, or else `default` |
| `parallel` | asks the prompts named in `branches`, then `merge_template` with their answers |
| `check` | goes on when the answer begins with `pass_word`; otherwise the answer becomes `{{input}}` and the chain goes back to `back_to`, at most `max_rounds` times |

`edges` lists `[step, next step]`; a step without one ends the chain. `lexi-agent chain check FILE` names everything wrong with
a file and asks nothing. A chain that does not finish says why, gives its last answer and ends with an exit code other than 0.

## Limits of a session, and checks

- `--max-turns N` and `--max-tool-calls N` limit one session: the limit is kept before a request is sent and before a
  call runs.
- `lexi-agent prompt` checks a prompt (`check`), builds one from its parts (`build`), and shows and marks the course of
  the Panel's Prompts page (`rules`, `course`, `exercise`).
- `lexi-agent plugin inspect FOLDER` shows a plug-in, part by part, before anything is installed.

## Optional parts: features, skills, documents, tables, the development suite

`lexi-agent features` lists every part of the program with its state. `lexi-agent features on NAME` and `features off NAME`
switch one for every later session of this account; `--enable NAME` and `--disable NAME` do it for one run. The switches
are in `features.json` in the private settings folder, `~/.config/lexi-agent/`. A part named under `disabled` there stays
off whatever a command says. The parts marked `required` in `lexi-agent --help` cannot be switched off.

| Part | What it adds | What it needs |
|---|---|---|
| `skills` | `skill_load`: your own instructions for a kind of work, listed to the model at the start and read when they fit | folders under `~/.config/lexi-agent/skills/` |
| `knowledge` | `knowledge_search`: searches your own documents and gives numbered passages an answer can cite | text and Markdown files under `~/.config/lexi-agent/knowledge/` |
| `tables` | `table_query`: filters, groups and sums a CSV file of the session folder with exact decimals | nothing more; files up to 16 MiB and 100,000 rows |
| `dev-suite` | builds, tests and changes LexiSuite itself | the development suite, which is on the developer image |
| `swarm` | `swarm_plan`: the model splits a task among several agents (see above) | nothing more |

**A skill** is a folder with a file `SKILL.md`. The folder has the skill's name, and every further file is listed under
`resources`:

```
---
name: release-notes
description: Write release notes from a change list
when: [release notes]
resources: [style.md]
---
Read style.md first. Then write one line for each change, results before internals.
```

The skills folder and its files must belong to you alone (`chmod 700`, `chmod 600`); a skill that does not fit is left out
and the session says why. `lexi-agent skill inspect ARCHIVE` checks a skill archive and `skill install ARCHIVE` adds it.

**The development suite** gives the agent these tools: `dev_verify`, `dev_tree_new`, `dev_list`, `dev_read`, `dev_edit`,
`dev_build`, `dev_test` and `dev_receipt`. It changes source only in work trees of its own, and every build runs offline
through `lexi-dev`, which checks the source and the toolchain first. The suite is looked for in
`/data/panel/engines/devsuite`; `dev-suite.json` in the settings folder can name another place:
`{"root": "/absolute/folder"}`. Turn it on with `lexi-agent features on dev-suite`.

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

An engine that listens on its own machine only is reached through an SSH tunnel. Keep the tunnel open in one terminal,
or as a service, and give the agent its local end:

```
ssh -N -L 127.0.0.1:18081:127.0.0.1:8080 USER@ENGINE-HOST
lexi-agent --endpoint http://127.0.0.1:18081/v1 --model NAME setup
```

### On a Raspberry Pi

LexiAgent runs on a Raspberry Pi with 64-bit Ubuntu; the model runs on another machine. From the image to a pin:

1. Copy `agent/linux-arm64` from the volume to the Pi and run `sudo sh install.sh` there. The system-wide install is the
   one to use on Ubuntu: it installs the AppArmor profile that the agent's confined commands need, and the PWM rule.
2. Connect the engine, by the secure link or by a tunnel (above), and check with `lexi-agent doctor`.
3. See what the board has. These two commands need no settings and change nothing:

```
lexi-agent board chips      # GPIO chips, buses, ports and PWM controllers, with their header pins
lexi-agent board suggest    # a read-only board.json of what is free on this board
```

4. Save the parts you want, readable by you alone, and turn the part on. Set `"access": "read-write"` only for the lines
   the agent may drive:

```
lexi-agent board suggest > ~/.config/lexi-agent/board.json
chmod 600 ~/.config/lexi-agent/board.json
lexi-agent features on board
```

5. Ask for it in plain words, from a folder for the task:

```
mkdir -p ~/bench && cd ~/bench
lexi-agent run "Set header pin 11 high for one second and tell me what you read back."
```

The agent passes the header pin on as you gave it, the tool looks up its line, and the question you answer names both: `drive gpiochip0 line 17 (header pin
11) to 1 (push-pull) for 1000 ms, then back to what they were`.

To let the agent look at the board without a question each time, add these lines to `~/.config/lexi-agent/rules.jsonl`
(`chmod 600`). Output changes are asked whatever the rules say:

```json
{"name":"board info","decision":"allow","tool":"board_info","effect":"read_outside"}
{"name":"gpio read","decision":"allow","tool":"gpio_read","effect":"read_outside"}
```

Good to know on a Raspberry Pi 5 with Ubuntu:

- Pins that belong to a bus that is on (I2C on header pins 3 and 5, SPI on 19, 21, 23, 24 and 26, the serial port on 8
  and 10) are shown as used by that bus and are left to it.
- The serial port on header pins 8 and 10 (`/dev/ttyAMA0`) carries the system console and a login prompt as installed.
  For a device on those pins, take `console=ttyAMA0,115200` out of the boot command line and run
  `sudo systemctl disable --now serial-getty@ttyAMA0`.
- The PWM controller that is on as installed drives the fan. PWM on header pins 12 and 35 (GPIO18 and GPIO19) comes with the overlay
  `dtoverlay=pwm-2chan` in `/boot/firmware/config.txt` and a restart; `lexi-agent board chips` then shows its pins.
- A line stays driven at its last level after the program that drove it ends. Use a timed drive, or release the line.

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
- Lines are numbered per chip (`lexi-agent board chips` lists the chips); I2C addresses are `0x03` to `0x77`,
  one by one or as a range such as `"0x08-0x77"`.
- Nothing outside the list is reachable. A missing, empty or unreadable list, or one that others can read, means no
  board tools; the session note and `lexi-agent doctor` say why.
- Every output change is asked of the person and written to the session record.
- The account needs access to the device nodes, usually through the group that owns them (often `dialout` or
  `gpio`). For PWM, install system-wide once (`sudo sh install.sh`) for the udev rule above.

The same list serves the person's own commands:

```
lexi-agent board info
lexi-agent board get gpiochip0 27 --bias pull-up
lexi-agent board scan 1                    # which of the allowed I2C addresses on bus 1 answer
lexi-agent board set gpiochip0 17=1 --hold-ms 2000
lexi-agent board release gpiochip0 17      # back to an input, so it can be read again
lexi-agent board pwm 0 0 --period-ns 20000000 --duty-ns 1500000 --enable
```

The agent's `gpio_write` takes `hold_ms` for a timed drive: one approved call drives the lines, reads them back at the end
of the time and puts them back to what they were, also when the session is stopped in between. On a Raspberry Pi the GPIO
tools take a line number or a header pin (1 to 40); a supply or ground pin is refused by name.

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

**What the readers answer.**

- For SquashFS, xar, journal logs, CAB and 7z, and for the compressed payload of deb and rpm packages, the
  structure is listed, and compressed content answers that its decoder is not supplied or not attached.
- Container images are recognized: a read answers that the adapters are not configured.
  A container image packed as tar is identified as tar unless the format is named.
- Plain xz streams are read. An xz stream that uses a branch-conversion filter is refused by name.

## Your own commands, further instruction files, calendar and task list (off as installed)

Three optional parts. Turn each on in the owner's `features.json`, or with `--enable NAME` for one run. The session
says at its start what each part found and what it left out, and why.

**`own-commands`.** A file `commands/NAME.md` in the private settings folder becomes the command `/NAME`: typed as
the task, with words after it, it is filled in and becomes the task.

```
---
description: Review a file
allowed_tools: read_file
---
Review $ARGUMENTS and list the faults.
```

`/review src/main.rs` then asks for a review of that file. `allowed_tools` narrows what is offered for the task; a
command never gives a permission. Commands come only from your settings folder, never from the workspace.

**`instruction-files`.** Beside `LEXI.md`, the session also takes the files `LEXI.md` names with
`@include notes/style.md`, and `LEXI.local.md`. Each is used only after you approve its exact text, as for `LEXI.md`
itself: the session names the line to add to `approved-instructions`. A changed file needs a new approval.

**`connectors`.** The tool `connector_call` reads your calendar and your task list, and changes the task list if you
allow it. The file `connectors.json` in the private settings folder, readable by you alone, names them:

```
{"calendar": "/srv/notes/calendar.ics", "tasks": "/srv/notes/tasks.md",
 "allow": ["calendar.read", "tasks.read", "tasks.write"]}
```

Without `allow` they are only read. Every change of the task list is asked. These are files on this machine; no
account and no network is involved.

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

| Page | What it is for | `lexi-ctl` |
|---|---|---|
| LexiAgent (`/rust/agent/lexi-agent`) | Sessions, optional parts, secret filter, status line | `agents agent-parts`, `agent-secret-filter`, `agent-status-line` |
| Plug-ins (`/rust/agent/lexi-agent/plugins`) | What is installed and what each part starts; a folder is looked at before anything is installed | `agents agent-plugins` |
| Hooks and rules (`/rust/agent/lexi-agent/rules`) | Your permission rules and hooks; **Try a call** says what a session would decide | `agents agent-rules` |
| Swarm (`/rust/agent/lexi-agent/swarm`) | Start several agents, follow them, stop a run or one agent | `swarm` |
| Agent launcher (`/rust/agent/lexi-agent/launcher`) | Agents as folders, see below | |
| Developer kit (`/rust/agent/lexi-agent/kit`) | Checks for agent work, see [Development tools](Development-Tools) | |

Four settings can also be given in the environment of `lexi-agent`: `LEXI_AGENT_MAX_OUTPUT_TOKENS` (as
`--max-output-tokens`), `LEXI_AGENT_SECRET_FILTER` (`balanced` or `strict`), `LEXI_AGENT_SECRET_REFUSALS` (how many
refused calls end a session) and `LEXI_AGENT_STATUS_LINE` (as `--status-line`).

### Agent launcher

**Agents > LexiAgent > Agent launcher** keeps agents as folders under `agents/` in the Files root. A new agent is made
by answering questions about its task, its tools and what counts as success. **Launch** starts an ordinary LexiAgent
session with that definition: it asks before every action that needs an answer, on the Sessions page, and stops at its
time limit. Each run leaves a record; **Judge** compares its answer with the success list. A schedule is read back as
the next dates it names; nothing starts by itself. From a terminal, `lexi-dev agent` in the developer edition works
on the same folders.
