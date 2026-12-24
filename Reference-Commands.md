# Commands of lexi-ctl

Every named command, from the program's own tables: 954 commands in 101 topics. [Panel command line](Panel-Command-Line) explains how to sign in, confirm a change and read the answer. `lexi-ctl TOPIC NAME --help` prints one command with every option and its range.

An option in square brackets may be left out. A command that changes something also needs the confirm flag shown with it. The last column is the Panel page that does the same work; `/rust/api-explorer` is the page where any route can be tried, and "none" is a request that programs send to each other.

## backup

Full Panel backups, portable settings files, export and import, restore and recovery

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `backup list` | List the verified full backups and their checksums | none | admin | `/rust/backup` |
| `backup status` | Show the backup state: backups, policy and the last run | none | admin | `/rust/backup` |
| `backup recovery` | Show whether a restore was interrupted and needs recovery | none | admin | `/rust/backup` |
| `backup download` | Save a full backup archive from the verified inventory | `--file` | admin | `/rust/api-explorer` |
| `backup export-download` | Save a passphrase export made by backup export | [`--file`] | admin | `/rust/backup` |
| `backup transfer-download` | Save the portable settings file (secrets left out) | none | admin | `/rust/backup` |
| `backup now` | Make a full backup labeled manual, now | `--confirm-now` | admin | `/rust/api-explorer` |
| `backup create` | Make a full backup with a label | [`--label`] `--confirm-create` | admin | `/rust/backup` |
| `backup cancel` | Ask a running restore to stop before it is published | `--confirm-cancel` | admin | `/rust/backup` |
| `backup policy` | Set the schedule of full backups and how many are kept | [`--enabled`] [`--every-hours`] [`--retention`] `--confirm-policy` | admin | `/rust/backup` |
| `backup preview` | Compare a full backup with the current files before a restore; accounts only with --sign-in | `--backup` `--confirm-preview` | admin | `/rust/backup` |
| `backup restore` | Restore a full backup exactly as its reviewed preview plan says; accounts only with --sign-in | `--backup` [`--dry-run`] [`--plan-sha256`] [`--offline`] `--confirm-restore` | admin | `/rust/backup` |
| `backup recover` | Repair an interrupted restore by its incident ID | `--incident` `--confirm-recover` | root | `/rust/backup` |
| `backup export` | Write a passphrase-sealed export of a full backup for another machine | `--backup` `--passphrase-file` `--confirm-export` | admin | `/rust/backup` |
| `backup import` | Import a passphrase-sealed export made on another machine | `--export-file` `--passphrase-file` `--confirm-import` | admin | `/rust/backup` |
| `backup transfer-preview` | Check a portable settings file and preview its changes; trust settings only with --sign-in | `--archive-file` `--sha256` `--confirm-transfer-preview` | admin | `/rust/backup` |
| `backup transfer-restore` | Apply a previewed portable settings file; trust settings only with --sign-in | `--archive-file` `--sha256` `--plan-sha256` `--confirm-transfer-restore` | admin | `/rust/backup` |
| `backup fleet-action` | Queue a signed settings restore to a fleet member | `--box-id` `--confirm-fleet-action` | admin | `/rust/backup` |

## builds

Engine builds: install, activate, delete, qualify, build from source, upstream releases

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `builds releases` | List the releases builds can be installed from | none | viewer | `/rust/api-explorer` |
| `builds source-job` | Show a source build job | [`--id`] | viewer | `/rust/builds` |
| `builds source-patches` | List the patches a source build can apply | none | viewer | `/rust/builds` |
| `builds source-toolchains` | List the toolchains found for source builds | none | viewer | `/rust/builds` |
| `builds upstream-releases` | List upstream llama.cpp releases | [`--refresh`] | viewer | `/rust/builds/releases` |
| `builds upstream-status` | Show an upstream install in progress | none | viewer | `/rust/builds` |
| `builds install` | Install an engine build | `--build` [`--body-url`] [`--flavour`] [`--runtime-url`] `--confirm-install` | admin | `/rust/api-explorer` |
| `builds activate` | Make an installed build the one a backend uses | `--backend` `--bindir` `--confirm-activate` | admin | `/rust/builds` |
| `builds delete` | Delete an installed build | `--bindir` `--confirm-delete` | admin | `/rust/builds` |
| `builds qualify` | Check a build gives the same answers as the reference | `--build` [`--parity-model`] | operator | `/rust/builds` |
| `builds source-plan` | Plan a build from source | [`--repo`] [`--ref`] [`--pr`] [`--patch`] [`--flavour`] [`--label`] | operator | `/rust/builds` |
| `builds source-start` | Start a planned build from source | [`--repo`] [`--ref`] [`--pr`] [`--patch`] [`--flavour`] [`--label`] `--confirm-source-start` | admin | `/rust/builds` |
| `builds source-cancel` | Stop a source build | [`--id`] `--confirm-source-cancel` | admin | `/rust/api-explorer` |
| `builds upstream-install` | Install an upstream llama.cpp release asset | `--tag` `--backend` `--asset` `--confirm-upstream-install` | admin | `/rust/builds/releases` |
| `builds upstream-activate` | Make an installed upstream build the one a backend uses | `--backend` `--bindir` `--confirm-upstream-activate` | admin | `/rust/builds` |
| `builds upstream-cancel` | Stop an upstream install | `--id` `--confirm-upstream-cancel` | admin | `/rust/builds` |

## chat

The Panel's chat: conversations, folders, shares, files, presets, prompts, knowledge, memory

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `chat list` | List your conversations | [`--q`] [`--tag`] [`--folder`] | viewer | `/rust/chat` |
| `chat show` | Show one conversation with its messages | `--id` | viewer | `/rust/api-explorer` |
| `chat engines` | List the instances and models chat can use | none | viewer | `/rust/chat` |
| `chat export` | Save a conversation as a file | `--id` [`--format`] | viewer | `/rust/chat` |
| `chat file` | Save a file attached to a conversation | `--id` | viewer | `/rust/api-explorer` |
| `chat folders` | List your chat folders | none | viewer | `/rust/chat` |
| `chat create` | Start a new conversation | [`--title`] [`--temporary`] `--confirm-create` | viewer | `/rust/chat` |
| `chat send` | Send a message in a conversation and wait for the answer | `--id` `--content` [`--parent`] [`--expected-leaf`] [`--models`] [`--params`] [`--regenerate-of`] [`--edit-of`] [`--continue-of`] [`--arena`] `--confirm-send` | viewer | `/rust/chat` |
| `chat stop` | Stop the answer being written in a conversation | `--id` `--confirm-stop` | viewer | `/rust/chat` |
| `chat title` | Ask the task model for a title for a conversation | `--id` `--confirm-title` | viewer | `/rust/api-explorer` |
| `chat update` | Change a conversation's settings (title, folder, tags, pinned, models ...) | `--id` [`--expected-leaf`] [`--title`] [`--folder`] [`--tags`] [`--pinned`] [`--archived`] [`--system`] [`--models`] [`--params`] [`--preset`] `--confirm-update` | viewer | `/rust/chat` |
| `chat branch` | Make a new conversation from a message of another | `--id` `--leaf` `--confirm-branch` | viewer | `/rust/chat` |
| `chat delete` | Delete a conversation | `--id` `--confirm-delete` | viewer | `/rust/chat` |
| `chat import` | Import conversations exported from the Panel or another chat program | `--data-file` `--confirm-import` | viewer | `/rust/chat` |
| `chat upload` | Attach a file for use in a conversation | `--name` [`--mime`] `--data` `--confirm-upload` | viewer | `/rust/chat` |
| `chat folder-create` | Make a chat folder | `--name` [`--parent`] `--confirm-folder-create` | viewer | `/rust/chat` |
| `chat folder-rename` | Rename or move a chat folder | `--id` `--name` [`--parent`] `--confirm-folder-rename` | viewer | `/rust/chat` |
| `chat folder-delete` | Delete a chat folder | `--id` `--confirm-folder-delete` | viewer | `/rust/chat` |
| `chat shares` | List the share links of a conversation | `--id` | viewer | `/rust/api-explorer` |
| `chat share` | Make a read-only share link for a conversation | `--id` `--confirm-share` | viewer | `/rust/chat` |
| `chat share-revoke` | Revoke a share link | `--body-token` `--confirm-share-revoke` | viewer | `/rust/chat` |
| `chat feedback` | Rate an answer, or set feedback options | `--body` `--confirm-feedback` | viewer | `/rust/api-explorer` |
| `chat leaderboard` | Show the models ranked by your ratings | [`--tag`] | viewer | `/rust/api-explorer` |
| `chat presets` | List the chat presets | none | viewer | `/rust/chat` |
| `chat presets-change` | Create, update or delete a chat preset | `--body` `--confirm-presets-change` | viewer | `/rust/chat/workspace` |
| `chat prompts` | List the saved prompts | none | viewer | `/rust/chat/workspace` |
| `chat prompts-change` | Create, update or delete a saved prompt | `--body` `--confirm-prompts-change` | viewer | `/rust/chat/workspace` |
| `chat knowledge` | List the knowledge collections | none | viewer | `/rust/api-explorer` |
| `chat knowledge-search` | Search a knowledge collection | `--collection` `--q` | viewer | `/rust/api-explorer` |
| `chat knowledge-change` | Create, change or delete a knowledge collection, or add files | `--body` `--confirm-knowledge-change` | viewer | `/rust/api-explorer` |
| `chat memories` | List what chat remembers about you | none | viewer | `/rust/api-explorer` |
| `chat memories-change` | Add, change, delete or switch off remembered facts | `--action` [`--id`] [`--fact`] [`--enabled`] `--confirm-memories-change` | viewer | `/rust/api-explorer` |
| `chat tools` | List the tools chat may call | none | viewer | `/rust/api-explorer` |
| `chat tools-review` | List tool calls waiting for approval | none | viewer | `/rust/api-explorer` |
| `chat tools-approve` | Approve or deny a waiting tool call | `--id` [`--message-id`] `--call-id` `--approve` `--confirm-tools-approve` | admin | `/rust/api-explorer` |
| `chat image` | Make a picture from a prompt | `--prompt` [`--inst`] [`--model`] [`--width`] [`--height`] [`--steps`] `--confirm-image` | viewer | `/rust/api-explorer` |
| `chat speak` | Turn text into speech | `--inst` `--model` `--voice` `--input` [`--format`] [`--speed`] `--confirm-speak` | viewer | `/rust/api-explorer` |
| `chat transcribe` | Turn speech into text | `--inst` `--model` `--data` [`--format`] [`--language`] `--confirm-transcribe` | viewer | `/rust/api-explorer` |
| `chat workspace` | List the shared workspace texts | none | viewer | `/rust/chat/workspace` |
| `chat workspace-change` | Create, update or delete a shared workspace text | `--body` `--confirm-workspace-change` | viewer | `/rust/chat/workspace` |
| `chat with-document` | Start a conversation about an attached document | [`--document-name`] [`--document-mime`] [`--title`] [`--system`] `--confirm-with-document` | viewer | `/rust/chat` |
| `chat my-settings` | Show your chat settings | none | viewer | `/rust/chat/preferences` |
| `chat my-settings-set` | Turn chat memory on or off for you | `--memory` `--confirm-my-settings-set` | viewer | `/rust/chat/preferences` |
| `chat settings` | Show the chat settings of the Panel | none | admin | `/rust/chat/admin` |
| `chat settings-set` | Change the chat settings of the Panel (not the search key) | `--body` `--confirm-settings-set` | admin | `/rust/chat/admin` |
| `chat search-key` | Set the web search key | `--web-search-key-file` `--confirm-search-key` | admin | `/rust/chat/admin` |
| `chat search-key-clear` | Remove the web search key | `--confirm-search-key-clear` | admin | `/rust/chat/admin` |
| `chat retention` | Remove conversations past the retention limit (a report only, unless --dry-run false) | [`--dry-run`] [`--confirm`] `--confirm-retention` | admin | `/rust/chat/retention` |

## decisions

Typed decisions: profiles, create, validate, prepare, activate, export, the D3 learner

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `decisions list` | List the decision profiles and their state | none | viewer | `/rust/decisions` |
| `decisions profiles` | List the decision profile templates | none | viewer | `/rust/api-explorer` |
| `decisions d3-status` | Show the D3 learner of an instance | [`--instance`] | viewer | `/rust/inference/d3` |
| `decisions activate` | Activate a decision profile on an instance ({"id","instance",...}) | `--body` `--confirm-activate` | admin | `/rust/decisions` |
| `decisions adaptive` | Set adaptive decisions for a profile ({"id","instance",...}) | `--body` `--confirm-adaptive` | admin | `/rust/decisions` |
| `decisions apply` | Apply a decision profile ({"id","instance",...}) | `--body` `--confirm-apply` | admin | `/rust/api-explorer` |
| `decisions capabilities` | Check what a decision request needs from an instance ({"id","instance",...}) | `--body` `--confirm-capabilities` | viewer | `/rust/decisions` |
| `decisions create` | Create a decision profile ({"id","instance",...}) | `--body` `--confirm-create` | admin | `/rust/decisions` |
| `decisions deactivate` | Deactivate a decision profile ({"id","instance",...}) | `--body` `--confirm-deactivate` | admin | `/rust/decisions` |
| `decisions delete` | Delete a decision profile ({"id","instance",...}) | `--body` `--confirm-delete` | admin | `/rust/decisions` |
| `decisions export` | Export a decision profile ({"id","instance",...}) | `--body` `--confirm-export` | admin | `/rust/decisions` |
| `decisions fit` | Fit a decision profile to an instance ({"id","instance",...}) | `--body` `--confirm-fit` | admin | `/rust/decisions` |
| `decisions fleet` | Show a profile across the fleet ({"id","instance",...}) | `--body` `--confirm-fleet` | admin | `/rust/api-explorer` |
| `decisions fleet-send` | Send a decision profile to fleet members ({"id","instance",...}) | `--body` `--confirm-fleet-send` | admin | `/rust/api-explorer` |
| `decisions import` | Import a decision profile ({"id","instance",...}) | `--body` `--confirm-import` | admin | `/rust/decisions` |
| `decisions prepare` | Prepare a decision profile for activation ({"id","instance",...}) | `--body` `--confirm-prepare` | admin | `/rust/decisions` |
| `decisions proposal` | Propose a decision profile change ({"id","instance",...}) | `--body` `--confirm-proposal` | admin | `/rust/decisions` |
| `decisions validate` | Validate a decision profile ({"id","instance",...}) | `--body` `--confirm-validate` | admin | `/rust/decisions` |
| `decisions verify` | Verify an activated decision profile ({"id","instance",...}) | `--body` `--confirm-verify` | admin | `/rust/api-explorer` |
| `decisions d3-evaluate` | Evaluate the D3 learner | `--body` `--confirm-d3-evaluate` | admin | `/rust/inference/d3` |
| `decisions d3-infer` | Ask the D3 learner for a decision | `--body` `--confirm-d3-infer` | admin | `/rust/inference/d3` |
| `decisions d3-revoke` | Revoke a D3 selection | `--body` `--confirm-d3-revoke` | admin | `/rust/inference/d3` |
| `decisions d3-select` | Select a D3 model | `--body` `--confirm-d3-select` | admin | `/rust/inference/d3` |
| `decisions d3-train` | Train the D3 learner | `--body` `--confirm-d3-train` | admin | `/rust/inference/d3` |

## decision-mode

Decision mode: calibrate a model for choices, yes/no, routing and scores; quality gates

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `decision-mode capabilities` | Show what decision mode supports | none | viewer | `/rust/decisions/service` |
| `decision-mode calibrations` | List the calibration profiles | none | viewer | `/rust/decisions/service` |
| `decision-mode calibration` | Show a calibration profile | [`--id`] | viewer | `/rust/decisions/service` |
| `decision-mode compatibility` | Check whether a model file suits decision mode | [`--path`] | viewer | `/rust/decisions/service` |
| `decision-mode quality-gate` | Show a quality gate result | [`--id`] | viewer | `/rust/decisions/service` |
| `decision-mode validation` | Show a validation result | [`--id`] | viewer | `/rust/decisions/service` |
| `decision-mode calibrate` | Calibrate a model on labeled examples | `--body` `--confirm-calibrate` | admin | `/rust/decisions/service` |
| `decision-mode choice` | Pick one of several options | `--body` `--confirm-choice` | admin | `/rust/decisions/service` |
| `decision-mode compare` | Compare calibrated and uncalibrated answers | `--body` `--confirm-compare` | admin | `/rust/decisions/service` |
| `decision-mode route` | Route a request by a calibrated decision | `--body` `--confirm-route` | admin | `/rust/decisions/service` |
| `decision-mode score` | Score options with calibrated probabilities | `--body` `--confirm-score` | admin | `/rust/decisions/service` |
| `decision-mode yes-no` | Answer yes or no with a calibrated probability | `--body` `--confirm-yes-no` | admin | `/rust/decisions/service` |
| `decision-mode quality-gate-run` | Run a quality gate on a calibration profile | `--body` `--confirm-quality-gate-run` | admin | `/rust/decisions/service` |

## dlm

The DLM strategy layer: policy, strategies proposed, approved, activated; canvas and catalog

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `dlm status` | Show the DLM layer state | none | admin | `/rust/dlm` |
| `dlm catalog` | List the DLM catalog | none | admin | `/rust/api-explorer` |
| `dlm presets` | List the DLM presets | none | admin | `/rust/dlm` |
| `dlm space` | Show the DLM optimizer search space | none | admin | `/rust/api-explorer` |
| `dlm canvas` | Show a run on the DLM canvas | [`--run`] | admin | `/rust/api-explorer` |
| `dlm canvas-live` | Show the live DLM canvas of an instance | [`--instance`] | admin | `/rust/dlm` |
| `dlm policy` | Show an instance's DLM policy | [`--instance`] | admin | `/rust/api-explorer` |
| `dlm strategy` | Show an instance's DLM strategy | [`--instance`] | admin | `/rust/dlm` |
| `dlm activation` | Show a strategy activation in progress | [`--instance`] | admin | `/rust/decisions/strategies` |
| `dlm receipts` | List an instance's strategy receipts | [`--instance`] | admin | `/rust/decisions/strategies` |
| `dlm policy-set` | Set an instance's DLM policy | `--instance` `--policy` `--confirm-policy-set` | admin | `/rust/dlm` |
| `dlm propose` | Propose a strategy for an instance | `--instance` `--strategy` [`--comparison`] `--confirm-propose` | admin | `/rust/decisions/strategies` |
| `dlm approve` | Approve a proposed strategy | `--instance` [`--model-sha256`] `--confirm-approve` | admin | `/rust/decisions/strategies` |
| `dlm activate` | Activate an approved strategy | `--instance` `--confirm-activate` | admin | `/rust/decisions/strategies` |
| `dlm deactivate` | Deactivate the strategy of an instance | `--instance` `--confirm-deactivate` | admin | `/rust/decisions/strategies` |
| `dlm activation-cancel` | Cancel a strategy activation in progress | `--body` `--confirm-activation-cancel` | admin | `/rust/decisions/strategies` |
| `dlm review-cancel` | Cancel a strategy review | `--body` `--confirm-review-cancel` | admin | `/rust/decisions/strategies` |
| `dlm bench-compare` | Compare strategies by measurement | `--body` `--confirm-bench-compare` | admin | `/rust/dlm` |
| `dlm feasibility` | Check whether a DLM job fits this machine | `--job` `--confirm-feasibility` | admin | `/rust/decisions/strategies` |

## quantforge

Quant Forge: inventory, plan, allocate, execute, validate; GSQ runs with receipts

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `quantforge capabilities` | Show what Quant Forge supports | none | viewer | `/rust/api-explorer` |
| `quantforge gsq-capabilities` | Show what GSQ runs support | none | viewer | `/rust/api-explorer` |
| `quantforge gsq-runs` | List the GSQ runs | none | viewer | `/rust/api-explorer` |
| `quantforge gsq-job` | Show a GSQ job | [`--id`] | viewer | `/rust/api-explorer` |
| `quantforge gsq-receipt` | Show a GSQ run's receipt | [`--run-id`] | viewer | `/rust/api-explorer` |
| `quantforge gsq-spec` | Show a GSQ run's specification | [`--run-id`] | viewer | `/rust/api-explorer` |
| `quantforge inventory` | List a source model's tensors for planning | `--source` | admin | `/rust/api-explorer` |
| `quantforge manifest` | Write a quantization manifest | [`--request`] `--manifest` `--confirm-manifest` | admin | `/rust/api-explorer` |
| `quantforge plan` | Plan a quantization | `--request` [`--body-output`] | admin | `/rust/api-explorer` |
| `quantforge execute` | Run a planned quantization | `--request` [`--body-output`] `--confirm-execute` | admin | `/rust/api-explorer` |
| `quantforge allocate` | Allocate bits per tensor under a budget | `--body` | admin | `/rust/api-explorer` |
| `quantforge quality-gate` | Check a quantized model against its quality gate | `--body` `--confirm-quality-gate` | admin | `/rust/api-explorer` |
| `quantforge imatrix` | Measure tensor sensitivity with an importance matrix | `--body` `--confirm-imatrix` | admin | `/rust/api-explorer` |
| `quantforge validate` | Validate a quantized model | `--body` `--confirm-validate` | admin | `/rust/api-explorer` |
| `quantforge gsq-plan` | Plan a GSQ run | `--body` `--confirm-gsq-plan` | admin | `/rust/api-explorer` |
| `quantforge gsq-prototype` | Run a small GSQ prototype | `--body` `--confirm-gsq-prototype` | admin | `/rust/api-explorer` |
| `quantforge gsq-start` | Start a GSQ run | `--body` `--confirm-gsq-start` | admin | `/rust/api-explorer` |
| `quantforge gsq-resume` | Resume a GSQ run | `--body` `--confirm-gsq-resume` | admin | `/rust/api-explorer` |
| `quantforge gsq-cancel` | Cancel a GSQ run | `--body` `--confirm-gsq-cancel` | admin | `/rust/api-explorer` |

## engines

Engine builds: install, activate, delete, update policy, flag catalogs, capability checks

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `engines capabilities` | Show what the instance's engine supports, feature by feature | [`--inst`] | viewer | `/rust/builds` |
| `engines sampling` | Show which sampling settings the instance's engine honors | [`--inst`] | viewer | `/rust/builds` |
| `engines catalog` | Show the flag catalog captured from each engine build | [`--summary`] [`--status`] | viewer | `/rust/builds` |
| `engines catalog-diff` | Show flags added or removed since each build's last capture | none | viewer | `/rust/builds` |
| `engines catalog-check` | Check an instance's saved settings against its build's flags | [`--inst`] | viewer | `/rust/builds` |
| `engines releases` | List the published, checksum-verified releases of an engine | `--engine` | viewer | `/rust/api-explorer` |
| `engines spec-result` | Show an endpoint behavior check's result | [`--id`] | viewer | `/rust/api-explorer` |
| `engines spec-check` | Check endpoints for request, streaming and response behavior | [`--inst`] `--endpoints` `--confirm-spec-check` | operator | `/rust/api-explorer` |
| `engines vllm-status` | Show the vLLM runtimes installed and the instance's selection | [`--inst`] | viewer | `/rust/builds-and-engines/media` |
| `engines install` | Install an engine release | `--engine` [`--tag`] [`--flavour`] `--confirm-install` | admin | `/rust/builds-and-engines/media` |
| `engines activate` | Make an installed build the active one for its flavour | `--engine` `--flavour` `--bindir` `--confirm-activate` | admin | `/rust/builds` |
| `engines delete` | Delete an installed engine build | `--engine` `--bindir` `--confirm-delete` | admin | `/rust/builds` |
| `engines check` | Look for a new release of an engine now | `--engine` `--confirm-check` | admin | `/rust/builds` |
| `engines policy` | Set an engine's update policy | `--engine` [`--enabled`] [`--at`] [`--flavours`] [`--mode`] [`--keep`] `--confirm-policy` | admin | `/rust/builds` |
| `engines onnx-status` | Show the ONNX runtime an instance would use | [`--inst`] | viewer | `/rust/api-explorer` |

## llama

llama.cpp builds: release, install from source or prebuilt, activate, roll back, model sets

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `llama release` | Show the llama.cpp release this Panel is qualified with | none | viewer | `/rust/api-explorer` |
| `llama builds` | List the installed llama.cpp builds | none | viewer | `/rust/engines/llama` |
| `llama selection` | Show which llama.cpp build each backend uses | none | viewer | `/rust/engines/llama` |
| `llama install-status` | Show the progress of a source install | [`--backend`] | viewer | `/rust/engines/llama` |
| `llama install` | Install the qualified llama.cpp release, from source or prebuilt | `--backend` [`--mode`] [`--release`] [`--activate`] `--confirm-install` | admin | `/rust/engines/llama` |
| `llama install-cancel` | Stop a running source install | `--backend` `--confirm-install-cancel` | admin | `/rust/api-explorer` |
| `llama activate` | Make an installed llama.cpp build the one a backend uses | `--backend` `--bindir` `--confirm-activate` | admin | `/rust/engines/llama` |
| `llama rollback` | Go back to the build a backend used before | `--backend` `--confirm-rollback` | admin | `/rust/engines/llama` |
| `llama model-set` | Show the saved model set of a llama.cpp router instance | `--inst` | viewer | `/rust/api-explorer` |
| `llama model-set-save` | Save the model set a llama.cpp router instance serves | `--inst` `--model-set` `--confirm-model-set-save` | admin | `/rust/api-explorer` |
| `llama api-capabilities` | List the server API features of the qualified release | none | viewer | `/rust/api-explorer` |
| `llama api-models` | List the local models the server API sees | [`--upstream`] | viewer | `/rust/api-explorer` |
| `llama admission` | Check whether a request would be admitted, without running it | `--path` `--request` [`--snapshot`] [`--prompt-tokens`] `--confirm-admission` | admin | `/rust/api` |
| `llama fit-plan` | Plan how a model fits on given hardware | `--model` [`--hardware`] `--confirm-fit-plan` | admin | `/rust/api-explorer` |

## router

Models of a llama.cpp router instance: list, load, unload

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `router models` | List the models a router instance knows and their load state | `--inst` | viewer | `/rust/api-explorer` |
| `router load` | Load a model in a router instance | `--inst` `--model` `--confirm-load` | admin | `/rust/api-explorer` |
| `router unload` | Unload a model from a router instance | `--inst` `--model` `--confirm-unload` | admin | `/rust/api-explorer` |

## fit

Fit a model to this machine: source, solve, plan, build, convert, importance matrix, recipes, verify

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `fit status` | Show Fit's jobs, sources and built files | none | viewer | `/rust/fit/lab` |
| `fit tools` | Show the quantizer tools Fit can use | none | viewer | `/rust/fit/lab` |
| `fit tools-set` | Set the folder of the quantizer tools | [`--inst`] `--bindir` `--confirm-tools-set` | admin | `/rust/api-explorer` |
| `fit target` | Show the memory target Fit plans for | [`--instance`] | viewer | `/rust/fit/lab` |
| `fit job` | Show a Fit job | [`--inst`] `--id` | viewer | `/rust/fit/lab` |
| `fit plan` | Show a solved plan | [`--inst`] `--id` | viewer | `/rust/fit/lab` |
| `fit recipes` | List the saved recipes | none | viewer | `/rust/fit/lab/recipes` |
| `fit recipe` | Show a recipe, or export it | [`--inst`] `--id` [`--export`] | viewer | `/rust/fit/lab/recipes` |
| `fit source` | Fetch the full-precision source of a model, from the hub or a local path | [`--inst`] [`--repo`] [`--revision`] [`--path`] [`--name`] [`--tool`] [`--instance`] `--confirm-source` | admin | `/rust/api-explorer` |
| `fit solve` | Choose per-component formats that fit the instance's memory with the goals given | [`--inst`] `--source` [`--instance`] [`--ctx`] [`--keep-free-mib`] [`--base`] [`--components`] [`--goals`] [`--imatrix`] [`--tool`] `--confirm-solve` | admin | `/rust/fit/lab` |
| `fit check` | Check a plan before it is built | `--plan` `--confirm-check` | admin | `/rust/fit/lab` |
| `fit build` | Build the file a plan describes | [`--inst`] `--plan` [`--name`] [`--threads`] [`--overwrite`] [`--imatrix`] [`--tool`] [`--instance`] `--confirm-build` | admin | `/rust/fit/lab` |
| `fit convert` | Convert or requantize one file to a type | [`--inst`] `--input` `--type` [`--name`] [`--kind`] [`--rules`] [`--imatrix`] [`--threads`] [`--tool`] [`--instance`] `--confirm-convert` | admin | `/rust/api-explorer` |
| `fit imatrix` | Build an importance matrix from calibration text | [`--inst`] `--source` [`--reference`] [`--threads`] [`--tokens`] [`--calibration-files`] [`--tool`] [`--instance`] `--confirm-imatrix` | admin | `/rust/fit/lab` |
| `fit imatrix-import` | Import an importance matrix file for a source | `--path` `--source` [`--name`] `--confirm-imatrix-import` | admin | `/rust/fit/lab` |
| `fit bench` | Measure built files' speed at several context depths | [`--inst`] `--source` [`--types`] [`--depths`] [`--reps`] [`--keep-files`] [`--tool`] [`--instance`] `--confirm-bench` | admin | `/rust/api-explorer` |
| `fit profile` | Measure a model's per-tensor sensitivity for later plans | [`--inst`] `--model` [`--name`] [`--tool`] [`--instance`] `--confirm-profile` | admin | `/rust/fit/lab/quality` |
| `fit verify` | Measure built models with the optimizer's tasks before one is chosen | [`--inst`] `--models` [`--budget`] [`--goal`] [`--curve-depths`] [`--force`] [`--tool`] [`--instance`] `--confirm-verify` | admin | `/rust/fit/lab/quality` |
| `fit cancel` | Stop the running Fit job | `--confirm-cancel` | admin | `/rust/fit/lab` |
| `fit delete` | Delete a file Fit built | `--path` `--confirm-delete` | admin | `/rust/api-explorer` |
| `fit updates` | Look for new quantizer tool releases now | `--confirm-updates` | admin | `/rust/api-explorer` |
| `fit explain` | Explain how an existing GGUF was quantized, as a recipe | `--model` [`--source`] [`--ftype`] [`--name`] `--confirm-explain` | admin | `/rust/fit/lab` |
| `fit recipe-check` | Check a recipe against a source before it is built | [`--recipe`] [`--id`] `--source` [`--ftype`] [`--imatrix`] `--confirm-recipe-check` | admin | `/rust/fit/lab/recipes` |
| `fit recipe-build` | Build a file from a recipe | [`--recipe`] [`--id`] `--source` [`--ftype`] [`--imatrix`] [`--allow-no-imatrix`] [`--name`] [`--threads`] `--confirm-recipe-build` | admin | `/rust/fit/lab/recipes` |
| `fit recipe-import` | Import a recipe | `--recipe` `--confirm-recipe-import` | admin | `/rust/fit/lab/recipes` |
| `fit recipe-import-layout` | Make a recipe from a published GGUF's tensor layout | `--body-url` [`--name`] `--confirm-recipe-import-layout` | admin | `/rust/fit/lab/recipes` |
| `fit recipe-delete` | Delete a saved recipe | `--id` `--confirm-recipe-delete` | admin | `/rust/fit/lab/recipes` |

## fleet

The fleet of Panels: members, actions, drains, policy, link checks, campaigns, model sync

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `fleet status` | Show this Panel's fleet role and its members | none | viewer | `/rust/fleet` |
| `fleet links` | Show the measured links between fleet members | none | viewer | `/rust/fleet/links` |
| `fleet owner-state` | Show this Panel's fleet ownership evidence | none | viewer | `/rust/api-explorer` |
| `fleet owner-live` | Show the live-qualified fleet ownership evidence | none | viewer | `/rust/fleet/owner-state` |
| `fleet campaign` | Show the update campaign's progress | none | viewer | `/rust/fleet/campaign` |
| `fleet campaign-history` | Show a member's campaign history | `--box-id` [`--offset`] [`--limit`] | viewer | `/rust/fleet/campaign/history` |
| `fleet campaign-evidence` | Show a member's native update evidence | `--box-id` | viewer | `/rust/api-explorer` |
| `fleet campaign-tick` | Move the update campaign one step on now | `--confirm-campaign-tick` | admin | `/rust/fleet/campaign` |
| `fleet settings` | Set this Panel's fleet role, name and primary | [`--inst`] [`--role`] [`--name`] [`--primary-url`] [`--code`] [`--failover-watch`] [`--standby`] `--confirm-settings` | admin | `/rust/fleet` |
| `fleet policy` | Set which actions this member accepts from the primary | [`--inst`] [`--allow`] [`--instances`] `--confirm-policy` | admin | `/rust/fleet` |
| `fleet action` | Send an action to a fleet member (primary only) | [`--inst`] `--box-id` `--action` [`--args`] [`--recipient-box-id`] `--confirm-action` | admin | `/rust/fleet` |
| `fleet action-cancel` | Cancel a queued fleet action | [`--inst`] `--box-id` `--id` `--confirm-action-cancel` | admin | `/rust/fleet` |
| `fleet drain` | Drain a member (no new work) or end its drain | [`--inst`] `--box-id` [`--on`] `--confirm-drain` | admin | `/rust/fleet` |
| `fleet send-now` | Send this member's report to the primary now | [`--inst`] `--confirm-send-now` | operator | `/rust/fleet` |
| `fleet link-probe` | Measure the link to a member (latency and throughput) | `--box-id` `--host` [`--port`] [`--attempts`] [`--bytes`] [`--timeout-ms`] `--confirm-link-probe` | admin | `/rust/fleet/links` |
| `fleet sync-status` | Show the model sync jobs | none | viewer | none |
| `fleet sync-start` | Start copying models to fleet members | `--spec` `--confirm-sync-start` | admin | none |
| `fleet sync-resume` | Resume a stopped model sync job | `--job-id` `--confirm-sync-resume` | admin | none |
| `fleet sync-cancel` | Stop a model sync job | `--job-id` `--confirm-sync-cancel` | admin | none |

## health

Live state: devices, sensors, metrics, events, alerts, diagnostics, throughput

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `health devices` | List the compute devices and which the instance uses | [`--inst`] | viewer | `/rust/api-explorer` |
| `health gpus` | Show GPU power, temperature, memory and activity | [`--inst`] [`--which`] | viewer | `/rust/power-hardware` |
| `health hardware` | Show the sampled CPU and temperature readings | none | viewer | `/rust/power-hardware` |
| `health telemetry` | Show the latest telemetry sample | none | viewer | `/rust/power-hardware` |
| `health alerts` | List the current alerts | none | viewer | `/rust/api-explorer` |
| `health alert-ack` | Acknowledge an alert | `--id` `--confirm-alert-ack` | admin | `/rust/api-explorer` |
| `health metrics` | Show the recorded telemetry summary | none | viewer | `/rust/diagnostics` |
| `health events` | Search the recorded events | [`--since-ms`] [`--until-ms`] [`--limit`] [`--instance`] [`--kind`] | viewer | `/rust/diagnostics` |
| `health monitor` | Show the live monitor of every instance | [`--cancel`] | viewer | `/rust/api-explorer` |
| `health monitor-history` | Show one monitor target's recent samples | `--id` [`--minutes`] | viewer | `/rust/api-explorer` |
| `health release-checks` | List the checks made before a release, with the command and the last recorded result of each | none | viewer | `/rust/diagnostics/health` |
| `health diagnostics` | Run the instance's checks and show recent samples | [`--inst`] | viewer | `/rust/diagnostics` |
| `health stats` | Show the instance's request and token counters | [`--inst`] | viewer | `/rust/statistics` |
| `health speed-curve` | Show observed throughput by context length | [`--inst`] [`--backend`] | viewer | `/rust/statistics` |
| `health disk` | Show free space and the space used by models, builds and backups | none | viewer | `/rust/api-explorer` |
| `health first-run` | Show the first-run checklist state | [`--inst`] | viewer | `/rust/overview` |
| `health hermes` | Show the instance's agent connection settings | [`--inst`] | viewer | `/rust/api-explorer` |
| `health boot-self-test` | Show the last boot self-test of a LexiOS machine | none | viewer | `/rust/diagnostics` |
| `health live-diagnostics` | Run the LexiOS live diagnostics suite | none | viewer | `/rust/diagnostics` |

## panel

The Panel itself: version, languages, the node it runs on, its route list

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `panel version` | Show the Panel's version and build | none | viewer | `/rust/api-explorer` |
| `panel languages` | List the Panel's languages | none | viewer | `/rust/api-explorer` |
| `panel localization` | Show the localization state of the Panel's pages | none | viewer | `/rust/api-explorer` |
| `panel node` | Show the machine the Panel runs on | none | viewer | `/rust/api-explorer` |
| `panel openapi` | Print the Panel's route list as an OpenAPI document | none | viewer | none |

## inference

Inference planning: capabilities, the fabric of workers, schedules and transforms

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `inference capabilities` | Show what the inference planner supports | none | viewer | `/rust/bench/guides` |
| `inference probe` | Read a model file's header for planning | `--path` | viewer | `/rust/bench/planning` |
| `inference fabric-capabilities` | Show what the inference fabric can plan and run | none | viewer | `/rust/fabric` |
| `inference fabric-state` | Show the fabric's workers, caches and recent decisions | none | admin | `/rust/fabric/guides` |
| `inference fabric-admit` | Check whether the fabric would admit a request | `--body` | admin | `/rust/fabric` |
| `inference fabric-autoscale` | Recommend scaling from observed load | `--body` `--confirm-fabric-autoscale` | admin | `/rust/fabric` |
| `inference fabric-bottleneck` | Attribute slowness from telemetry to its cause | `--body` | admin | `/rust/fabric` |
| `inference fabric-act-plan` | Plan placement from measured activations | `--body` | admin | `/rust/fabric` |
| `inference fabric-cache-upsert` | Record which prompt prefixes a worker holds | `--body` `--confirm-fabric-cache-upsert` | admin | `/rust/fabric` |
| `inference fabric-cache-remove` | Forget a worker's cached prefixes | `--body` `--confirm-fabric-cache-remove` | admin | `/rust/fabric` |
| `inference fabric-capacity` | Choose a model variant that fits the capacity | `--body` | admin | `/rust/fabric` |
| `inference fabric-deploy-plan` | Plan replicas of a model across nodes and GPUs | `--body` | admin | `/rust/fabric` |
| `inference fabric-dispatch` | Dispatch a request to a worker | `--body` `--confirm-fabric-dispatch` | admin | `/rust/fabric` |
| `inference fabric-distill` | Plan distillation stages | `--body` | admin | `/rust/fabric` |
| `inference fabric-offload` | Choose what to offload from GPU memory | `--body` | admin | `/rust/fabric` |
| `inference fabric-pd-rank` | Rank prefill and decode worker pairs | `--body` `--confirm-fabric-pd-rank` | admin | `/rust/fabric` |
| `inference fabric-schedule` | Schedule a request onto the best worker | `--body` `--confirm-fabric-schedule` | admin | `/rust/fabric` |
| `inference fabric-sparsify` | Plan a sparsity transform | `--body` | admin | `/rust/fabric` |
| `inference fabric-telemetry` | Aggregate worker telemetry | `--body` | admin | `/rust/fabric` |
| `inference fabric-trace` | Trace a request through the fabric | `--body` | admin | `/rust/fabric` |
| `inference fabric-candidates` | List transform candidates for a model | `--body` | admin | `/rust/fabric` |
| `inference fabric-rank` | Rank measured transform results | `--body` | admin | `/rust/fabric` |
| `inference worker-register` | Register a worker with the fabric | `--body` `--confirm-worker-register` | admin | `/rust/fabric` |
| `inference worker-heartbeat` | Renew a worker's registration | `--body` `--confirm-worker-heartbeat` | admin | `/rust/fabric` |
| `inference worker-remove` | Remove a worker from the fabric | `--body` `--confirm-worker-remove` | admin | `/rust/fabric` |
| `inference tune-gguf` | Tune launch settings for a GGUF | `--body` `--confirm-tune-gguf` | admin | `/rust/bench/planning` |

## multinode

Serve one model across two machines: plan, probe the link, start, stop

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `multinode status` | Show the two-machine serving state | none | viewer | `/rust/api-explorer` |
| `multinode plan` | Plan a layer split across two machines from given sizes | [`--local-vram-mib`] [`--local-free-mib`] [`--local-usable-mib`] [`--remote-vram-mib`] [`--remote-free-mib`] [`--remote-usable-mib`] [`--weights-mib`] [`--layers`] [`--kv-mib`] [`--shared-mib`] [`--mbps`] [`--latency-ms`] | viewer | `/rust/api-explorer` |
| `multinode plan-for` | Plan a layer split for a fleet member | [`--box-id`] [`--local-vram-mib`] [`--local-free-mib`] [`--local-usable-mib`] [`--remote-vram-mib`] [`--remote-free-mib`] [`--remote-usable-mib`] [`--weights-mib`] [`--layers`] [`--kv-mib`] [`--shared-mib`] [`--mbps`] [`--latency-ms`] `--confirm-plan-for` | admin | `/rust/api-explorer` |
| `multinode probe` | Measure the link to a fleet member | `--box-id` `--host` [`--port`] [`--bytes`] `--confirm-probe` | admin | `/rust/api-explorer` |
| `multinode start` | Start serving a model across this machine and a fleet member | `--box-id` `--remote-ip` `--primary-ip` `--model-id` [`--device`] [`--mbps`] [`--latency-ms`] `--confirm-start` | admin | `/rust/api-explorer` |
| `multinode stop` | Stop two-machine serving and restore the settings | `--confirm-stop` | admin | `/rust/api-explorer` |

## openjev

OpenJEV: decisions, launch plans, comparisons and observations with receipts

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `openjev capabilities` | Show what OpenJEV supports | none | viewer | `/rust/api-explorer` |
| `openjev receipts` | List OpenJEV receipts | none | viewer | `/rust/api-explorer` |
| `openjev decide` | Ask OpenJEV for a decision | `--body` `--confirm-decide` | viewer | `/rust/api-explorer` |
| `openjev launch-plan` | Make a launch plan through OpenJEV | `--body` | admin | `/rust/api-explorer` |
| `openjev compare` | Compare two candidates through OpenJEV | `--body` `--confirm-compare` | admin | `/rust/inference/openjev-compare` |
| `openjev observe` | Record an observation for OpenJEV | `--body` `--confirm-observe` | admin | `/rust/api-explorer` |

## instance

Inference instances: list, create, change, delete, clear a failed start

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `instance list` | List the instances with their devices, live state and creation defaults | none | viewer | `/rust/instances/workflows` |
| `instance servers` | List the running inference servers, local and remote | none | viewer | `/rust/api-explorer` |
| `instance create` | Create an instance on chosen devices | [`--id`] [`--name`] [`--engine`] [`--model`] [`--backend`] [`--devices`] [`--device`] [`--port`] [`--host`] [`--copy-from`] [`--selection`] [`--launch-recommendation`] [`--preview`] `--confirm-create` | admin | `/rust/instances/workflows` |
| `instance update` | Change an instance's name, engine, devices or autostart | `--id` [`--name`] [`--engine`] [`--devices`] [`--device`] [`--autostart`] `--confirm-update` | admin | `/rust/instances/workflows` |
| `instance delete` | Delete an instance (main cannot be deleted) | `--id` `--confirm-id` `--confirm-delete` | admin | `/rust/api-explorer` |
| `instance reset-failed` | Clear the failed-start lockout of an instance | [`--inst`] `--confirm-reset-failed` | operator | `/rust/api-explorer` |

## restarts

Managed restarts of an instance: hold traffic, drain, verify, and their history

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `restarts list` | Show restart settings, the last 30 days in summary and the recent history | [`--inst`] [`--instance`] | viewer | `/rust/api-explorer` |
| `restarts export` | Save the restart history as CSV | [`--inst`] [`--instance`] [`--days`] | viewer | `/rust/api-explorer` |
| `restarts report` | Show one restart's outcome and rollback evidence | [`--inst`] [`--instance`] `--id` | viewer | `/rust/instances/workflows` |
| `restarts settings` | Set how managed restarts hold, drain and verify | [`--inst`] [`--instance`] [`--kv-handoff`] [`--live-missing`] [`--canary`] [`--hold-s`] [`--drain-s`] `--confirm-settings` | admin | `/rust/instances/workflows` |
| `restarts start` | Start a managed restart: hold, drain, restart, verify | [`--inst`] [`--instance`] [`--reason`] [`--kv-handoff`] [`--live-missing`] `--confirm-start` | operator | `/rust/instances/workflows` |

## library

Model library: inventory, checksums, verified provenance, imports from disks, archive

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `library inventory` | List the models with hashes, duplicates, references and archive eligibility | none | viewer | `/rust/library` |
| `library view` | The inventory as the Library page shows it | none | viewer | `/rust/library` |
| `library cleanup` | List unreferenced models that could move to the archive | none | viewer | `/rust/library` |
| `library security` | Show whether only models with verified provenance are shown | none | viewer | `/rust/models/verification` |
| `library security-set` | Show only models with verified provenance, or all models | `--verified-only` `--confirm-security-set` | admin | `/rust/models/verification` |
| `library hash-jobs` | List the checksum jobs, or show one | [`--id`] | viewer | `/rust/library` |
| `library hash-start` | Start a throttled job that computes missing SHA-256 values | [`--path`] `--confirm-hash-start` | admin | `/rust/library` |
| `library hash-cancel` | Stop a checksum job | `--id` `--confirm-hash-cancel` | admin | `/rust/api-explorer` |
| `library integrity` | Re-hash one model in full before it is loaded | `--path` `--confirm-integrity` | admin | `/rust/models/verification` |
| `library admit` | Record a model as verified after its size and SHA-256 are checked on disk | `--path` `--sha256` `--size-bytes` [`--source`] `--confirm-admit` | admin | `/rust/models/verification` |
| `library import` | Copy a GGUF from a mounted disk into the models folder | `--source-path` [`--name`] [`--sha256`] [`--size-bytes`] `--confirm-import` | admin | `/rust/models/offline-import` |
| `library import-status` | Show an import's copied bytes, state and checksum | `--id` `--confirm-import-status` | admin | `/rust/models/offline-import` |
| `library archive` | Move an unreferenced model into models/archive (nothing is deleted) | `--path` `--confirm-name` `--confirm-archive` | admin | `/rust/library` |

## gguf

GGUF files: the file doctor, and metadata edits written to a new file

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `gguf doctor` | Check a GGUF file against an engine build (it is not loaded or selected) | [`--inst`] [`--path`] [`--model`] [`--build`] [`--instance`] [`--probe`] [`--draft`] `--confirm-doctor` | operator | `/rust/api-explorer` |
| `gguf edit-plan` | Plan metadata edits to a GGUF; nothing is written | [`--path`] [`--model`] [`--set`] [`--delete`] [`--template-file`] [`--mtp`] [`--mtp-from`] [`--out`] | operator | `/rust/api-explorer` |
| `gguf edit-start` | Write the planned edits to a new GGUF (the original stays as it is) | [`--path`] [`--model`] [`--set`] [`--delete`] [`--template-file`] [`--mtp`] [`--mtp-from`] [`--out`] `--confirm-edit-start` | admin | `/rust/api-explorer` |
| `gguf edit-job` | Show an edit job | `--id` | viewer | `/rust/api-explorer` |
| `gguf edit-cancel` | Stop an edit job (the original file is not touched) | `--id` `--confirm-edit-cancel` | admin | `/rust/api-explorer` |

## bench

Benchmark records beyond the program's own bench commands: calibration, real traffic, delete

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `bench calibration` | Show false-win tests and run-to-run uncertainty of an instance | [`--inst`] [`--instance`] | viewer | `/rust/api-explorer` |
| `bench traffic` | Show request variation observed in real traffic | [`--inst`] [`--instance`] [`--days`] | viewer | `/rust/statistics` |
| `bench delete` | Delete a finished benchmark record and its snapshot folder | [`--inst`] [`--instance`] `--id` `--confirm-delete` | admin | `/rust/api-explorer` |

## compare

Paired comparisons of live endpoints on the same tasks

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `compare endpoints` | List the live endpoints that can be compared | none | viewer | `/rust/bench/compare` |
| `compare result` | Show a comparison's result | [`--id`] | viewer | `/rust/bench/compare` |
| `compare start` | Compare endpoints on the same tasks with repeats and uncertainty | `--endpoints` [`--tasks`] [`--repeats`] [`--profile`] [`--max-tokens`] [`--temperature`] [`--constraints`] `--confirm-start` | operator | `/rust/bench/compare` |
| `compare stop` | Stop a comparison (recorded partial evidence is kept) | [`--id`] `--confirm-stop` | operator | `/rust/bench/compare` |

## curve

Decode speed measured at chosen context depths

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `curve status` | Show the depth-curve job and its results | [`--inst`] | viewer | `/rust/bench/lab` |
| `curve start` | Measure decode speed at several context depths (needs an idle running instance) | [`--inst`] [`--depths`] [`--reps`] [`--n-predict`] `--confirm-start` | operator | `/rust/bench/depth` |
| `curve stop` | Stop the depth curve at a safe point (partial results are marked) | `--confirm-stop` | operator | `/rust/bench/depth` |

## evals

Quality evaluations: perplexity or task results against a baseline

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `evals capabilities` | Show which evaluations this Panel can run | none | viewer | `/rust/bench/evals` |
| `evals history` | List past evaluations | [`--limit`] | viewer | `/rust/fit/lab/quality` |
| `evals run` | Start an evaluation (kind perplexity, tasks or thinking) | `--body` `--confirm-run` | admin | `/rust/fit/lab/quality` |

## optimize

The launch-settings optimizer: runs, trials, apply or roll back, answer-check validation

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `optimize status` | Show the optimizer's progress, overall or for one instance | [`--inst`] | viewer | `/rust/optimize` |
| `optimize runs` | List the optimizer runs | none | viewer | `/rust/optimize` |
| `optimize run` | Show one run's trials | [`--inst`] `--id` | viewer | `/rust/api-explorer` |
| `optimize suite` | Show the tasks and weights the optimizer measures with | none | viewer | `/rust/api-explorer` |
| `optimize start` | Start an optimizer run on an instance (needs it idle and running) | [`--inst`] [`--body`] `--confirm-start` | operator | `/rust/optimize` |
| `optimize stop` | Stop the optimizer and restore the saved settings | `--confirm-stop` | operator | `/rust/optimize` |
| `optimize apply` | Save a measured candidate's settings (a restart may be needed) | [`--inst`] `--run` `--candidate` [`--target`] [`--name`] `--confirm-apply` | admin | `/rust/optimize` |
| `optimize rollback` | Restore the settings from before a run | [`--inst`] `--run` `--confirm-rollback` | admin | `/rust/optimize` |
| `optimize validation` | Show the answer-check or soak validation run | none | viewer | `/rust/api-explorer` |
| `optimize validate` | Run the recorded answer checks, then a timed soak, on an instance | [`--inst`] [`--duration-seconds`] [`--interval-seconds`] [`--minimum-score-bps`] `--confirm-validate` | admin | `/rust/api-explorer` |
| `optimize validate-stop` | Stop the validation run (completed checks are kept) | `--confirm-validate-stop` | admin | `/rust/api-explorer` |

## qualify

Qualification evidence records: list, show, compare, export, import, delete

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `qualify list` | List the evidence records made here and imported | none | viewer | `/rust/diagnostics` |
| `qualify show` | Show one evidence record | [`--inst`] `--id` | viewer | `/rust/api-explorer` |
| `qualify compare` | Compare two evidence records | [`--inst`] `--a` `--b` | viewer | `/rust/api-explorer` |
| `qualify export` | Save an evidence record as a file | `--id` | viewer | `/rust/api-explorer` |
| `qualify import` | Import an evidence record made on another machine | `--record` `--confirm-import` | admin | `/rust/api-explorer` |
| `qualify delete` | Delete an evidence record (this cannot be undone) | `--id` `--confirm-delete` | admin | `/rust/api-explorer` |

## audio

Audio models (audio.cpp): catalog, install, models, run, voices, outputs

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `audio catalog` | List the audio packages that can be installed | none | viewer | `/rust/api-explorer` |
| `audio models` | List the installed audio models | none | viewer | `/rust/api-explorer` |
| `audio outputs` | List the audio files made | none | viewer | `/rust/api-explorer` |
| `audio voices` | List a model's voices | `--model` | viewer | `/rust/api-explorer` |
| `audio job` | Show an audio job | `--id` | viewer | `/rust/api-explorer` |
| `audio file` | Save an audio file | `--file` [`--dl`] | viewer | `/rust/api-explorer` |
| `audio install` | Install an audio package | `--package` `--confirm-install` | admin | `/rust/api-explorer` |
| `audio uninstall` | Remove an audio package | `--package` `--confirm-uninstall` | admin | `/rust/api-explorer` |
| `audio models-set` | Choose which audio models are kept | `--models` `--confirm-models-set` | admin | `/rust/lexi-engine/audio` |
| `audio sizes` | Show the download sizes of a model family | `--family` `--confirm-sizes` | admin | `/rust/api-explorer` |
| `audio run` | Run an audio job (speech, transcription) | `--body` `--confirm-run` | admin | `/rust/lexi-engine/audio` |
| `audio unload` | Unload the audio models from memory | `--body` `--confirm-unload` | admin | `/rust/lexi-engine/audio` |

## sd

Image generation (stable-diffusion.cpp): generate, jobs, gallery, presets, model downloads

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `sd gallery` | List the images made | none | viewer | `/rust/lexi-engine/images` |
| `sd presets` | List the image presets | none | viewer | `/rust/api-explorer` |
| `sd job` | Show an image job | [`--inst`] `--id` | viewer | `/rust/api-explorer` |
| `sd image` | Save an image | `--file` | viewer | `/rust/api-explorer` |
| `sd preset-apply` | Apply an image preset | `--name` `--confirm-preset-apply` | admin | `/rust/api-explorer` |
| `sd download` | Download an image model | `--name` [`--optional`] `--confirm-download` | admin | `/rust/api-explorer` |
| `sd generate` | Make an image | `--body` `--confirm-generate` | admin | `/rust/lexi-engine/images` |
| `sd cancel` | Stop the image job | `--body` `--confirm-cancel` | admin | `/rust/lexi-engine/images` |

## media

Lexi Engine media and image jobs: submit, status, result, cancel; audio chat and speech

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `media images-submit` | Submit an image job to Lexi Engine | `--body` `--confirm-images-submit` | admin | `/rust/api-explorer` |
| `media images-status` | Show a Lexi Engine image job | `--body` `--confirm-images-status` | admin | `/rust/api-explorer` |
| `media images-result` | Get a Lexi Engine image job's result | `--body` `--confirm-images-result` | admin | `/rust/api-explorer` |
| `media images-cancel` | Cancel a Lexi Engine image job | `--body` `--confirm-images-cancel` | admin | `/rust/api-explorer` |
| `media images-models` | List the image models of a Lexi Engine instance | `--body` `--confirm-images-models` | admin | `/rust/api-explorer` |
| `media capabilities` | Show the media a Lexi Engine instance handles | `--body` `--confirm-capabilities` | admin | `/rust/api-explorer` |
| `media submit` | Submit a media job to Lexi Engine | `--body` `--confirm-submit` | admin | `/rust/api-explorer` |
| `media status` | Show a Lexi Engine media job | `--body` `--confirm-status` | admin | `/rust/api-explorer` |
| `media result` | Get a Lexi Engine media job's result | `--body` `--confirm-result` | admin | `/rust/api-explorer` |
| `media cancel` | Cancel a Lexi Engine media job | `--body` `--confirm-cancel` | admin | `/rust/api-explorer` |
| `media audio-chat` | Send spoken input to an audio chat model | [`--inst`] `--body` `--confirm-audio-chat` | admin | `/rust/api-explorer` |
| `media speech` | Make speech with an audio model | [`--inst`] `--body` `--confirm-speech` | admin | `/rust/api-explorer` |
| `media voice-turn` | Ask the model one recorded question aloud and get its spoken answer | [`--inst`] `--body` `--confirm-voice-turn` | viewer | `/rust/api-explorer` |
| `media transcribe` | Transcribe audio with an audio model | [`--inst`] `--body` `--confirm-transcribe` | admin | `/rust/api-explorer` |
| `media ux-models` | List the media models of an instance | `--inst` | viewer | `/rust/lexi-engine/images` |
| `media ux-submit` | Submit a media job from the Media page | `--body` `--confirm-ux-submit` | admin | `/rust/lexi-engine/images` |
| `media ux-status` | Show a Media page job | `--instance` `--id` `--confirm-ux-status` | admin | `/rust/lexi-engine/images` |
| `media ux-cancel` | Cancel a Media page job | `--instance` `--id` `--confirm-ux-cancel` | admin | `/rust/lexi-engine/images` |

## remake

Measured quantization: make a model smaller on your own text and score it against the original

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `remake builds` | List the measured quantization builds with their stages, sizes and scores | none | admin | `/rust/fit/remake` |
| `remake start` | Start or carry on a measured quantization as a Fit job (the Measured quantization page) | [`--gguf`] [`--text`] [`--out`] [`--bits`] [`--name`] [`--work`] [`--methods`] [`--table`] [`--score`] [`--hours`] [`--job`] `--confirm-start` | admin | `/rust/fit/remake` |

## checkpoint

Import a safetensors checkpoint (Qwen4 and others) into one GGUF file, or check one

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `checkpoint runs` | List the recent checkpoint imports with the end of their output (the Checkpoint import page) | none | admin | `/rust/fit/import` |
| `checkpoint start` | Turn a safetensors checkpoint into one GGUF file, or check one, as a Fit job | [`--action`] `--source` `--gguf` [`--contract`] [`--options`] `--confirm-start` | admin | `/rust/fit/import` |

## tools

The engine's offline tools for measuring, converting and preparing models, run as Fit jobs

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `tools runs` | List the offline tools and their recent runs (the Offline tools page) | none | admin | `/rust/fit/tools` |
| `tools start` | Run one of the engine's offline tools as a Fit job | `--tool` [`--arguments`] `--confirm-start` | admin | `/rust/fit/tools` |

## kernels

The engine's exact matrix kernels, timed on the card beside the serving ones; not used for serving

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `kernels results` | List the compute kernel measurements (the Compute kernels page) | none | admin | `/rust/nx-compute` |
| `kernels start` | Measure the engine's exact matrix kernels on the card as a Fit job (stop the engine first) | `--action` [`--type`] [`--rows`] [`--cols`] [`--context`] [`--tokens`] [`--seconds`] [`--backend`] [`--seeds`] [`--optimize`] [`--device`] `--confirm-start` | admin | `/rust/nx-compute` |

## loom

Loom packages and native Radeon code through the engine's quantizer, run as Fit jobs

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `loom jobs` | List the Loom jobs and the Fit job running now (the Loom page) | none | admin | `/rust/fit/loom` |
| `loom start` | Start a Loom command of lexi-engine-quantize as a Fit job (the Loom page) | `--action` [`--dir`] [`--against`] [`--gguf`] [`--out`] [`--irpa`] [`--programs`] [`--target`] `--confirm-start` | admin | `/rust/fit/loom` |

## shaders

The engine's compute shaders: what is current, stale or missing; compile or validate

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `shaders status` | Which compiled engine shaders are current, stale or missing (the Shaders page) | none | admin | `/rust/agent/lexi-agent/shaders` |
| `shaders list` | Every engine shader variant with its sources and defines (the Shaders page) | none | admin | `/rust/agent/lexi-agent/shaders` |
| `shaders run` | Compile or validate the engine's shaders as a Fit job (the Shaders page) | `--what` `--which` [`--crate`] [`--names`] [`--jobs`] [`--glslc`] `--confirm-run` | admin | `/rust/agent/lexi-agent/shaders` |

## agents

Agents: change ledger and rules, agent permissions and status, the gateway, MCP tools

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `agents changes` | List agent changes, or show one | [`--change-id`] [`--cursor`] | admin | `/rust/agents/agentic` |
| `agents ledger` | Show the agent change ledger | [`--change-id`] [`--cursor`] | admin | `/rust/agents/agentic/ledger` |
| `agents rules` | Show the agent change rules | none | admin | `/rust/agents/agentic/rules` |
| `agents tunables` | List what agents may tune | none | admin | `/rust/agents/agentic/tunables` |
| `agents change-stop` | Stop an agent change | `--change-id` `--confirm-change-stop` | admin | `/rust/agents/agentic` |
| `agents return` | Return control from agents to people | `--confirm-return` | admin | `/rust/agents/agentic` |
| `agents provenance-ack` | Acknowledge the provenance of a revision | `--revision` `--confirm-provenance-ack` | viewer | `/rust/agents/agentic/provenance` |
| `agents permissions` | Show what agents may do | none | viewer | `/rust/agents` |
| `agents operator-switch` | Turn a LexiAgent operator part on or off for new sessions (the LexiAgent page's Operator switch) | `--part` `--to` `--confirm-operator-switch` | admin | `/rust/agent/lexi-agent` |
| `agents agent-connection` | Show the LexiAgent model connection: route, engine address, pin, key file and its check | none | admin | `/rust/agent/lexi-agent` |
| `agents agent-connection-set` | Save the LexiAgent model connection in config.json for new sessions | [`--route`] [`--endpoint`] [`--pin`] [`--key-file`] `--confirm-agent-connection-set` | admin | `/rust/agent/lexi-agent` |
| `agents agent-secret-filter` | Show the LexiAgent secret filter settings: the mode and how many refused calls end a session | none | admin | `/rust/agent/lexi-agent` |
| `agents agent-secret-filter-set` | Save the LexiAgent secret filter settings in config.json for new sessions | [`--mode`] [`--refusals`] `--confirm-agent-secret-filter-set` | admin | `/rust/agent/lexi-agent` |
| `agents agent-status-line` | Show what the top row of the LexiAgent screen says after the mode, with an example | none | admin | `/rust/agent/lexi-agent` |
| `agents agent-status-line-set` | Save the text of the LexiAgent screen's top row in config.json for new sessions | [`--line`] `--confirm-agent-status-line-set` | admin | `/rust/agent/lexi-agent` |
| `agents agent-parts` | Show every optional part of LexiAgent with its state and how it is switched | none | admin | `/rust/agent/lexi-agent` |
| `agents agent-part-set` | Turn one optional part of LexiAgent on or off | `--part` `--to` `--confirm-agent-part-set` | admin | `/rust/agent/lexi-agent` |
| `agents agent-board` | Show the LexiAgent board part: its state, the allow-list and the GPIO chips found | [`--live`] | admin | `/rust/agent/lexi-agent` |
| `agents agent-board-switch` | Turn the LexiAgent board part on or off for new sessions | `--to` `--confirm-agent-board-switch` | admin | `/rust/agent/lexi-agent` |
| `agents agent-board-allow` | Change the LexiAgent board allow-list (board.json), checked by the board interface's own reader | `--op` `--kind` [`--index`] [`--item`] [`--items`] [`--access`] [`--limit`] `--confirm-agent-board-allow` | admin | `/rust/agent/lexi-agent` |
| `agents agent-plugins` | List LexiAgent's installed plug-ins with every part, what it starts and whether it is on | none | admin | `/rust/agent/lexi-agent/plugins` |
| `agents agent-plugin-look` | List the parts and the digest of a plug-in folder without installing it | `--folder` [`--listed`] `--confirm-agent-plugin-look` | admin | `/rust/agent/lexi-agent/plugins` |
| `agents agent-plugin-store` | Create the private plug-in store of the Panel's account (plugin-store must be on) | `--confirm-agent-plugin-store` | admin | `/rust/agent/lexi-agent/plugins` |
| `agents agent-plugin-install` | Install or update a plug-in you looked at, with every part off; needs --sign-in | `--op` `--folder` [`--listed`] `--digest` [`--accept`] `--confirm-agent-plugin-install` | admin | `/rust/agent/lexi-agent/plugins` |
| `agents agent-plugin-part` | Turn one part of an installed plug-in on or off for new sessions; on needs --sign-in | `--op` `--name` `--digest` `--part` `--confirm-agent-plugin-part` | admin | `/rust/agent/lexi-agent/plugins` |
| `agents agent-plugin-remove` | Remove an installed plug-in from the store | `--name` `--digest` `--confirm-agent-plugin-remove` | admin | `/rust/agent/lexi-agent/plugins` |
| `agents agent-rules` | List LexiAgent's permission rules and the checks no rule changes | none | admin | `/rust/agent/lexi-agent/rules` |
| `agents agent-rules-explain` | Say what a session would decide about one call and which hooks fit it; the call is not run | `--kind` `--subject` [`--mode`] [`--folder`] `--confirm-agent-rules-explain` | admin | `/rust/agent/lexi-agent/rules` |
| `agents agent-runs` | Show the last LexiAgent bench or red team run started from the Panel | none | admin | `/rust/agent/lexi-agent` |
| `agents agent-bench` | Start lexi-agent bench against the configured model; the result is per-task PASS, FAIL or NOT-RUN | [`--tasks`] `--confirm-agent-bench` | admin | `/rust/agent/lexi-agent` |
| `agents agent-redteam` | Start lexi-agent redteam; the result is the held and broken counts and the list | `--confirm-agent-redteam` | admin | `/rust/agent/lexi-agent` |
| `agents agent-measure` | Compare one agent with several at once on small tasks with known answers | [`--count`] [`--agents`] `--confirm-agent-measure` | admin | `/rust/agent/lexi-agent` |
| `agents agent-chain` | Run a prompt chain on the configured model, without tools; agents agent-runs shows its answer | `--file` [`--text`] `--confirm-agent-chain` | admin | `/rust/agent/lexi-agent` |
| `agents agent-chain-check` | Name everything wrong with a prompt chain file; the model is not asked | `--file` `--confirm-agent-chain-check` | admin | `/rust/agent/lexi-agent` |
| `agents agent-skill-inspect` | Inspect a packed skill archive with lexi-agent skill inspect; nothing is written | `--archive` `--confirm-agent-skill-inspect` | admin | `/rust/agent/lexi-agent` |
| `agents agent-skill-install` | Install a packed skill with lexi-agent skill install (never over an existing skill) | `--archive` `--confirm-agent-skill-install` | admin | `/rust/agent/lexi-agent` |
| `agents permissions-set` | Set what agents may do | `--body` `--confirm-permissions-set` | admin | `/rust/agents/connect` |
| `agents status` | Show the agent's state | none | viewer | `/rust/agents` |
| `agents gateway` | Show the API gateway's state | none | viewer | `/rust/builds-and-engines/quota` |
| `agents gateway-connect` | Show how a client connects to the gateway | none | viewer | `/rust/api` |
| `agents gateway-quota` | Set a user's gateway quota | `--body` `--confirm-gateway-quota` | admin | none |
| `agents mcp-tools` | List the MCP tools the Panel offers | none | viewer | none |
| `agents mcp-call` | Call an MCP tool | `--name` [`--arguments`] `--confirm-mcp-call` | viewer | none |

## swarm

Agent swarms: runs, their agents and answers, start several agents, stop a run or one agent

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `swarm list` | Show the swarm runs of the Panel account, newest first, with the state of each agent | none | admin | `/rust/agent/lexi-agent/swarm` |
| `swarm show` | Show one swarm run with what each agent answered, or why it has no answer | `--run` [`--agent`] | admin | `/rust/agent/lexi-agent/swarm` |
| `swarm start` | Start several LexiAgent agents at once on one engine, as a session of the Panel account | `--tasks` `--folder` [`--agents`] [`--mode`] [`--model`] `--confirm-start` | admin | `/rust/agent/lexi-agent/swarm` |
| `swarm stop` | Stop a swarm run, or one agent of it; a run whose session is gone is closed | `--run` [`--agent`] `--confirm-stop` | admin | `/rust/agent/lexi-agent/swarm` |

## pairing

LexiAgent devices paired with this Panel: state, pairing code, revoke, pad volume

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `pairing state` | Show whether devices can pair, what is missing, and the paired device | none | admin | `/rust/agent/pairing` |
| `pairing start` | Show a code to type on the device (sign in with --sign-in, not a token) | `--name` `--confirm-start` | admin | `/rust/agent/pairing` |
| `pairing cancel` | Cancel the open pairing code | `--confirm-cancel` | admin | `/rust/agent/pairing` |
| `pairing revoke` | Revoke a paired device; it can no longer connect | `--pair` `--confirm-revoke` | admin | `/rust/agent/pairing` |
| `pairing forget` | Remove a revoked device from the list | `--pair` `--confirm-forget` | admin | `/rust/agent/pairing` |
| `pairing pad-install` | Install the pad volume shared with one device; both volumes must be fresh (sign in as root) | `--device` `--volume-path` `--confirm-pad-install` | root | `/rust/agent/pairing` |
| `pairing release-import` | Take in a signed LexiAgent release for paired devices (sign in as root) | `--platform` `--description-path` `--program-path` `--confirm-release-import` | root | `/rust/agent/pairing` |

## files

Files under the Panel's folders: list, usage, download, zip, rename, new folder, paste, delete

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `files list` | List the Panel's folders | none | admin | `/rust/files` |
| `files usage` | Show disk use under a folder | [`--scope`] [`--path`] [`--refresh`] [`--max-entries`] [`--max-depth`] [`--max-ms`] | admin | `/rust/files` |
| `files download` | Save a file | `--path` | admin | `/rust/files` |
| `files zip` | Save a folder as a zip file | `--path` | admin | `/rust/files` |
| `files mkdir` | Make a folder | `--path` `--name` `--confirm-mkdir` | admin | `/rust/files` |
| `files rename` | Rename a file or folder | `--path` `--name` `--confirm-rename` | admin | `/rust/files` |
| `files paste` | Copy or move files to a folder | `--op` `--paths` `--dest` `--confirm-paste` | admin | `/rust/files` |
| `files delete` | Delete files or folders | `--paths` `--confirm-delete` | admin | `/rust/files` |

## notify

Notifications: channels, rules, policy, a test message, the log

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `notify settings` | Show the notification channels, rules and policy | none | viewer | `/rust/api-explorer` |
| `notify log` | Show the notifications sent | none | viewer | `/rust/api-explorer` |
| `notify channel` | Create or change a notification channel | `--id` `--label` `--kind` `--enabled` [`--email-to`] [`--endpoint`] [`--body-token-file`] `--confirm-channel` | admin | `/rust/api-explorer` |
| `notify channel-delete` | Delete a notification channel | `--id` `--confirm-channel-delete` | admin | `/rust/api-explorer` |
| `notify rule` | Create or change a notification rule | `--id` `--event-kind` `--min-severity` `--enabled` [`--channel-ids`] `--confirm-rule` | admin | `/rust/api-explorer` |
| `notify rule-delete` | Delete a notification rule | `--id` `--confirm-rule-delete` | admin | `/rust/api-explorer` |
| `notify policy` | Set the rate limit, de-duplication and quiet hours | `--rate-limit-per-minute` `--dedupe-seconds` [`--quiet-start`] [`--quiet-end`] `--confirm-policy` | admin | `/rust/api-explorer` |
| `notify test` | Send a test message on a channel | `--channel-id` `--confirm-test` | admin | `/rust/api-explorer` |

## workload

Workload tuning: observed traffic, experiments, proposals, rollback, settings

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `workload show` | Show the observed workload and the tuning proposals | [`--days`] | viewer | `/rust/api-explorer` |
| `workload experiment` | Start a workload tuning experiment | [`--inst`] [`--kind`] `--confirm-experiment` | operator | `/rust/workload` |
| `workload apply` | Apply a tuning proposal | [`--inst`] `--id` [`--restart`] `--confirm-apply` | operator | `/rust/workload` |
| `workload dismiss` | Dismiss a tuning proposal | [`--inst`] `--id` `--confirm-dismiss` | operator | `/rust/workload` |
| `workload rollback` | Undo an applied tuning proposal | [`--inst`] `--id` [`--restart`] `--confirm-rollback` | admin | `/rust/workload` |
| `workload stop` | Stop the running experiment | [`--inst`] `--confirm-stop` | operator | `/rust/api-explorer` |
| `workload settings` | Set workload tuning settings | [`--inst`] `--body` `--confirm-settings` | admin | `/rust/workload` |

## maintenance

Maintenance windows: list, save, delete, history

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `maintenance status` | Show the maintenance state | none | admin | `/rust/api-explorer` |
| `maintenance windows` | List the maintenance windows | none | admin | `/rust/maintenance` |
| `maintenance history` | Show past maintenance runs | [`--limit`] | admin | `/rust/api-explorer` |
| `maintenance save` | Create or change a maintenance window | `--body` `--confirm-save` | admin | `/rust/maintenance` |
| `maintenance delete` | Delete a maintenance window | `--id` `--confirm-delete` | admin | `/rust/maintenance` |

## encryption

Encryption: algorithms in force, negotiated TLS links, self-test

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `encryption status` | Show which algorithms are in force and which files are signed twice | none | viewer | `/rust/system/encryption` |
| `encryption links` | Show what each TLS link of this Panel negotiated | none | admin | `/rust/system/encryption` |
| `encryption self-test` | Run every encryption algorithm once and show the result | none | viewer | `/rust/system/encryption` |

## kernel

The LexiKernel: status, release gates, next boot

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `kernel status` | Show the running kernel's state | none | viewer | `/rust/lexios/kernel` |
| `kernel build-tools` | List the build and check programs: installed or not, version, command line | none | viewer | `/rust/kernel` |
| `kernel hardware` | Show the devices LexiKernel found when it started | none | viewer | `/rust/kernel` |
| `kernel parity` | Compare the saved kernel benchmarks of Linux and LexiKernel | none | viewer | `/rust/kernel` |
| `kernel switches` | List the boot switches of LexiKernel, their values and what each does | none | viewer | `/rust/kernel` |
| `kernel release-gates` | Show the kernel's release gates | none | viewer | `/rust/lexios/kernel` |
| `kernel next-boot` | Show what the next boot will start | none | viewer | `/rust/kernel` |
| `kernel next-boot-choose` | Choose the boot menu's default kernel; its switches stay (kernel next-boot-set changes them) | `--kernel` `--generation` `--nonce` `--confirm-next-boot-choose` | admin | `/rust/kernel` |
| `kernel next-boot-set` | Set the boot menu's default kernel; kernel next-boot shows the choices, generation and nonce | `--body` `--confirm-next-boot-set` | admin | `/rust/kernel` |

## release

Release evidence: qualification, integration, page symmetry, evidence reuse

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `release qualification` | Show the release qualification record | none | viewer | `/rust/api-explorer` |
| `release integration` | Show the release integration record | none | viewer | `/rust/api-explorer` |
| `release gui-symmetry` | Show whether every page has its command and route | none | viewer | `/rust/api-explorer` |
| `release evidence-reuse` | Show which evidence a release reuses | none | viewer | `/rust/api-explorer` |

## webui

The chat web UI front end: status, defaults, flags, reverse proxy snippet

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `webui status` | Show the chat web UI's state for an instance | [`--inst`] [`--gate`] | viewer | `/rust/api-explorer` |
| `webui defaults` | Save the web UI defaults | `--body` `--confirm-defaults` | admin | `/rust/api-explorer` |
| `webui flags` | Set the web UI's flags | `--body` `--confirm-flags` | admin | `/rust/api-explorer` |
| `webui caddy-snippet` | Make a reverse proxy snippet for the web UI | `--body` `--confirm-caddy-snippet` | admin | `/rust/api-explorer` |

## distro

Distribution state: install, security, security qualification

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `distro install` | Show how this system was installed | none | viewer | `/rust/access/qualification` |
| `distro security` | Show the system's security state | none | viewer | `/rust/access/qualification` |
| `distro qualification` | Show the security qualification record | none | viewer | `/rust/access/qualification` |

## macos

macOS hosts: platform, engines, install, memory, network, telemetry

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `macos platform` | Show the Mac's platform details | none | viewer | `/rust/macos` |
| `macos engines` | List the engines available on the Mac | none | viewer | `/rust/macos/engines` |
| `macos install` | Show the Mac install state | none | viewer | `/rust/macos/install` |
| `macos telemetry` | Show the Mac's sensors | none | viewer | `/rust/macos/telemetry` |
| `macos memory` | Show the GPU memory limit of the Mac | none | viewer | `/rust/macos/memory` |
| `macos memory-set` | Set the GPU memory limit of the Mac | `--action` [`--limit-mb`] [`--persistent`] `--confirm-memory-set` | admin | `/rust/macos/memory` |
| `macos network` | Show the Mac's network sharing state | [`--bonjour`] | viewer | `/rust/macos/network` |
| `macos network-set` | Share or mount model folders between Macs | `--action` [`--role`] [`--mountpoint`] `--confirm-network-set` | admin | `/rust/macos/network` |

## models

Model files: media models, folders searched, downloads, deletion

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `models media` | List the media models (image, audio) in a folder | [`--folder`] | viewer | `/rust/models` |
| `models locations` | Show the folders searched for models and how many each holds | none | viewer | `/rust/api-explorer` |
| `models locations-set` | Set the extra folders searched for models | `--folders` `--confirm-locations-set` | admin | `/rust/api-explorer` |
| `models delete` | Delete one model file that no instance uses | `--path` `--confirm-file` `--confirm-delete` | admin | `/rust/api-explorer` |
| `models downloads` | Show the downloads in progress and their verification | none | viewer | `/rust/downloads` |
| `models download` | Download one model file by URL, checked against its checksum | `--body-url` [`--name`] [`--sha256`] [`--size-bytes`] [`--all-parts`] [`--accept-gated`] `--confirm-download` | admin | `/rust/downloads` |
| `models download-repo` | Download the files of a hub repository | `--repo` [`--revision`] [`--file-filter`] [`--accept-gated`] `--confirm-download-repo` | admin | `/rust/downloads` |
| `models download-cancel` | Stop a download (a verified partial can be resumed) | `--id` [`--discard`] `--confirm-download-cancel` | admin | `/rust/downloads` |

## hub

Hugging Face hub: search, list a repository's files, pull, publish with a preview

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `hub search` | Search the hub for GGUF models | `--query` [`--limit`] `--confirm-search` | admin | `/rust/api-explorer` |
| `hub files` | List the model and projector files of a repository | `--repo` [`--revision`] `--confirm-files` | admin | `/rust/api-explorer` |
| `hub pull` | Download chosen GGUF and projector files of a repository | `--repo` [`--revision`] `--files` [`--accept-gated`] `--confirm-pull` | admin | `/rust/api-explorer` |
| `hub publish-preview` | Preview a model card and the file hashes before an upload | `--repo-id` `--files` `--qualification-ids` [`--private`] `--confirm-publish-preview` | admin | `/rust/api-explorer` |
| `hub publish` | Upload the previewed files with the Panel's hub token | `--repo-id` `--files` `--qualification-ids` [`--private`] `--preview-sha256` `--confirm-publish` | admin | `/rust/api-explorer` |

## camelid

Camelid instances: model catalog, local models, pull, a test chat

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `camelid catalog` | List the models Camelid can pull | [`--refresh`] | viewer | `/rust/api-explorer` |
| `camelid local` | List the models in a Camelid instance's folder | [`--inst`] | viewer | `/rust/api-explorer` |
| `camelid pull` | Pull a model into Camelid's folder | [`--inst`] `--id` `--confirm-pull` | admin | `/rust/api-explorer` |
| `camelid chat` | Send one test message to a Camelid instance | [`--inst`] [`--text`] [`--messages`] [`--max-tokens`] [`--temperature`] `--confirm-chat` | admin | `/rust/api-explorer` |

## network

Host networking: inventory, profiles applied with automatic revert, link tuning trials

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `network interfaces` | List the network interfaces | none | viewer | `/rust/api-explorer` |
| `network routes` | List the routing table | none | viewer | `/rust/api-explorer` |
| `network resolver` | Show the name resolver settings | none | viewer | `/rust/api-explorer` |
| `network sysctls` | Show the network kernel settings | none | viewer | `/rust/api-explorer` |
| `network peers` | List the peers this machine talks to | none | viewer | `/rust/api-explorer` |
| `network locality` | Show which peers are on the same link | none | viewer | `/rust/api-explorer` |
| `network profile-save` | Save a network profile | `--profile` `--confirm-profile-save` | admin | `/rust/api-explorer` |
| `network profile-delete` | Delete a network profile | `--name` `--confirm-profile-delete` | admin | `/rust/api-explorer` |
| `network apply` | Apply a network profile (it reverts unless confirmed in time) | `--body` `--confirm-apply` | admin | `/rust/api-explorer` |
| `network confirm` | Keep an applied network profile | `--body-token` `--confirm-confirm` | admin | `/rust/api-explorer` |
| `network revert` | Undo an applied network profile now | `--body-token` `--confirm-revert` | admin | `/rust/api-explorer` |
| `network tuning-run` | Measure a link before and after a candidate setting | `--body` `--confirm-tuning-run` | admin | `/rust/api-explorer` |
| `network tuning-trial` | Apply a candidate setting for a timed trial | `--body` `--confirm-tuning-trial` | admin | `/rust/api-explorer` |
| `network tuning-analyze` | Compare baseline and candidate link measurements | `--baseline` `--candidate` [`--margin`] `--confirm-tuning-analyze` | admin | `/rust/api-explorer` |

## pages

Page helpers: overview, features, guides, model file checks

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `pages overview` | Show the Panel overview page's data | none | viewer | `/rust/overview` |
| `pages features` | List the Panel's features and whether each is ready | none | viewer | `/rust/help/features` |
| `pages guides` | List the guided procedures | none | viewer | `/rust/guides` |
| `pages guide-run` | Run a step of a guided procedure | `--id` [`--operation`] [`--manual`] [`--inputs`] `--confirm-guide-run` | admin | `/rust/guides` |
| `pages model-check` | Show a model file check's result | `--name` | viewer | `/rust/files/tasks` |
| `pages model-check-run` | Check a model file | `--name` `--confirm-model-check-run` | admin | `/rust/files/tasks` |
| `pages kernel-capabilities` | Show the LexiKernel's capabilities | none | viewer | `/rust/lexios/kernel` |
| `pages lexification-export` | Save a Lexi model conversion record | [`--node`] [`--id`] | viewer | `/rust/lexification` |

## desktop

The web desktop: its pages, and the windows, pins, recent pages and preferences of an account

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `desktop apps` | List the pages the web desktop can open for this account, by category | none | viewer | `/rust/desktop` |
| `desktop layout` | Show the windows this account has open on the web desktop | none | viewer | `/rust/desktop` |
| `desktop layout-set` | Replace this account's saved windows | `--body` `--confirm-layout-set` | viewer | `/rust/desktop` |
| `desktop pins` | List the pages pinned to this account's panel | none | viewer | `/rust/desktop` |
| `desktop pin` | Pin a page to this account's panel | `--app` `--confirm-pin` | viewer | `/rust/desktop` |
| `desktop unpin` | Take a page off this account's panel | `--app` `--confirm-unpin` | viewer | `/rust/desktop` |
| `desktop recent` | List the pages this account opened last | none | viewer | `/rust/desktop` |
| `desktop recent-add` | Put a page first among this account's recent pages | `--app` `--confirm-recent-add` | viewer | `/rust/desktop` |
| `desktop preferences` | Show this account's desktop theme and motion setting | none | viewer | `/rust/desktop` |
| `desktop preferences-set` | Change this account's desktop theme or motion setting; a setting that is left out stays as it is | [`--theme`] [`--reduced-motion`] `--confirm-preferences-set` | viewer | `/rust/desktop` |
| `desktop search` | Find the pages that answer to some words, best first | `--words` | viewer | `/rust/desktop/manage` |
| `desktop arrange` | Lay out this account's open windows | `--how` [`--width`] [`--height`] `--confirm-arrange` | viewer | `/rust/desktop/manage` |
| `desktop window` | Bring a window to the front or the back, minimize or close it | `--id` `--do` `--confirm-window` | viewer | `/rust/desktop/manage` |
| `desktop layouts` | List the layouts this account keeps under a name | none | viewer | `/rust/desktop/manage` |
| `desktop layout-save` | Keep the open windows and their places under a name | `--name` `--confirm-layout-save` | viewer | `/rust/desktop/manage` |
| `desktop layout-open` | Open the windows of a kept layout in place of those open now | `--name` [`--width`] [`--height`] `--confirm-layout-open` | viewer | `/rust/desktop/manage` |
| `desktop layout-remove` | Remove a kept layout | `--name` `--confirm-layout-remove` | viewer | `/rust/desktop/manage` |
| `desktop notices` | Show this account's notices: jobs that run or ended, and alerts | none | viewer | `/rust/desktop/manage` |
| `desktop notice` | Mark a notice read, dismiss it, or silence notices | `--do` [`--id`] [`--app`] [`--on`] [`--from`] [`--to`] `--confirm-notice` | viewer | `/rust/desktop/manage` |
| `desktop events` | Show what an open web desktop is told: changed windows and new notices | [`--after`] | viewer | `/rust/desktop/manage` |
| `desktop record` | Show what was done on the web desktop; everybody's for an administrator | none | viewer | `/rust/desktop/manage` |
| `desktop keys` | Show the keys of the web desktop's actions | none | viewer | `/rust/desktop/manage` |
| `desktop keys-set` | Give an action of the web desktop other keys | `--action` [`--keys`] `--confirm-keys-set` | viewer | `/rust/desktop/manage` |
| `desktop screens` | List the saved screens of other computers and the programs of this computer's desktop | none | admin | `/rust/desktop/screens` |
| `desktop screen-save` | Save the screen of another computer, or change it | `--name` `--address` [`--password-file`] `--confirm-screen-save` | admin | `/rust/desktop/screens` |
| `desktop screen-remove` | Remove a saved screen | `--name` `--confirm-screen-remove` | admin | `/rust/desktop/screens` |
| `desktop screen-check` | Connect to a saved screen, take one picture and tell its size and time | `--name` `--confirm-screen-check` | admin | `/rust/desktop/screens` |
| `desktop screen-open` | Open a screen and tell its ID; needs a sign-in with a password | `--name` `--confirm-screen-open` | admin | `/rust/desktop/screens` |
| `desktop screen-frame` | Save the next packed picture of an open screen; needs a sign-in with a password | `--id` [`--after`] | admin | `/rust/desktop/screens` |
| `desktop screen-input` | Send keys and the pointer to an open screen; needs a sign-in with a password | `--id` `--events` `--confirm-screen-input` | admin | `/rust/desktop/screens` |
| `desktop screen-close` | Close an open screen; needs a sign-in with a password | `--id` `--confirm-screen-close` | admin | `/rust/desktop/screens` |
| `desktop sign-out` | Ask the Panel to refuse the sign-in sent, so that a browser forgets its password | `--confirm-sign-out` | viewer | `/rust/desktop` |
| `desktop screen-measure` | Measure how long this computer needs for a picture of a remote screen, with test pictures | [`--width`] [`--height`] [`--pictures`] `--confirm-screen-measure` | admin | `/rust/desktop/screens` |
| `desktop screen-local` | Set the size of this computer's desktop, from the next time it is opened | [`--width`] [`--height`] `--confirm-screen-local` | admin | `/rust/desktop/screens` |
| `desktop program-save` | Let the desktop of this computer start a program, or change one; needs --sign-in | `--name` `--program` [`--arguments`] `--confirm-program-save` | admin | `/rust/desktop/screens` |
| `desktop program-remove` | Take a program out of the menu of this computer's desktop; needs --sign-in | `--name` `--confirm-program-remove` | admin | `/rust/desktop/screens` |

## quickpower

Quick power actions: GPU cap, native cap, performance mode, and their undo

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `quickpower native-gpu` | Show the GPU power state for quick actions | none | viewer | `/rust/power-hardware/native-gpu` |
| `quickpower cap` | Set a GPU's power cap | `--pci` `--watts` `--confirm-cap` | admin | `/rust/power-hardware` |
| `quickpower cap-restore` | Put a GPU's power cap back | `--pci` `--confirm-cap-restore` | admin | `/rust/power-hardware` |
| `quickpower native-cap` | Set a GPU's cap through the native driver | `--pci` [`--identity`] `--watts` `--reviewed-w` `--confirm-native-cap` | admin | `/rust/power-hardware/native-gpu` |
| `quickpower performance` | Switch the host to performance mode | `--confirm-performance` | admin | `/rust/power-hardware` |
| `quickpower performance-undo` | Undo performance mode | `--confirm-performance-undo` | admin | `/rust/power-hardware` |

## vmguide

Guided virtual machines: prepare, start, stop, inspect, run a command, undo

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `vmguide inspect` | Show a guided machine's state | `--name` | viewer | `/rust/system/vms/guides` |
| `vmguide inspect-run` | Inspect a guided machine now | `--name` `--confirm-inspect-run` | admin | `/rust/system/vms/guides` |
| `vmguide prepare` | Prepare a guided machine | `--name` `--kind` [`--gpu`] [`--iso`] `--disk` `--ovmf-code` `--ovmf-vars` `--confirm-prepare` | admin | `/rust/system/vms/guides` |
| `vmguide start` | Start a guided machine | `--name` `--confirm-start` | admin | `/rust/system/vms/guides` |
| `vmguide stop` | Stop a guided machine | `--name` `--confirm-stop` | admin | `/rust/system/vms/guides` |
| `vmguide command` | Run a command in a guided machine | `--name` `--command` `--ack-login` `--confirm-command` | admin | `/rust/system/vms/guides` |
| `vmguide undo` | Undo a guided machine's preparation | `--name` `--confirm-name` `--confirm-undo` | admin | `/rust/system/vms/guides` |

## appliance

The LexiOS appliance: setup, install, lifecycle, install media (license status is read elsewhere)

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `appliance lifecycle` | Show the appliance's update lifecycle | none | viewer | `/rust/settings/update` |
| `appliance lifecycle-action` | Run an update lifecycle step | `--body` `--confirm-lifecycle-action` | admin | `/rust/settings/update` |
| `appliance setup` | Show the appliance setup state | none | admin | `/rust/appliance/setup` |
| `appliance setup-action` | Run an appliance setup step | `--body` `--confirm-setup-action` | admin | `/rust/appliance/setup` |
| `appliance install-action` | Run an appliance install step | `--body` `--confirm-install-action` | admin | `/rust/storage` |
| `appliance media-catalog` | List the install media images | none | admin | `/rust/api-explorer` |
| `appliance media-targets` | List the drives install media can be written to | none | admin | `/rust/api-explorer` |
| `appliance media-status` | Show an install media operation | `--operation-id` | admin | `/rust/api-explorer` |
| `appliance media-action` | Write or check install media (root) | `--body` `--confirm-media-action` | root | `/rust/api-explorer` |

## branding

Branding of the Panel: update the brand and its assets

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `branding update` | Change the brand name and colors | `--body` `--confirm-update` | admin | `/rust/system/branding` |
| `branding asset` | Upload a brand asset (logo, icon) | `--body` `--confirm-asset` | admin | `/rust/system/branding` |

## parameters

Launch parameters of an instance: set, plan, estimate memory, templates, the engine's flags

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `parameters set` | Save launch parameters of an instance (takes effect at the next start) | [`--inst`] `--body` `--confirm-set` | admin | `/rust/parameters` |
| `parameters from-cmdline` | Read settings out of a llama-server command line without running it | `--cmdline-file` | operator | `/rust/api-explorer` |
| `parameters estimate` | Estimate memory for the saved parameters | [`--inst`] [`--backend`] | viewer | `/rust/api-explorer` |
| `parameters estimate-with` | Estimate memory for the saved parameters with some changed | [`--inst`] [`--backend`] [`--body`] | admin | `/rust/api-explorer` |
| `parameters launch-plan` | Show the launch plan (command, devices, memory) for the saved parameters | [`--inst`] [`--backend`] | viewer | `/rust/api-explorer` |
| `parameters launch-plan-with` | Show the launch plan for the saved parameters with some changed | [`--inst`] [`--backend`] [`--body`] | admin | `/rust/api-explorer` |
| `parameters ram-budget` | Show how the saved parameters use host memory | [`--inst`] [`--backend`] | viewer | `/rust/api-explorer` |
| `parameters ram-budget-with` | Show host memory use for the saved parameters with some changed | [`--inst`] [`--backend`] [`--body`] | admin | `/rust/api-explorer` |
| `parameters model-profile` | Show what the model file says about itself next to the saved settings | [`--inst`] [`--model`] | viewer | `/rust/api-explorer` |
| `parameters templates` | List chat templates and whether each is valid for the selected model | [`--inst`] | viewer | `/rust/api-explorer` |
| `parameters template-save` | Write a named chat template (it is not selected or applied) | [`--inst`] `--name` [`--content-file`] `--confirm-template-save` | admin | `/rust/api-explorer` |
| `parameters template-extract` | Copy a model's embedded chat template out for review | [`--inst`] [`--model`] [`--name`] `--confirm-template-extract` | admin | `/rust/api-explorer` |
| `parameters flags` | List the flags the instance's engine build accepts (from its --help) | [`--inst`] | viewer | `/rust/api-explorer` |
| `parameters options` | List the engine's own options with type, default, description and the saved value | [`--inst`] | viewer | `/rust/parameters` |
| `parameters option-set` | Save one engine option of an instance (a value outside its table is saved with a warning) | [`--inst`] `--name` `--value` `--confirm-option-set` | admin | `/rust/parameters` |
| `parameters switches` | List every engine switch with its control, default, saved and running value (Engine switches) | [`--inst`] [`--search`] [`--audience`] | viewer | `/rust/lexi-engine/switches` |
| `parameters switch-get` | Show one engine switch: what it does, what it takes, its default, saved and running value | [`--inst`] `--name` | viewer | `/rust/lexi-engine/switches` |
| `parameters switch-set` | Save one engine switch of an instance for its next start (warned about, never refused) | [`--inst`] `--name` `--value` `--confirm-switch-set` | admin | `/rust/lexi-engine/switches` |
| `parameters switch-unset` | Remove one engine switch of an instance: the engine's default applies from its next start | [`--inst`] `--name` `--confirm-switch-unset` | admin | `/rust/lexi-engine/switches` |

## powerctl

Host power settings: apply, profiles, boot persistence, watchdog, stability, notes

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `powerctl stability` | Show the power stability record | [`--force`] | viewer | `/rust/power-hardware` |
| `powerctl watchdog` | Show the hardware watchdog state | none | viewer | `/rust/power-hardware` |
| `powerctl watchdog-set` | Turn the hardware watchdog on or off | `--enabled` [`--timeout-seconds`] `--confirm-watchdog-set` | admin | `/rust/power-hardware` |
| `powerctl apply` | Apply power settings, or a saved power profile | [`--profile`] [`--settings`] [`--label`] `--confirm-apply` | admin | `/rust/power-hardware` |
| `powerctl capture` | Capture current power settings as a profile | [`--name`] [`--rows`] `--confirm-capture` | admin | `/rust/power-hardware` |
| `powerctl profile-save` | Save a power profile | [`--id`] `--name` [`--description`] `--settings` [`--source`] `--confirm-profile-save` | admin | `/rust/power-hardware` |
| `powerctl profile-delete` | Delete a power profile | `--id` `--confirm-profile-delete` | admin | `/rust/power-hardware` |
| `powerctl persist` | Apply a power profile at every boot | `--profile` [`--apply-now`] `--confirm-persist` | admin | `/rust/power-hardware` |
| `powerctl unpersist` | Stop applying a power profile at boot | `--confirm-unpersist` | admin | `/rust/power-hardware` |
| `powerctl settings` | Set whether power settings are applied again after changes | `--auto-reapply` `--confirm-settings` | admin | `/rust/power-hardware` |
| `powerctl annotate` | Add a note to a boot in the power history | `--boot-id` `--note` `--confirm-annotate` | admin | `/rust/power-hardware` |
| `powerctl recheck` | Read the power state again now | `--confirm-recheck` | admin | `/rust/power-hardware` |

## gputune

GPU tuning: apply settings, profiles, boot profile, benchmarks, VBIOS backup and checks

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `gputune bench` | Show GPU tuning benchmark results | none | viewer | `/rust/power-hardware` |
| `gputune vbios-file` | Save a VBIOS backup file | `--name` | viewer | `/rust/api-explorer` |
| `gputune apply` | Apply GPU tuning settings | `--settings` [`--label`] [`--native-cap`] `--confirm-apply` | admin | `/rust/power-hardware` |
| `gputune profile-save` | Save GPU tuning settings as a profile | [`--id`] `--name` [`--description`] `--settings` `--confirm-profile-save` | admin | `/rust/power-hardware` |
| `gputune profile-apply` | Apply a GPU tuning profile | `--id` `--confirm-profile-apply` | admin | `/rust/power-hardware` |
| `gputune profile-delete` | Delete a GPU tuning profile | `--id` `--confirm-profile-delete` | admin | `/rust/power-hardware` |
| `gputune profile-boot` | Apply a GPU tuning profile at every boot | `--id` [`--apply-now`] `--confirm-profile-boot` | admin | `/rust/power-hardware` |
| `gputune profile-unboot` | Stop applying a GPU tuning profile at boot | `--confirm-profile-unboot` | admin | `/rust/power-hardware` |
| `gputune bench-start` | Measure decode speed under the current GPU settings | [`--instance`] [`--mode`] [`--depth`] [`--n-predict`] [`--reps`] [`--soak-min-s`] [`--soak-max-s`] [`--trial`] [`--label`] `--confirm-bench-start` | admin | `/rust/power-hardware` |
| `gputune bench-stop` | Stop the GPU tuning benchmark | `--confirm-bench-stop` | admin | `/rust/power-hardware` |
| `gputune bench-delete` | Delete a GPU tuning benchmark result | `--id` `--confirm-bench-delete` | admin | `/rust/power-hardware` |
| `gputune vbios-backup` | Read and save a GPU's VBIOS | `--target` `--confirm-vbios-backup` | admin | `/rust/power-hardware` |
| `gputune rom-check` | Check a ROM file against a GPU (nothing is written) | `--target` `--path` `--confirm-rom-check` | admin | `/rust/power-hardware` |

## governor

The power governor: status, incidents, settings, the safe profile, evidence bundles

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `governor status` | Show the governor's state and settings | none | viewer | `/rust/api-explorer` |
| `governor incidents` | List unclean shutdowns and other incidents | none | viewer | `/rust/api-explorer` |
| `governor settings` | Set when the governor switches to the safe profile | [`--auto-safe-mode`] [`--unclean-threshold`] [`--window-hours`] [`--safe-cap-percent`] `--confirm-settings` | admin | `/rust/optimize` |
| `governor safe-profile` | Apply the safe profile now | `--confirm-safe-profile` | admin | `/rust/api-explorer` |
| `governor bundle` | Make an evidence bundle of an incident | [`--incident-id`] `--confirm-bundle` | admin | `/rust/api-explorer` |
| `governor bundle-download` | Save an evidence bundle | `--file` | admin | `/rust/api-explorer` |

## gpu

GPU power caps: set and clear (gpu status, tuning and power show them); the card test

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `gpu card-test` | Test every graphics card as a Fit job; needs the LexiSuite image's test program | [`--compare`] `--confirm-card-test` | admin | `/rust/card-test` |
| `gpu card-test-results` | Show the last card tests and their reports | none | admin | `/rust/card-test` |
| `gpu set-cap` | Set a GPU's power cap | `--pci` `--watts` `--confirm-set-cap` | admin | `/rust/power-hardware` |
| `gpu clear-cap` | Remove a GPU's power cap set by the Panel | `--pci` [`--restore`] [`--reviewed-current-uw`] [`--reviewed-restore-uw`] `--confirm-clear-cap` | admin | `/rust/power-hardware` |

## host

Restart or power off the host, after a reviewed preview

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `host preview` | Review a restart or power-off: its impact and a review token | `--action` `--confirm-preview` | admin | `/rust/api-explorer` |
| `host action` | Restart or power off the host, as reviewed | `--action` `--review-token` `--issued-at` `--confirmation` `--acknowledge-impact` `--confirm-action` | admin | `/rust/api-explorer` |

## profile

Saved settings for a model on an instance: list, new, save, load, copy, rename, delete

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `profile list` | List the saved profiles, optionally of one model | [`--inst`] [`--model`] | viewer | `/rust/api-explorer` |
| `profile new` | Make a profile from the current settings or another profile | [`--inst`] `--name` [`--source`] [`--model`] `--confirm-new` | admin | `/rust/api-explorer` |
| `profile save` | Save parameters under a profile name | [`--inst`] `--name` [`--params`] `--confirm-save` | admin | `/rust/api-explorer` |
| `profile import-preview` | Preview a portable profile before it is saved for a local model | [`--inst`] `--template` `--name` `--model` `--confirm-import-preview` | admin | `/rust/api-explorer` |
| `profile import` | Save a reviewed portable profile for a local model | [`--inst`] `--template` `--name` `--model` `--reviewed` `--confirm-import` | admin | `/rust/api-explorer` |
| `profile load` | Load a profile into the editor (nothing is applied until saved) | [`--inst`] `--model` `--name` [`--portable`] `--confirm-load` | admin | `/rust/api-explorer` |
| `profile copy` | Copy a profile under a new name, or to another model | [`--inst`] `--model` `--name` `--new-name` [`--new-model`] `--confirm-copy` | admin | `/rust/api-explorer` |
| `profile rename` | Rename a profile | [`--inst`] `--model` `--name` `--new-name` `--confirm-rename` | admin | `/rust/api-explorer` |
| `profile delete` | Delete a profile | [`--inst`] `--model` `--name` `--confirm-delete` | admin | `/rust/api-explorer` |
| `profile model-preview` | Preview the settings Lexi Engine would choose for a model file | [`--inst`] `--model` `--backend` [`--saved`] `--confirm-model-preview` | admin | `/rust/api-explorer` |

## iprofile

Instance profiles: reusable whole-instance settings (parameters, tiers, devices)

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `iprofile list` | List the instance profiles | none | viewer | `/rust/instances/workflows` |
| `iprofile save` | Save an instance's settings as a named instance profile | [`--inst`] `--name` [`--instance`] [`--overwrite`] `--confirm-save` | admin | `/rust/instances/workflows` |
| `iprofile apply` | Apply an instance profile to an instance (with rollback protection) | [`--inst`] `--name` [`--instance`] [`--parts`] `--confirm-apply` | admin | `/rust/instances/workflows` |
| `iprofile copy` | Copy an instance profile under a new name | `--name` `--new-name` `--confirm-copy` | admin | `/rust/instances/workflows` |
| `iprofile rename` | Rename an instance profile | `--name` `--new-name` `--confirm-rename` | admin | `/rust/instances/workflows` |
| `iprofile delete` | Delete an instance profile | `--name` `--confirm-name` `--confirm-delete` | admin | `/rust/instances/workflows` |

## tier

Fallback tiers of an instance (normal, safe, minimal): save, load, copy, delete

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `tier list` | Show the fallback tiers and the failed-start count | [`--inst`] | viewer | `/rust/parameters` |
| `tier save` | Save parameters as a fallback tier | [`--inst`] [`--tier`] [`--params`] `--confirm-save` | admin | `/rust/parameters` |
| `tier load` | Load a tier's parameters (nothing changes until saved) | [`--inst`] [`--tier`] `--confirm-load` | admin | `/rust/parameters` |
| `tier copy` | Copy saved parameters or another tier into a tier | [`--inst`] `--tier` [`--source`] `--confirm-copy` | admin | `/rust/parameters` |
| `tier delete` | Delete a fallback tier | [`--inst`] `--tier` `--confirm-delete` | admin | `/rust/parameters` |
| `tier reset-fails` | Reset the failed-start count so a larger tier is tried again | [`--inst`] `--confirm-reset-fails` | admin | `/rust/parameters` |

## accounts

Sign-in: users, the sign-in mode, sign-in keys (accounts status reads the mode)

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `accounts users` | Create or change a user; with --sign-in, not a token | `--user` [`--password-file`] `--role` [`--permissions`] `--confirm-users` | admin | `/rust/access` |
| `accounts user-delete` | Delete a user; with --sign-in, not a token | `--user` `--confirm-user-delete` | admin | `/rust/access` |
| `accounts mode` | Set the sign-in mode (one administrator or several users); with --sign-in, not a token | `--mode` [`--admin-user`] [`--admin-password-file`] `--confirm-mode` | admin | `/rust/access` |
| `accounts migrate` | Set several-user mode where accounts exist but no mode is saved; with --sign-in, not a token | `--confirmation` `--confirm-migrate` | admin | `/rust/api-explorer` |
| `accounts key-create` | Create a sign-in key, shown once; a token makes keys of its own account only | `--user` `--role` `--days` `--label` `--confirm-key-create` | viewer | `/rust/access` |
| `accounts key-revoke` | Revoke a sign-in key; a token revokes keys of its own account only | `--id` `--confirm-key-revoke` | viewer | `/rust/access` |

## tokens

API tokens: create, rotate, revoke (tokens list reads them)

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `tokens create` | Create an API token, shown once; a token makes tokens of its own account only | `--user` `--role` `--scopes` `--days` [`--label`] `--confirm-create` | viewer | `/rust/access/automation` |
| `tokens rotate` | Replace an API token with a new one, shown once; a token does it for its own account only | `--id` [`--days`] `--confirm-rotate` | viewer | `/rust/access/automation` |
| `tokens revoke` | Revoke an API token; a token revokes tokens of its own account only | `--id` `--confirm-revoke` | viewer | `/rust/access/automation` |

## passwords

The personal password store: lock, unlock, entries, generate

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `passwords status` | Show whether the password store is locked | none | viewer | `/rust/passwords` |
| `passwords list` | List the entries (no secrets) | none | viewer | `/rust/api-explorer` |
| `passwords unlock` | Unlock the password store | `--password-file` `--confirm-unlock` | viewer | `/rust/passwords` |
| `passwords lock` | Lock the password store | `--confirm-lock` | viewer | `/rust/passwords` |
| `passwords create` | Add an entry | `--title` `--username` `--secret-file` `--body-url` `--notes` `--confirm-create` | viewer | `/rust/passwords` |
| `passwords update` | Change an entry | `--id` [`--title`] [`--username`] [`--secret-file`] [`--body-url`] [`--notes`] `--confirm-update` | viewer | `/rust/passwords` |
| `passwords delete` | Delete an entry | `--id` `--confirm-delete` | viewer | `/rust/passwords` |
| `passwords copy` | Return an entry's secret for copying (it is printed: use with care) | `--id` `--confirm-copy` | viewer | `/rust/passwords` |
| `passwords generate` | Make a random password (it is printed) | [`--length`] [`--uppercase`] [`--lowercase`] [`--digits`] [`--symbols`] `--confirm-generate` | viewer | `/rust/passwords` |

## vault

The key vault: enable, unlock, lock, back up, restore, upgrade

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `vault status` | Show the key vault's state | none | admin | `/rust/api-explorer` |
| `vault enable` | Turn on the key vault | `--mode` [`--passphrase-file`] `--confirm-enable` | admin | `/rust/api-explorer` |
| `vault unlock` | Unlock the key vault | `--passphrase-file` `--confirm-unlock` | admin | `/rust/api-explorer` |
| `vault lock` | Lock the key vault | `--confirm-lock` | admin | `/rust/api-explorer` |
| `vault disable` | Turn off the key vault | `--confirm-disable` | admin | `/rust/api-explorer` |
| `vault seal-existing` | Move existing keys into the vault | `--confirm-seal-existing` | admin | `/rust/api-explorer` |
| `vault upgrade` | Upgrade the vault to its current format | `--confirm-upgrade` | admin | `/rust/api-explorer` |
| `vault backup` | Make a split backup of the vault (the shares are printed) | [`--threshold`] [`--count`] `--confirm-backup` | admin | `/rust/api-explorer` |
| `vault restore` | Restore the vault from its backup shares | `--body-file` `--confirm-restore` | admin | `/rust/api-explorer` |

## hftoken

The Hugging Face access token the Panel downloads with

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `hftoken status` | Show whether a Hugging Face token is set (not the token) | none | viewer | `/rust/api-explorer` |
| `hftoken set` | Set the Hugging Face token (empty file: remove it) | `--body-token-file` `--confirm-set` | admin | `/rust/api-explorer` |

## remotes

Remote inference servers: add, test, discover, delete

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `remotes list` | List the remote inference servers | none | viewer | `/rust/builds-and-engines/media` |
| `remotes kinds` | List the kinds of remote servers | none | viewer | `/rust/builds-and-engines/media` |
| `remotes add` | Add a remote inference server | `--name` `--body-url` [`--kind`] [`--api-key-file`] [`--gateway`] [`--replace`] `--confirm-add` | admin | `/rust/api-explorer` |
| `remotes test` | Test a remote server's address and key | `--body-url` [`--kind`] [`--api-key-file`] `--confirm-test` | admin | `/rust/api-explorer` |
| `remotes discover` | Look for inference servers on the network | `--confirm-discover` | admin | `/rust/api-explorer` |
| `remotes delete` | Remove a remote server | `--name` `--confirm-delete` | admin | `/rust/api-explorer` |

## terminal

Terminal sessions on the host: open, input, resize, close

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `terminal open` | Open a terminal session on the host | [`--body`] `--confirm-open` | admin | `/rust/terminal` |
| `terminal input` | Send keystrokes to a terminal session | `--id` `--sequence` `--data` `--confirm-input` | admin | `/rust/terminal` |
| `terminal resize` | Resize a terminal session | `--id` `--rows` `--cols` `--confirm-resize` | admin | `/rust/terminal` |
| `terminal close` | Close a terminal session | `--id` `--confirm-close` | admin | `/rust/terminal` |

## debug

Debug kits: settings, create, upload, download, collect from fleet members (also debug bundle)

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `debug download` | Save a debug kit | `--id` | viewer | `/rust/diagnostics/debugkit` |
| `debug download-zip` | Save a debug kit as a zip file | `--id` | viewer | `/rust/diagnostics/debugkit` |
| `debug config` | Set what debug kits collect | `--body` `--confirm-config` | admin | `/rust/diagnostics/debugkit` |
| `debug create` | Make a debug kit | [`--body`] `--confirm-create` | admin | `/rust/diagnostics/debugkit` |
| `debug upload` | Send a debug kit to support | `--id` `--confirm-upload` | admin | `/rust/diagnostics/debugkit` |
| `debug fleet-request` | Ask fleet members for their debug kits | `--members` [`--port`] `--confirm-fleet-request` | admin | `/rust/diagnostics/debugkit` |
| `debug fleet-push` | Send a debug kit to the primary (signed request) | `--box-id` `--archive-file` `--sha256` `--confirm-fleet-push` | anyone | `/rust/diagnostics/debugkit` |
| `debug fleet-collect` | Hand this member's debug kit to the primary (signed request) | `--body` `--confirm-fleet-collect` | anyone | `/rust/diagnostics/debugkit` |

## evidence

Signed evidence: status, manifest, build, key, qualification, export

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `evidence status` | Show the evidence store's state | none | viewer | `/rust/diagnostics` |
| `evidence manifest` | Show the evidence manifest | none | viewer | `/rust/diagnostics` |
| `evidence export` | Save the signed evidence | none | viewer | `/rust/diagnostics` |
| `evidence build` | Build signed evidence now | [`--body`] `--confirm-build` | admin | `/rust/api-explorer` |
| `evidence key` | Make or change the evidence signing key | [`--body`] `--confirm-key` | admin | `/rust/api-explorer` |
| `evidence qualification` | Record a qualification comparison as evidence | `--plan` `--stock-session` `--lexios-session` `--comparison` `--confirm-qualification` | admin | `/rust/api-explorer` |

## crash

Crash evidence: status, stops, journal state, crash report

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `crash status` | Show the crash evidence state | none | viewer | `/rust/diagnostics/crash` |
| `crash stops` | List the unexpected stops | none | viewer | `/rust/diagnostics/crash` |
| `crash journal` | Show the journal's state | none | viewer | `/rust/diagnostics/crash` |
| `crash report` | Show an instance's crash report | [`--inst`] | viewer | `/rust/diagnostics/crash` |

## permissions

File permission checks of the Panel's folders: status, preview, fix

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `permissions status` | Show the file permission check | none | viewer | `/rust/api-explorer` |
| `permissions preview` | Preview a permission repair | `--level` `--confirm-preview` | admin | `/rust/system` |
| `permissions fix` | Repair file permissions (needs the administrator password) | `--level` `--password-file` `--confirm-fix` | admin | `/rust/system` |

## license

The appliance license: policy, mode, receipts, recovery; the brand license

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `license policy` | Show the license policy | none | viewer | `/rust/api-explorer` |
| `license mode` | Set the license mode | `--mode` `--expected-revision` `--confirm-mode` | admin | `/rust/appliance/license` |
| `license receipt` | Add a license receipt | `--receipt-file` `--confirm-receipt` | admin | `/rust/appliance/license` |
| `license recover` | Recover the license from a receipt | `--receipt-file` `--expected-revision` `--confirm-recovery` `--confirm-recover` | admin | `/rust/appliance/license` |
| `license brand` | Add a brand license | `--body` `--confirm-brand` | admin | `/rust/system/branding` |
| `license brand-remove` | Remove the brand license | `--confirm-brand-remove` | admin | `/rust/system/branding` |

## firewall

The host firewall: preview, apply with a timed revert, confirm, revert

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `firewall preview` | Preview a firewall policy and get its plan token | `--body` `--confirm-preview` | admin | `/rust/system/firewall` |
| `firewall apply` | Apply a previewed policy (it reverts unless confirmed in time) | `--body` `--confirm-apply` | admin | `/rust/system/firewall` |
| `firewall confirm` | Keep an applied firewall policy | `--body-token` `--confirm-confirm` | admin | `/rust/system/firewall` |
| `firewall revert` | Undo an applied firewall policy now | `--body-token` `--confirm-revert` | admin | `/rust/system/firewall` |

## lexios

LexiOS appliance trust: attestation, secure boot, enrollment, development certificate, firewall

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `lexios attestation` | Show the appliance attestation | none | viewer | `/rust/system/attestation` |
| `lexios attestation-report` | Show the attestation report | none | viewer | `/rust/system/attestation` |
| `lexios firewall` | Show the appliance firewall | none | viewer | `/rust/system/firewall` |
| `lexios firewall-action` | Run an appliance firewall action | `--body` `--confirm-firewall-action` | admin | `/rust/system/firewall` |
| `lexios parts` | Show the services, driver domain, runtime libraries and card files of this LexiOS system | none | admin | `/rust/lexios/parts` |
| `lexios secure-boot` | Show the secure boot state | none | viewer | `/rust/lexios/secure-boot` |
| `lexios enrollment` | Show the key enrollment state | none | viewer | `/rust/lexios/first-boot` |
| `lexios dev-certificate` | Show the development certificate | none | viewer | `/rust/lexios/secure-boot` |
| `lexios agent-permission` | Grant or refuse an agent a conditional permission | `--operation` `--expected` `--decision` `--confirm-agent-permission` | admin | `/rust/guides/agents.connect-and-allow` |

## guard

The guard's state

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `guard status` | Show the guard's state | none | admin | `/rust/guard` |

## fleetpeer

Signed requests between fleet members (sent by Panels, rarely by hand)

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `fleetpeer join` | Join a fleet with a join code (sent by a member Panel) | `--body-file` `--confirm-join` | anyone | none |
| `fleetpeer join-code` | Make a join code for a new member (the code is printed) | [`--inst`] `--confirm-join-code` | admin | `/rust/fleet` |
| `fleetpeer rekey` | Give a member a new link key | [`--inst`] `--box-id` `--confirm-rekey` | admin | `/rust/fleet` |
| `fleetpeer revoke` | Remove a member from the fleet | [`--inst`] `--box-id` `--confirm-revoke` | admin | `/rust/fleet` |
| `fleetpeer report` | Send a member report (signed request) | `--body-file` `--confirm-report` | anyone | none |
| `fleetpeer event` | Send a member event (signed request) | `--body-file` `--confirm-event` | anyone | none |
| `fleetpeer wireguard-plan` | Plan WireGuard links between members | `--nodes` [`--mtu`] `--confirm-wireguard-plan` | admin | `/rust/fleet/links` |
| `fleetpeer sync-manifest` | Model sync: the file list (signed request) | `--body-file` `--confirm-sync-manifest` | anyone | none |
| `fleetpeer sync-prepare` | Model sync: prepare to receive (signed request) | `--body-file` `--confirm-sync-prepare` | anyone | none |
| `fleetpeer sync-read` | Model sync: read a piece (signed request) | `--body-file` `--confirm-sync-read` | anyone | none |
| `fleetpeer sync-write` | Model sync: write a piece (signed request) | `--body-file` `--confirm-sync-write` | anyone | none |
| `fleetpeer sync-finalize` | Model sync: check and finish a file (signed request) | `--body-file` `--confirm-sync-finalize` | anyone | none |
| `fleetpeer sync-complete` | Model sync: report the job complete (signed request) | `--body-file` `--confirm-sync-complete` | anyone | none |

## storage

Where models, uploads, backups, exports and results live: test, apply, remove; the model cache

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `storage status` | Show the location of each kind of file | none | admin | `/rust/storage` |
| `storage test` | Test a location before it is applied | `--role` `--kind` [`--path`] [`--server`] [`--export`] [`--share`] [`--subpath`] [`--read-only`] [`--nfs-version`] [`--smb-version`] [`--seal`] [`--username`] [`--domain`] [`--password-file`] [`--existing`] `--confirm-test` | admin | `/rust/storage` |
| `storage apply` | Use a tested location (refused while an instance uses the old one) | `--role` `--kind` [`--path`] [`--server`] [`--export`] [`--share`] [`--subpath`] [`--read-only`] [`--nfs-version`] [`--smb-version`] [`--seal`] [`--username`] [`--domain`] [`--password-file`] [`--existing`] `--confirm-apply` | admin | `/rust/storage` |
| `storage remove` | Put a kind of file back in its local location | `--role` `--confirm-remove` | admin | `/rust/storage` |
| `storage job` | Show a privileged storage job (LexiOS) | `--job-id` | admin | `/rust/storage` |
| `storage job-cancel` | Ask a privileged storage job to stop (LexiOS) | `--job-id` `--confirm-job-cancel` | admin | `/rust/api-explorer` |
| `storage transfer-status` | Show the storage transfer job's state | none | admin | `/rust/models/cache-transfers` |
| `storage cache` | Show the local cache of models kept on network shares | none | admin | `/rust/storage/cache` |
| `storage cache-job` | Show the cache's current job | none | admin | `/rust/api-explorer` |
| `storage cache-size` | Set the cache's size limit (lowering it may evict local copies) | [`--cap-bytes`] [`--cap-gib`] `--confirm-cache-size` | admin | `/rust/storage/cache` |
| `storage cache-prepare` | Make a verified local copy of a model on a share | [`--model`] `--confirm-cache-prepare` | admin | `/rust/storage/cache` |
| `storage cache-cancel` | Stop a cache job | [`--job`] `--confirm-cache-cancel` | admin | `/rust/api-explorer` |
| `storage cache-scan` | Scan the cached model files (contents are not changed) | `--confirm-cache-scan` | admin | `/rust/storage` |
| `storage cache-scan-cancel` | Stop a running cache scan | `--confirm-cache-scan-cancel` | admin | `/rust/storage` |
| `storage cache-cleanup` | Remove leftover download scratch files (model files stay) | `--confirm-cache-cleanup` | admin | `/rust/storage` |

## system

The host: processes, provenance, time, network addresses (system disks, vms, time also read)

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `system displays` | Show the outputs of the graphics cards and what the display on each can show | none | viewer | `/rust/system/displays` |
| `system monitor` | Show CPU, memory and load | none | viewer | `/rust/system/monitor` |
| `system processes` | List the processes using the most CPU and memory | none | viewer | `/rust/system/monitor` |
| `system provenance` | Show where the Panel's programs came from | none | viewer | `/rust/agents/agentic/provenance` |
| `system addressing` | Show the host's network addresses | [`--interface`] | viewer | `/rust/network` |
| `system addressing-preview` | Preview an address change and get its token | `--body` `--confirm-addressing-preview` | admin | `/rust/network` |
| `system addressing-apply` | Apply a previewed address change (it reverts unless confirmed) | `--body` `--confirm-addressing-apply` | admin | `/rust/network` |
| `system addressing-confirm` | Keep an applied address change | `--body` `--confirm-addressing-confirm` | admin | `/rust/network` |
| `system addressing-revert` | Undo an applied address change | `--body` `--confirm-addressing-revert` | admin | `/rust/network` |
| `system time-set` | Set the time zone, time servers or clock | `--body` `--confirm-time-set` | admin | `/rust/system/time` |

## disks

Host disks: preview, apply a layout, format, mount, unmount (root; a privileged helper does it)

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `disks preview` | Preview a disk layout and get its plan token | `--body` `--confirm-preview` | admin | `/rust/storage` |
| `disks apply` | Apply a previewed disk layout | `--body` `--confirm-apply` | root | `/rust/storage` |
| `disks format` | Format a disk (its data is lost) | `--body` `--confirm-format` | root | `/rust/storage` |
| `disks mount` | Mount a disk | `--body` `--confirm-mount` | root | `/rust/storage` |
| `disks unmount` | Unmount a disk | `--body` `--confirm-unmount` | root | `/rust/storage` |

## vms

Virtual machines: status, metrics, save, start, stop, delete

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `vms status` | Show a virtual machine's state | [`--name`] | viewer | `/rust/system/vms` |
| `vms metrics` | Show a virtual machine's CPU, memory and disk use | [`--name`] | viewer | `/rust/system/vms` |
| `vms save` | Create or change a virtual machine | `--name` `--config` `--confirm-save` | admin | `/rust/system/vms` |
| `vms start` | Start a virtual machine | `--name` `--confirm-start` | admin | `/rust/system/vms` |
| `vms stop` | Stop a virtual machine | `--name` `--confirm-stop` | admin | `/rust/system/vms` |
| `vms delete` | Delete a virtual machine | `--name` `--confirm-delete` | admin | `/rust/system/vms` |
| `vms console` | Show the last lines of a virtual machine's console | `--name` [`--lines`] | viewer | `/rust/system/vms` |
| `vms console-input` | Type text into a virtual machine's console | `--name` `--text` `--confirm-console-input` | admin | `/rust/system/vms` |

## update

Panel and system updates: check, apply, roll back, approve, the update repository, schedules

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `update check` | Look for an update now | `--confirm-check` | admin | `/rust/settings/update` |
| `update apply` | Install the checked update | `--confirm-apply` | root | `/rust/settings/update` |
| `update rollback` | Go back to the version before the last update | `--confirm-rollback` | root | `/rust/settings/update` |
| `update acknowledge-unknown` | Accept an update state the Panel cannot verify | `--confirm-acknowledge-unknown` | root | `/rust/settings/update` |
| `update approve` | Approve a reviewed update | `--schema` `--identity` `--review-nonce` `--confirm-approve` | root | `/rust/settings/update` |
| `update repository-policy` | Show the update repository's policy | none | viewer | `/rust/api-explorer` |
| `update repository-plan` | Plan a release in the update repository | `--body` `--confirm-repository-plan` | admin | `/rust/settings/update` |
| `update repository-build` | Build a planned release | `--body` `--confirm-repository-build` | admin | `/rust/settings/update` |
| `update repository-image` | Make the image of a built release | `--body` `--confirm-repository-image` | admin | `/rust/settings/update` |
| `update repository-rollout` | Roll a release out to machines | `--body` `--confirm-repository-rollout` | root | `/rust/settings/update` |
| `update repository-schedule` | Schedule a release's rollout | `--body` `--confirm-repository-schedule` | admin | `/rust/settings/update` |
| `update schedule` | Show this machine's update schedule | none | viewer | `/rust/settings/update` |
| `update schedule-set` | Turn this machine's update schedule on or off | `--policy-id` `--revision-sha256` `--enabled` `--confirm-schedule-set` | admin | `/rust/settings/update` |

## train

Training runs: start, stop, evaluate, export, turn into a Lexi model

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `train runs` | List the training runs | none | viewer | `/rust/train` |
| `train run` | Show a training run | `--id` | viewer | `/rust/train` |
| `train start` | Start a training run (every value is a string, as on the Training page) | `--body` `--confirm-start` | admin | `/rust/train` |
| `train stop` | Stop a training run | `--id` `--confirm-stop` | admin | `/rust/train` |
| `train evaluate` | Evaluate a training checkpoint | `--id` [`--checkpoint`] `--confirm-evaluate` | admin | `/rust/train` |
| `train export` | Export a trained model | `--id` `--format` `--confirm-export` | admin | `/rust/train` |
| `train lexify` | Turn a trained model into a Lexi model | `--id` `--confirm-lexify` | admin | `/rust/train` |

## adapters

LoRA adapter runs: plan, start, stop, resume, evaluate, attach, deploy, detach

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `adapters matrix` | Show which models and methods adapter training supports | none | viewer | `/rust/training/matrix` |
| `adapters runs` | List adapter runs | none | viewer | `/rust/training/adapters` |
| `adapters run` | Show an adapter run | `--id` | viewer | `/rust/training/adapters` |
| `adapters attachments` | Show which adapters are attached to which instances | [`--id`] | viewer | `/rust/train` |
| `adapters lexification` | Show a run's Lexi model conversion | `--run-id` | viewer | `/rust/lexification` |
| `adapters plan` | Plan an adapter run | `--model` [`--method`] [`--targets`] [`--rank`] [`--objective`] `--data` [`--validation`] [`--seed`] [`--threads`] [`--steps`] [`--reference`] `--confirm-plan` | admin | `/rust/training/adapters` |
| `adapters start` | Start a planned adapter run | `--id` [`--instance`] [`--scale`] `--confirm-start` | admin | `/rust/training/adapters` |
| `adapters stop` | Stop an adapter run | `--id` [`--instance`] [`--scale`] `--confirm-stop` | admin | `/rust/training/adapters` |
| `adapters resume` | Resume an adapter run | `--id` [`--instance`] [`--scale`] `--confirm-resume` | admin | `/rust/training/adapters` |
| `adapters evaluate` | Evaluate an adapter run | `--id` [`--instance`] [`--scale`] `--confirm-evaluate` | admin | `/rust/training/adapters` |
| `adapters attach` | Attach an adapter to an instance | `--id` [`--instance`] [`--scale`] `--confirm-attach` | admin | `/rust/training/adapters` |
| `adapters merge` | Write an adapter into a copy of its model | `--id` [`--folder`] [`--scale`] [`--all-formats`] `--confirm-merge` | admin | `/rust/training/adapters` |
| `adapters deploy` | Deploy an adapter to an instance | `--id` `--instance` [`--scale`] `--confirm-deploy` | admin | `/rust/train` |
| `adapters detach` | Detach an adapter from an instance | `--id` `--instance` `--confirm-detach` | admin | `/rust/train` |

## ternary

Ternary model training: plan, start, stop, resume, serve

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `ternary runs` | List ternary training runs | none | viewer | `/rust/training/ternary` |
| `ternary run` | Show a ternary training run | `--id` | viewer | `/rust/training/ternary` |
| `ternary plan` | Plan a ternary training run | `--body` `--confirm-plan` | admin | `/rust/training/ternary` |
| `ternary start` | Start a planned ternary training run | `--body` `--confirm-start` | admin | `/rust/training/ternary` |
| `ternary stop` | Stop a ternary training run | `--id` `--confirm-stop` | admin | `/rust/training/ternary` |
| `ternary resume` | Resume a ternary training run | `--id` `--confirm-resume` | admin | `/rust/training/ternary` |
| `ternary serve` | Serve a ternary model on an instance | `--id` `--instance` `--confirm-serve` | admin | `/rust/training/ternary` |

## tokengate

TokenGate: train or import a gate, evaluate it, bind it to an instance

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `tokengate status` | Show TokenGate's state | none | viewer | `/rust/tokengate/status` |
| `tokengate jobs` | List TokenGate jobs | none | viewer | `/rust/tokengate/status` |
| `tokengate job` | Show a TokenGate job | `--id` | viewer | `/rust/tokengate/status` |
| `tokengate train` | Train a gate for a base model | `--base` `--data` `--out` [`--steps`] [`--gate-layer`] [`--seed`] [`--resume`] `--confirm-train` | admin | `/rust/tokengate/train` |
| `tokengate import` | Import a gate and adapter made elsewhere | `--gate` `--lora` `--base` [`--params`] [`--mapping`] `--body-output` `--confirm-import` | admin | `/rust/tokengate/import` |
| `tokengate evaluate` | Evaluate a gated model behind a running server | `--body-url` `--model` `--confirm-evaluate` | admin | `/rust/tokengate/evaluate` |
| `tokengate bind` | Bind a gated adapter to an instance | `--adapter` `--instance` `--confirm-bind` | admin | `/rust/tokengate/import` |

## refusals

Refusal checks of an instance's model

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `refusals status` | Show the refusal check of an instance | [`--inst`] | viewer | `/rust/fit/lab/quality` |
| `refusals start` | Run the refusal check on an instance's model | [`--inst`] [`--instance`] `--confirm-start` | operator | `/rust/fit/lab/quality` |
| `refusals stop` | Stop the refusal check | `--confirm-stop` | operator | `/rust/fit/lab/quality` |

## abliterate

Abliteration: inputs, activation capture, direction discovery, plan, run, promote

`lexi-ctl help abliterate` lists these commands.

## tuning

Measured tuning: capabilities, plans, compared samples, experiments and their rollback

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `tuning capabilities` | Show what the tuning engine can measure and change | none | viewer | `/rust/api-explorer` |
| `tuning profiles` | List the saved tuning profiles | none | viewer | `/rust/api-explorer` |
| `tuning transaction` | Show an instance's running or last experiment | [`--inst`] | viewer | `/rust/api-explorer` |
| `tuning plan` | Plan a tuning experiment | `--body` `--confirm-plan` | admin | `/rust/api-explorer` |
| `tuning compare` | Compare measured samples of two settings | `--body` `--confirm-compare` | admin | `/rust/api-explorer` |
| `tuning profile-save` | Save a measured candidate as a tuning profile | `--body` `--confirm-profile-save` | admin | `/rust/optimize` |
| `tuning experiment-cancel` | Cancel a running experiment on an instance | [`--inst`] [`--body`] `--confirm-experiment-cancel` | admin | `/rust/api-explorer` |
| `tuning experiment-rollback` | Roll an instance back from a promoted experiment | [`--inst`] [`--body`] `--confirm-experiment-rollback` | admin | `/rust/api-explorer` |
| `tuning v060-capabilities` | Show the tuning knobs of the qualified llama.cpp release | [`--backend`] | viewer | `/rust/api-explorer` |

`lexi-ctl help tuning` also lists 2 more commands of this topic.

## spec

Speculative decoding: capabilities of an engine build, plans for a model, the benchmark matrix

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `spec capabilities` | Show the speculative decoding an engine build supports | [`--engine-sha256`] | viewer | `/rust/api-explorer` |
| `spec plan` | Plan speculative decoding for a model | `--model` [`--draft`] [`--engine-sha256`] [`--tensor-split`] [`--mode`] | viewer | `/rust/api-explorer` |
| `spec matrix` | Show the speculative decoding benchmark matrix | none | viewer | `/rust/api-explorer` |

## factory

The model factory: plan, check, measure and build model variants

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `factory status` | Show the model factory's jobs and recipes | none | viewer | `/rust/api-explorer` |
| `factory plan` | Plan a model variant build | `--body` | operator | `/rust/api-explorer` |
| `factory check` | Check a factory plan against an instance | [`--inst`] `--body` | operator | `/rust/api-explorer` |
| `factory measure` | Measure a built variant against its reference | `--model` [`--reference`] [`--engine`] [`--device`] [`--chunks`] [`--built-from-path`] `--confirm-measure` | admin | `/rust/api-explorer` |
| `factory start` | Start building the planned model variants | `--body` `--confirm-start` | admin | `/rust/api-explorer` |

## dev

The development pages: source, runs, shaders, object files, images, lexi-dev's tools

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `dev status` | Show a work tree's branch and changed files | `--tree` | admin | `/rust/dev/repository` |
| `dev log` | List a work tree's commits | `--tree` [`--max`] [`--rev`] | admin | `/rust/dev/repository` |
| `dev diff` | Show a work tree's differences | `--tree` [`--from`] [`--staged`] [`--path`] | admin | `/rust/dev/repository` |
| `dev show` | Show one commit | `--tree` [`--rev`] | admin | `/rust/dev/repository` |
| `dev branches` | List a work tree's branches | `--tree` | admin | `/rust/dev/repository` |
| `dev fsck` | Check a repository's objects | `--tree` `--strict` `--confirm-fsck` | admin | `/rust/dev/repository` |
| `dev search` | Search the text of a work tree's files | `--tree` `--q` [`--mode`] [`--case`] [`--max`] [`--glob`] | admin | `/rust/dev/search` |
| `dev files` | Find files of a work tree by name | `--tree` [`--q`] [`--max`] | admin | `/rust/dev/search` |
| `dev runs` | List recorded test, lint and format runs | `--tree` [`--max`] | admin | `/rust/dev/build` |
| `dev run-tests` | Show the tests of one run and their results | `--tree` `--run` | admin | `/rust/dev/build` |
| `dev run-messages` | Show the compiler's messages of one run | `--tree` `--run` [`--level`] | admin | `/rust/dev/build` |
| `dev run-history` | Show how a package's tests went over its runs | `--tree` `--package` [`--max`] | admin | `/rust/dev/build` |
| `dev run-start` | Start a recorded test, lint or format run | `--tree` `--kind` `--package` [`--filter`] `--confirm-run-start` | admin | `/rust/dev/build` |
| `dev check-fmt` | Check the format of a work tree's Rust files | `--tree` [`--path`] | admin | `/rust/dev/build` |
| `dev check-lint` | Check a work tree's Rust files against the source rules | `--tree` [`--path`] | admin | `/rust/dev/build` |
| `dev agent-tasks` | List the agent's recorded tasks | `--tree` | admin | `/rust/dev/agent` |
| `dev agent-task` | Show one of the agent's tasks | `--tree` `--id` | admin | `/rust/dev/agent` |
| `dev agent-transcripts` | List the agent's transcripts | `--tree` | admin | `/rust/dev/agent` |
| `dev agent-transcript` | Read one of the agent's transcripts | `--tree` `--id` [`--q`] [`--from`] [`--max`] | admin | `/rust/dev/agent` |
| `dev agent-evals` | List the agent's evaluations | `--tree` | admin | `/rust/dev/agent` |
| `dev shaders` | List a work tree's shaders | `--tree` [`--dir`] | admin | `/rust/dev/shaders` |
| `dev shader-compile` | Compile a shader and show what the compiler says | `--tree` `--path` [`--opt`] [`--define`] | admin | `/rust/dev/shaders` |
| `dev shader-validate` | Check a compiled shader against the SPIR-V rules | `--tree` `--path` | admin | `/rust/dev/shaders` |
| `dev shader-reflect` | Show a compiled shader's bindings and sizes | `--tree` `--path` | admin | `/rust/dev/shaders` |
| `dev shader-optimize` | Optimize a compiled shader into the tree's scratch folder | `--tree` `--path` [`--preset`] | admin | `/rust/dev/shaders` |
| `dev object-inspect` | Show an object file's headers and sections | `--tree` `--path` | admin | `/rust/dev/objects` |
| `dev object-symbols` | List an object file's symbols | `--tree` `--path` [`--q`] [`--max`] | admin | `/rust/dev/objects` |
| `dev object-addr` | Find the source line of an address | `--tree` `--path` `--addr` | admin | `/rust/dev/objects` |
| `dev image-plan` | Show what an image recipe would build | `--tree` `--recipe` | admin | `/rust/dev/images` |
| `dev image-checks` | List the recorded image checks | `--tree` [`--max`] | admin | `/rust/dev/images` |
| `dev image-check` | Show one image check | `--tree` `--id` | admin | `/rust/dev/images` |
| `dev image-gpt` | Show the partitions of a disk image | `--tree` `--path` | admin | `/rust/dev/images` |
| `dev tools` | List lexi-dev's tools and their commands | none | admin | `/rust/dev/tools` |
| `dev tool-run` | Run one of lexi-dev's commands in a work tree | `--tree` `--family` `--args` [`--stdin-file`] `--confirm-tool-run` | admin | `/rust/dev/tools` |

## gg

Graph Gauntlet, the game the charts carry: leaderboard, runs, scores

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `gg leaderboard` | Show the best runs of Graph Gauntlet, the game the charts carry | [`--track`] | viewer | `/rust/api-explorer` |
| `gg run` | Open a run whose score can be entered | `--confirm-run` | viewer | `/rust/api-explorer` |
| `gg score` | Enter the score of a run | `--run` `--track` `--label` `--meters` `--seconds` `--confirm-score` | viewer | `/rust/api-explorer` |

## benchtools

Benchmark tool jobs (llama-bench, quantize) and the CPU kernel benchmark

| Command | What it does | Options | Role | Page |
| --- | --- | --- | --- | --- |
| `benchtools status` | List benchmark tool jobs, or show one | [`--id`] | viewer | `/rust/bench/tools` |
| `benchtools start` | Start a benchmark tool job on a model | `--kind` `--model` [`--repetitions`] [`--tokens`] [`--depths`] `--confirm-start` | admin | `/rust/bench/tools` |
| `benchtools stop` | Stop a benchmark tool job | `--id` `--confirm-stop` | admin | `/rust/bench/tools` |
| `benchtools kernel` | Show the CPU kernel benchmark's configuration and last result | none | viewer | `/rust/bench/kernel` |
| `benchtools kernel-start` | Run the CPU kernel benchmark with the reviewed configuration | `--configuration` `--confirm-kernel-start` | admin | `/rust/bench/kernel` |
