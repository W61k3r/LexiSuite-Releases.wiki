# LexiOS Agentic Development

LexiSuite is the owner's signed framework. LexiOS on Linux and LexiKernel provide a place for local development by people and models, without turning an experimental build into an owner release. Local development is optional. The signed release and its defaults remain the baseline.

## The four levels

| Level | What it contains | Who may change it |
| --- | --- | --- |
| L0 | Release trust keys, rollback floors, recovery path, rules and change ledger | New owner-signed release only; never an agent |
| L1 | Owner-signed kernel, OS, engine, panel and defaults | Owner-signed update path only |
| L2 | Local source patches, rebuilt components and settings beyond the defaults | Local developer authority, through the change pipeline |
| L3 | Allowed live scheduler, memory, power, engine and model tunables | Person or model within rule limits, with recording and rollback |

A machine with no L2 changes and L3 at its defaults is the owner's release. Return to LexiSuite is the intended one-action return to L1, without a network connection, including from recovery. Local authority keys never replace the owner keys.

## Fixed rules

1. No local change to L0. A modified copy of the owner-signed rules is refused.
2. No L2 change skips the pipeline. A person may stop a step.
3. Security-sensitive changes are tier S: boot, update, authentication, sandbox, guard, firewall, cryptography and ledgers. Promotion requires a person and a second factor. A model alone cannot promote them.
4. A model cannot change the rules, its evaluation gates, approval records, ledger or build sandbox. Model adapters, prompts and settings use the self-modification gates.
5. Builds have no network, no keys and no unrelated data; CPU, memory, disk and time have fixed limits.
6. Changes, approvals, refusals and rollbacks are recorded in the hash-chained ledger before taking effect. If the ledger cannot be written, nothing runs.
7. A derived build uses the machine's local authority, never an owner's signature. Its version names the base: `LexiSuite <commit> + <n> local changes`.
8. Failed health checks, exhausted boot attempts, or output comparisons outside tolerance trigger rollback.

## Change pipeline

Propose (identity, intent, patch/settings and components) -> Check (rules and tier) -> Build (isolated, reproducible, output digests) -> Test (component tests, compatibility, VM boot and reference output as applicable) -> Canary (separate candidate and automatic return) -> Approve (tier requirements) -> Promote and watch (health and speed, rollback on regression).

For models changing themselves, held-out quality must remain within the stated margin, speed and memory must remain within budgets, and the gates themselves cannot change. Keep the previous version available for restoration. A faster model or kernel is not automatically a qualified one.

## Warnings and provenance

**Deviation from the owner's work:** an L2 component or nondefault L3 value is present. The warning identifies affected components and change records.

**Deviation from the secure framework:** a tier S change is present or a protection is reduced. The panel requires acknowledgement once per session; acknowledgement is not approval or removal of the warning.

An unexplained installed digest is stronger than either ordinary warning: it matches neither the owner manifest nor a recorded L2 change. Further promotions must stop until it is resolved. The design requires provenance at boot, in the panel header, at `GET /api/system/provenance`, in MCP `get_provenance`, in engine `/health` and in fork bundles. These surfaces depend on the installed agentic-system integrations; their presence must be qualified on the running release.

## Developing on your own machine

After the owner release has installed and qualified the local developer tooling, a host administrator creates the local authority with `lexios-dev init`. Keep its private keys outside the agent's reach. Never place keys or user secrets in a build or patch. `lexios-dev status` reports the protected provenance snapshot, not an independent live audit. Use the panel's approved change pipeline to propose, evaluate and adopt work; these commands cannot promote a change or bypass any rule.

To preserve L2 work independently:

```sh
lexios-dev export > my-local.fork
lexios-dev verify my-local.fork --pin <independently-obtained-fingerprint>
lexios-dev unpack my-local.fork my-local-review --pin <independently-obtained-fingerprint>
```

The fingerprint is the local authority's 64-character lowercase hexadecimal identifier; substitute the actual value, without angle brackets. Export and status need the host administrator. Verify and unpack use the installed first-party crypto verifier and need no private key. Both Ed25519 and SLH-DSA-SHA2 signatures must verify. Without an independently obtained fingerprint, verification establishes integrity under an embedded key, not the identity of the signer. Unpacking only writes review files; it never applies patches or installs components.

The fork contains the base commit, ordered patches, change records, local authority public key, provenance, deviation warnings and the license placeholder. It is a derivation of LexiSuite, not the owner's release. A valid local signature does not establish owner approval, safe operation, permission to redistribute proprietary material, or reproducibility. Review records and patches and repeat the applicable gates on the target system before trusting any resulting build. The owner's terms for independent works are to be supplied by the owner; the placeholder grants no license.

If the hybrid backend or protected provenance publisher is absent, the developer tooling refuses rather than claiming the work is qualified. Do not enable the feature until both are integrated and the sandbox isolation, rollback and qualification checks pass.
