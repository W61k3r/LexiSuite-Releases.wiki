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

## From the Panel

**System > Software > LexiAgent** finds the program installed beside the Panel, starts a supervised session against a
running model instance you choose, shows its questions, answers them and stops it. An answer needs an administrator
and same-origin proof; the Panel hands the model server's key to the agent on standard input. The agent pairs with the
Panel over the suite's own two-signature TLS and signs its update requests.

## Not yet in the program

Desktop control (screen pictures through a privacy boundary, input, the accessibility tree, remote consoles) is in the
source with its tests; `doctor` reports it as not assembled in this build.

See also: [Agents and MCP](Panel-Agents-and-MCP), [Security](Security), [Release notes](Release-Notes).
