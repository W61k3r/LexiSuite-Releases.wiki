# Panel Navigation and Help

Use **Overview** for the node summary, **Help** for offline instructions, **Find a feature** to search registered controls, and **Guided tasks** for operator workflows. Every link opens a Panel page, not an external search.

## Tabs on top, drop-down menus and sub-tabs

The Panel is the classic Panel page at `/`. Its tabs run across the top, and each tab opens a drop-down menu of its
pages; the tab that is open shows the same pages as a row of sub-tabs under the bar. Every page opens inside this
frame, so the header, instance bar and tabs stay the same wherever you are.

| Tab | Pages |
| --- | --- |
| **Status** | Overview, Statistics, Crashes, Alerts, Notifications |
| **Chat** | Chat, Workspace, My settings, Administration |
| **Models** | Models, Download, Templates, Library, Modalities, Lexification, Storage cache |
| **Parameters** | The selected instance's settings |
| **Workload** | Real-traffic observations and auto-fit proposals |
| **Engines** | Engines, Builds, Decisions, Speculation, API |
| **Media** | Images, Speech, Transcription, Video |
| **Optimize** | Optimize, Backend tuning, Validate, Monitor |
| **Bench** | Bench, Comparison, Compute kernels |
| **Fit** | Fit, Allocation and routing, Training, Abliteration lab, Measured quantization, Checkpoint import, Offline tools, Loom |
| **GPU** | GPU, GPU Tuning, Card test |
| **Fleet** | Fleet, Sync, Multi-node, Links |
| **Files** | The file manager |
| **System** | In sections. Overview: System monitor, Overview, LexiOS parts; Network: Network, Firewall, Encryption, Time, Paired devices; Storage: Storage, Backup & recovery, Installers & USB; Access: Users & access, Passwords, Security, Guard and policies, Agentic system, Attestation; Hardware: Hardware & drivers, Power options, VM hosting; Software: Updates, Services, Linux distribution install, LexiAgent, Branding, Administration; Tools: Diagnostics, Logs, Terminal |
| **Help** | Help, Guided tasks, Find a feature |

Hover or click a tab to open its menu; with the keyboard, focus a tab and press the down arrow, and Escape closes the
menu. Clicking a tab opens its first page. A page is listed only where it exists on this machine, and administration
pages only for administrators; a link means that the page is discoverable, not that its operation is permitted or its
hardware is available, because permission checks still run on the owning route. An old address of a page that only
repeated a classic tab (for example `/rust/files` or `/rust/parameters`) opens the classic tab. Pages not in a menu
are reached from the pages that link to them, from **System overview**, and from **Find a feature**.

**Find a feature** submits a read-only search to `/rust/search`. It searches registry names, tooltips, native paths, API descriptions and command descriptions, and also guided-task titles and summaries. Administrative tasks do not appear in results for viewers. Select a result to open its real page or guided task. A direct `/rust/help/features` registry finder is also available.

## Web desktop

`/rust/desktop` shows the Panel as a desktop. The bar holds the application menu (**Alt+Space**), the open windows,
four workspaces, the overview and a way back to the classic Panel. A Panel page opens in a window without its header;
it is the same page with the same permissions. The desktop has windows of its own:

| Window | What it does |
| --- | --- |
| File manager | Two panes over the Files root: open, preview, rename, copy, move, upload, download. **Move to trash** moves into the folder `Trash` there; nothing is deleted. |
| Terminal | A shell of the Panel's computer, for an administrator signed in with a password. It starts with **Start**, one for each administrator; closing the window asks first and ends it. |
| Chat | The chats of the account, one of them with its other versions, and a message with its answer as it is written, formatted as on the chat page. An answer goes on while the window is minimized, and a notice tells when it is complete. Pictures, files, tools and settings are on the chat page. |
| Models | Every model file with size, type and folder, sorted and searched, and the downloads with speed and time left. It deletes nothing. |
| Instances | What runs, with Start, Stop and Restart. Stop and Restart ask first. |
| Updates | How the system stands, and a check when you ask for one. Approving and installing stay on the updates page. |
| Text editor | Opens and saves UTF-8 text files below the Files root. A file with Windows line ends opens read-only. |
| Log viewer | The engine's log and the launch log, followed live, with filters and export. |
| Task center | The Fit Lab's jobs; the running one can be cancelled. |
| Live monitor | Engines, memory and graphics cards as the Overview reads them. |
| Desktop settings | Theme, spacing, accent color, bar position, movement, and whether windows reopen. |

Layout, pins and settings are kept for each account on the Panel's computer. On a narrow screen the desktop is a
launcher with one window at a time. The classic Panel stays the start page.

### Layouts and remote screens

**Web desktop layouts** (`/rust/desktop/manage`) keeps window layouts and lets each person choose the keys of the
desktop.

**Remote screens** (`/rust/desktop/screens`, administrators) shows and controls the screen of another computer that
runs a VNC server, in a browser window of the web desktop. Only changed parts of the picture are sent, and a screen
without input for five minutes is closed. The same page opens the desktop of this computer itself, drawn without a
display or a graphics card. From a terminal: `lexi-ctl desktop screens`, `screen-save`, `screen-check` and
`screen-local`.

**Programs** on the same page is the list of programs in the menu of this computer's desktop. It is empty as installed.
Give each a name, its whole path and its arguments; a program that speaks Wayland and draws without the graphics card
opens in a window, on Linux. Such a program runs with all the rights of the Panel's account, so only an administrator who
signed in with name and password adds, changes, removes or starts one, and a Panel of the root account starts none. The
menu shows a new program when the desktop is opened again. From a terminal: `lexi-ctl desktop screens` lists them, and
`lexi-ctl --sign-in NAME desktop program-save` and `program-remove` change the list.

## Themes

The **Theme** list in the header changes the whole Panel at once, and the choice is kept:
Classic, Daylight, Datacenter, Hypervisor, High contrast, Phosphor, Wasteland, Rain, War Room, Neon, Starship and
Brass. Classic is the default. Every page uses the same colors, corners and type of the chosen theme.

## Layout: top tabs or side tree

Beside **Theme** in the header, **Layout** chooses how the Panel is arranged, and the choice is kept in the browser:

- **Top tabs** (the default): every tab in one bar across the top, and the instances as chips in the bar under it.
- **Side tree**: on a screen at least 1,100 pixels wide, this machine, its instances and the tools are a list on the
  left. Choosing an instance shows its own tabs and a heading with its state and its Start, Restart and Stop
  buttons; choosing the machine shows what runs on it. On a narrower screen the Panel uses the top tabs.

## Right-click menus

A right click offers what can be done with the thing under the pointer, with the same actions its buttons have:

- on an instance in the bar under the header: open it, open its chat, start, restart, stop, its parameters,
  statistics and logs, change its engine, rename, duplicate, change its devices, delete it;
- on a file or folder in **Files**: open, download, copy, cut, paste here, rename, copy its path, delete;
- on a table cell: copy the cell, its row or the whole table.

Links, text fields and selected text keep the browser's own menu.

## What the header says

The dot and the words beside the name describe the selected instance: running with its process number, or
stopped. When other instances are running while the selected one is stopped, the header says how many.

## Help topics and feature search

1. Open **Help** at `/rust/help` for offline topics and **All Panel areas**; Home opens at `/`.
2. Select an area for a short area Help page and its **Open area** link. The index includes Overview, Instances, Chat, Models, Fit, Benchmarks, Builds, Token pruning, Decisions, Training, Fabric, Files, Access, Appliance, Power, Diagnostics, Fleet, Virtual machines, Media, Agents, Platform support, Boot and system software, and inference APIs.
3. Enter a phrase in **Search features, settings and tasks** (`/rust/search`), or select **Find a feature** (`/rust/help/features`). Enter a name, description, page, API route or command and click **Search features**. This form only searches the local registry; it never changes a service.
4. Open a matching feature's page. If no match exists, use **All areas**: area pages can exist before detailed registry metadata is available.
5. For a multi-step operation, open **Help → Guided tasks** (`/rust/guides`). The Overview area keeps its own list of overview tasks at `/rust/overview/tasks`. The **Serve your first model** task is administrator-only; **Find any Panel feature** is available without administrator privileges.

The read-only feature catalog is `GET /api/ux/features`, with `features` and `areas` arrays. Each feature provides a stable id, tooltip, page, classic control selector if available, API routes, CLI commands where available, guided-task id, and wiki page. No new CLI flag is introduced by this area.

## Navigation, Help, and notification controls

| Control | What it does (tooltip text) | Page | API routes | Classic selector |
| --- | --- | --- | --- | --- |
| Help topics (`overview.help`) | Opens offline Help topics and the links to each Panel area. | `/rust/help` | — | — |
| Find a feature (`overview.find-feature`) | Searches registered features by name, description, page, route, or command; search never changes state. | `/rust/help/features` | `GET /api/ux/features` | — |
| Guided tasks (`overview.guide-list`) | Shows step-by-step tasks; privileged actions require an administrator and explicit confirmation. | `/rust/overview/tasks` | — | — |
| Notification channels (`overview.notification-channels`) | Creates, tests, and deletes alert delivery channels; testing may send a real message. | `/rust/notifications` | — | — |
| Notification policy (`overview.notification-policy`) | Adjusts delivery quiet hours and rate limits for configured alert channels. | `/rust/notifications` | — | — |
| Notification rules (`overview.notification-rules`) | Maps event kinds and severities to enabled delivery channels. | `/rust/notifications` | — | — |
| Overview navigation (`overview.nav-overview`) | Returns to the node summary and suggested next action. | `/rust/overview` | — | — |
| Chat navigation (`overview.nav-chat`) | Opens the conversation workspace; a healthy running instance is required. | `/rust/chat` | — | — |
| Models navigation (`overview.nav-models`) | Opens local model files, their status, and available model actions. | `/rust/models` | — | `#models` |
| Run navigation (`overview.nav-run`) | Opens runtime and engine controls for serving configured models. | `/rust/lexi-engine` | — | `#status` |
| Optimize navigation (`overview.nav-optimize`) | Opens the parameter tuning workflow and its recorded results. | `/rust/optimize` | — | — |
| Validate navigation (`overview.nav-validate`) | Opens evaluations and quality checks before deployment. | `/rust/evaluate` | — | — |
| Monitor navigation (`overview.nav-monitor`) | Opens live measurements, events, and performance history. | `/rust/metrics` | — | — |
| Fleet navigation (`overview.nav-fleet`) | Opens management of enrolled remote nodes and their operations. | `/rust/fleet` | — | `#fleet` |
| API navigation (`overview.nav-api`) | Opens advanced inference interfaces and route information. | `/rust/advanced/inference` | — | — |
| System navigation (`overview.nav-system`) | Opens system administration, access, network, storage, and updates. | `/rust/system` | — | — |
| Help navigation (`overview.nav-help`) | Opens offline Help, topic links, the feature finder, and guided tasks. | `/rust/help` | — | — |

A channel's token belongs to the server it was entered for. When you move a channel's address to another server and leave the
token field empty, the channel is saved without the old token and the page says so; enter the new server's token.

## Related guides

[Panel Overview](Panel-Overview), [Getting Started](Getting-Started), [Reference Guided Tasks](Reference-Guided-Tasks), [Reference Panel Features](Reference-Panel-Features), [Panel API](Panel-API).

## Live observations and offline fallback

**Status** displays a read-only live operational-state observation from `GET /api/status`; **Statistics**, **Metrics**, and power pages can show the latest available `GET /api/telemetry` sample. The observation updates only when the page is visible; a failed fetch is marked unavailable. Native page controls and a refresh-page link remain usable without JavaScript. Do not interpret missing sensor data as a zero reading or a qualified device.

| Control | What it does | Route |
| --- | --- | --- |
| Search features, settings and tasks | Finds local registry entries without changing server state | `/rust/search` |
| Refresh this page | Reloads the complete server-rendered snapshot | Current page |
| Open guided task | Opens a registered multi-step procedure after checking visibility | `/rust/guides` |
