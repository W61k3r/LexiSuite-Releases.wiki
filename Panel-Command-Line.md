# Panel command line (lexi-ctl)

`lexi-ctl` drives the Panel from a terminal or a script. Every page of the Panel has named commands: one command per
thing the page can show or do, with the same names the page uses. A command sends one request to the Panel's own
JSON API, with your token, and prints the answer. The Panel checks every request exactly as it checks a click in the
browser: your role, your token's scope, and the values you send.

## Getting started

1. Make an API token on the Access page and save it in a file only you can read: `chmod 600 ~/.lexi-token`.
2. Point `lexi-ctl` at it: `export LEXIPANEL_TOKEN_FILE=~/.lexi-token`. The Panel address defaults to
   `http://127.0.0.1:8090`; use `--url` or `LEXIPANEL_URL` for another one (see "Another machine" below).
3. Look around:
   - `lexi-ctl help` lists every topic with a one-line summary and how many commands it has.
   - `lexi-ctl help TOPIC` lists a topic's commands with all their options, for example `lexi-ctl help instance`.
   - `lexi-ctl TOPIC NAME --help` shows one command: what it does, the route and role it uses, each option with its
     kind and the range the Panel documents, and a complete example line.

Options take a value as `--name value` or `--name=value`. A value that starts with `--` needs the `=` form.

## Commands that change something need their confirm flag

A command that only reads (lists, shows, plans) runs as typed. A command that changes the machine or the Panel
(starts, stops, saves, deletes, installs) needs one extra flag: `--confirm-NAME`, where NAME is the command's own
name. `lexi-ctl instance delete` needs `--confirm-delete`, `lexi-ctl backup restore` needs `--confirm-restore`.
Without it nothing is sent, and `lexi-ctl` says which flag is missing. The flag is your statement that you meant
this exact command; it is never assumed, and it cannot be put in a script by accident through another option.

Where a Panel page asks you to type a name again before a delete (an instance ID, a file name), the command has an
option for that too, for example `--confirm-id` or `--confirm-name`. Both are needed.

## Values go to the Panel as you type them

`lexi-ctl` checks only the shape of a command line: a number is a number, a required option is present, a list has
no empty item, a JSON value is valid JSON, a change carries its confirm flag. It never refuses a value because it
looks too big or too small. When a value is outside the range the Panel documents, is not one of the listed choices,
or is longer than documented, `lexi-ctl` prints a note that says so and sends it anyway. The Panel decides, and its
answer is printed in full.

## Secrets never go on the command line

Passwords, passphrases, API keys and access tokens are read from a file or typed at the terminal, never taken from
the argument list (where other users of the machine could see them). Their options end in `-file`:

- a path to a file owned by you with mode `0600` or `0400` (a link, a shared file or a file others can read is
  refused), or
- `-` to type the secret at the terminal; nothing is shown while you type.

A secret is never printed back, not in help, examples or error messages. Some requests (a vault restore, signed
requests between fleet members) are sent whole from a private file with `--body-file`.

Long texts that are not secret (a chat export, a command line, a chat template, a license receipt) are read from a
file the same way with their `-file` option; `-` reads standard input.

## Option names

An option is named after the field the Panel reads, with `_` written `-`: the field `every_hours` is
`--every-hours`. A few names belong to `lexi-ctl` itself and keep their meaning in every command: `--output` (where a
download is saved), `--url`, `--token`, `--token-file`, `--timeout`, `--tls-fingerprint`, `--allow-plain-http` and
`--help`. A field with one of those names gets `--body-` (or `--query-`) in front: a Panel field named `output` is
`--body-output`, a field named `url` is `--body-url`, and a secret field named `token` is `--body-token-file`.

Commands that save a file (downloads, exports) need `--output FILE`; the file is created new with mode `0600` and an
existing file is never overwritten.

A few requests are a whole JSON object rather than separate fields (a training form, a plan request): those commands
take `--body JSON`, and the help says which fields the Panel reads.

## Examples

Create a second instance on one GPU, then remove it:

```
lexi-ctl instance create --id second --engine llama.cpp --model /models/a.gguf --devices gpu1 --confirm-create
lexi-ctl instance delete --id second --confirm-id second --confirm-delete
```

Schedule backups every 12 hours, keep 5, and restore one after checking its preview:

```
lexi-ctl backup policy --enabled true --every-hours 12 --retention 5 --confirm-policy
lexi-ctl backup preview --backup manual-1.lpbackup --confirm-preview
lexi-ctl backup restore --backup manual-1.lpbackup --plan-sha256 PLAN-FROM-PREVIEW --confirm-restore
```

Add a remote inference server whose API key is in a private file, and unlock the password store by typing its
master password:

```
lexi-ctl remotes add --name lab --body-url http://10.0.0.5:8080 --api-key-file ~/.lab-key --confirm-add
lexi-ctl passwords unlock --password-file - --confirm-unlock
```

## Topics

| Topic | Commands | What it covers |
|---|---|---|
| `backup` | 18 | Full Panel backups, portable settings files, export and import, restore and recovery |
| `builds` | 16 | Engine builds: install, activate, delete, qualify, build from source, upstream releases |
| `chat` | 48 | The Panel's chat: conversations, folders, shares, files, presets, prompts, knowledge, memory |
| `decisions` | 24 | Typed decisions: profiles, create, validate, prepare, activate, export, the D3 learner |
| `decision-mode` | 13 | Decision mode: calibrate a model for choices, yes/no, routing and scores; quality gates |
| `dlm` | 19 | The DLM strategy layer: policy, strategies proposed, approved, activated; canvas and catalog |
| `quantforge` | 19 | Quant Forge: inventory, plan, allocate, execute, validate; GSQ runs with receipts |
| `engines` | 15 | Engine builds: install, activate, delete, update policy, flag catalogs, capability checks |
| `llama` | 14 | llama.cpp builds: release, install from source or prebuilt, activate, roll back, model sets |
| `router` | 3 | Models of a llama.cpp router instance: list, load, unload |
| `fit` | 27 | Fit a model to this machine: source, solve, plan, build, convert, importance matrix, recipes, verify |
| `fleet` | 19 | The fleet of Panels: members, actions, drains, policy, link checks, campaigns, model sync |
| `health` | 18 | Live state: devices, sensors, metrics, events, alerts, diagnostics, throughput |
| `panel` | 5 | The Panel itself: version, languages, the node it runs on, its route list |
| `inference` | 26 | Inference planning: capabilities, the fabric of workers, schedules and transforms |
| `multinode` | 6 | Serve one model across two machines: plan, probe the link, start, stop |
| `openjev` | 6 | OpenJEV: decisions, launch plans, comparisons and observations with receipts |
| `instance` | 6 | Inference instances: list, create, change, delete, clear a failed start |
| `restarts` | 5 | Managed restarts of an instance: hold traffic, drain, verify, and their history |
| `library` | 13 | Model library: inventory, checksums, verified provenance, imports from disks, archive |
| `gguf` | 5 | GGUF files: the file doctor, and metadata edits written to a new file |
| `bench` | 3 | Benchmark records beyond the program's own bench commands: calibration, real traffic, delete |
| `compare` | 4 | Paired comparisons of live endpoints on the same tasks |
| `curve` | 3 | Decode speed measured at chosen context depths |
| `evals` | 3 | Quality evaluations: perplexity or task results against a baseline |
| `optimize` | 11 | The launch-settings optimizer: runs, trials, apply or roll back, answer-check validation |
| `qualify` | 6 | Qualification evidence records: list, show, compare, export, import, delete |
| `audio` | 12 | Audio models (audio.cpp): catalog, install, models, run, voices, outputs |
| `sd` | 8 | Image generation (stable-diffusion.cpp): generate, jobs, gallery, presets, model downloads |
| `media` | 17 | Lexi Engine media and image jobs: submit, status, result, cancel; audio chat and speech |
| `agents` | 15 | Agents: change ledger and rules, agent permissions and status, the gateway, MCP tools |
| `files` | 8 | Files under the Panel's folders: list, usage, download, zip, rename, new folder, paste, delete |
| `notify` | 8 | Notifications: channels, rules, policy, a test message, the log |
| `workload` | 7 | Workload tuning: observed traffic, experiments, proposals, rollback, settings |
| `maintenance` | 5 | Maintenance windows: list, save, delete, history |
| `kernel` | 4 | The LexiKernel: status, release gates, next boot |
| `release` | 4 | Release evidence: qualification, integration, page symmetry, evidence reuse |
| `webui` | 4 | The chat web UI front end: status, defaults, flags, reverse proxy snippet |
| `distro` | 3 | Distribution state: install, security, security qualification |
| `macos` | 8 | macOS hosts: platform, engines, install, memory, network, telemetry |
| `models` | 8 | Model files: media models, folders searched, downloads, deletion |
| `hub` | 5 | Hugging Face hub: search, list a repository's files, pull, publish with a preview |
| `camelid` | 4 | Camelid instances: model catalog, local models, pull, a test chat |
| `network` | 14 | Host networking: inventory, profiles applied with automatic revert, link tuning trials |
| `pages` | 8 | Page helpers: overview, features, guides, model file checks |
| `quickpower` | 6 | Quick power actions: GPU cap, native cap, performance mode, and their undo |
| `vmguide` | 7 | Guided virtual machines: prepare, start, stop, inspect, run a command, undo |
| `appliance` | 9 | The LexiOS appliance: setup, install, lifecycle, install media (license status is read elsewhere) |
| `branding` | 2 | Branding of the Panel: update the brand and its assets |
| `parameters` | 13 | Launch parameters of an instance: set, plan, estimate memory, templates, the engine's flags |
| `powerctl` | 12 | Host power settings: apply, profiles, boot persistence, watchdog, stability, notes |
| `gputune` | 13 | GPU tuning: apply settings, profiles, boot profile, benchmarks, VBIOS backup and checks |
| `governor` | 6 | The power governor: status, incidents, settings, the safe profile, evidence bundles |
| `gpu` | 2 | GPU power caps: set and clear (gpu status, tuning and power show them) |
| `host` | 2 | Restart or power off the host, after a reviewed preview |
| `profile` | 10 | Saved settings for a model on an instance: list, new, save, load, copy, rename, delete |
| `iprofile` | 6 | Instance profiles: reusable whole-instance settings (parameters, tiers, devices) |
| `tier` | 6 | Fallback tiers of an instance (normal, safe, minimal): save, load, copy, delete |
| `accounts` | 6 | Sign-in: users, the sign-in mode, sign-in keys (accounts status reads the mode) |
| `tokens` | 3 | API tokens: create, rotate, revoke (tokens list reads them) |
| `passwords` | 9 | The personal password store: lock, unlock, entries, generate |
| `vault` | 9 | The key vault: enable, unlock, lock, back up, restore, upgrade |
| `hftoken` | 2 | The Hugging Face access token the Panel downloads with |
| `remotes` | 6 | Remote inference servers: add, test, discover, delete |
| `terminal` | 4 | Terminal sessions on the host: open, input, resize, close |
| `debug` | 8 | Debug kits: settings, create, upload, download, collect from fleet members (also debug bundle) |
| `evidence` | 6 | Signed evidence: status, manifest, build, key, qualification, export |
| `crash` | 4 | Crash evidence: status, stops, journal state, crash report |
| `permissions` | 3 | File permission checks of the Panel's folders: status, preview, fix |
| `license` | 6 | The appliance license: policy, mode, receipts, recovery; the brand license |
| `firewall` | 4 | The host firewall: preview, apply with a timed revert, confirm, revert |
| `lexios` | 8 | LexiOS appliance trust: attestation, secure boot, enrollment, development certificate, firewall |
| `guard` | 1 | The guard's state |
| `fleetpeer` | 13 | Signed requests between fleet members (sent by Panels, rarely by hand) |
| `storage` | 15 | Where models, uploads, backups, exports and results live: test, apply, remove; the model cache |
| `system` | 9 | The host: processes, provenance, time, network addresses (system disks, vms, time also read) |
| `disks` | 5 | Host disks: preview, apply a layout, format, mount, unmount (root; a privileged helper does it) |
| `vms` | 8 | Virtual machines: status, metrics, save, start, stop, delete |
| `update` | 13 | Panel and system updates: check, apply, roll back, approve, the update repository, schedules |
| `train` | 7 | Training runs: start, stop, evaluate, export, turn into a Lexi model |
| `adapters` | 13 | LoRA adapter runs: plan, start, stop, resume, evaluate, attach, deploy, detach |
| `ternary` | 7 | Ternary model training: plan, start, stop, resume, serve |
| `tokengate` | 7 | TokenGate: train or import a gate, evaluate it, bind it to an instance |
| `refusals` | 3 | Refusal checks of an instance's model |
| `abliterate` | 14 | Abliteration: inputs, activation capture, direction discovery, plan, run, promote |
| `tuning` | 11 | Measured tuning: capabilities, plans, compared samples, experiments and their rollback |
| `spec` | 3 | Speculative decoding: capabilities of an engine build, plans for a model, the benchmark matrix |
| `factory` | 5 | The model factory: plan, check, measure and build model variants |
| `benchtools` | 5 | Benchmark tool jobs (llama-bench, quantize) and the CPU kernel benchmark |

The earlier commands keep working as they were: `lexi-ctl status`, `lexi-ctl instance start|stop|restart`,
`lexi-ctl benchmark status|run|stop|export`, the curated read commands (`lexi-ctl models list`, `lexi-ctl gpu
status`, ...), `lexi-ctl security report`, and the generic `lexi-ctl api GET|POST /route` form.

## Another machine

A token goes over plain `http://` only to this machine. For a Panel on another machine use `https://` with the
Panel's certificate fingerprint (`--tls-fingerprint`, printed by the Panel at start), or an ssh tunnel to its
loopback address. See [Panel API](Panel-API) for tokens and scopes.

## Exit codes

`0` success; `1` the answer could not be shown; `2` a command line fault, a refused connection, or an answer from
the Panel that is not a success (its message is printed).
