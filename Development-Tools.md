# Development tools

The developer edition of LexiSuite carries its own tools for work on the source: the program `lexi-dev` for a
terminal, and the pages under **Development** in the Panel. `lexi-dev` alone prints its commands.

## Pages of the Panel

| Page | What it is for |
|---|---|
| Repository (`/rust/dev/repository`) | State, history, differences and branches of the source tree |
| Search work tree (`/rust/dev/search`) | Text and files of the tree |
| Build and test (`/rust/dev/build`) | Builds and tests, their messages and earlier runs |
| Shaders (`/rust/dev/shaders`) | A shader's text, its compiled form and its checks |
| Objects (`/rust/dev/objects`) | Symbols of programs, object files and archives, with readable Rust and C++ names |
| Images (`/rust/dev/images`) | The images built from the tree |
| Agent work (`/rust/dev/agent`) | Tasks and transcripts of agent work on the tree |
| Development tools (`/rust/dev/tools`) | The `lexi-dev` command families below, as forms |
| Developer kit (`/rust/agent/lexi-agent/kit`) | The checks for agent work, as forms |

`lexi-ctl dev` reaches the same pages from a terminal; [Commands of lexi-ctl](Reference-Commands) lists its commands.

## Command families of lexi-dev

| Family | What it does |
|---|---|
| `check` | Spelling and wording against your own lists, forbidden text and likely secrets in files, commit messages, crates from outside, two builds compared byte by byte. `check hash`, `inflate`, `format` and `storage` read a file a second time with separately written code and name every difference |
| `project` | Issues and decisions as text files, a text index with search, merge conflicts shown and settled, new crates, two folders kept the same |
| `review` | A review of a branch kept in the repository itself: versions, comments, approvals, check results and what is missing before a merge |
| `serial` | A console for machines that show their start only on a serial line; `serial read PORT` captures for a set time or runs a script |
| `kernel` | `kernel arm-boot` builds the 64-bit ARM LexiKernel image and starts it in QEMU; `card-table`, `card-qualify` and `card-result` test LexiOS in QEMU with a graphics card handed to it. The ARM image has run in QEMU only |
| `engine-shaders` | `engine-shaders features` lists the language features the engine's shaders use |
| `volume` | A work volume in the free space of a stick or image file; `volume plan` writes nothing |
| `ext` | Makes, checks, reviews and installs plug-ins |
| `hooks` | Tries expected permission decisions against LexiAgent's own gate |
| `agent` | An agent folder from the terminal: `agent grade` judges a run, `agent schedule` and `agent watch` start runs at recorded times while the command is open |
| `inspect` | What a model's screen or page calls, a page's source or layered settings files come to |
