# Security model and limits

**Outcome:** Operate a development appliance without mistaking a passed test, signed USB image or authenticated Panel for a fully qualified production deployment.

## What each layer is designed to enforce

| Layer | Trust boundary and observable behavior | Limits / operator action |
|---|---|---|
| **UEFI boot** | The image is signed with a development certificate. Unknown keys, altered kernel material and rollback tampering were rejected in VM qualification. | Certificate **must be appended to firmware `db`**; development signing is not production certification. |
| **LexiKernel** | Requires active IOMMU for DMA isolation; verifies hardening state (SMEP, SMAP, write protection, NX), checks supported boot policy and refuses unknown hardware revisions. | Kernel and native GPU features have not all run on physical hardware; missing IOMMU is a refusal, not a warning. |
| **LexiOS** | Boot-time firewall and verified-image executable admission; signed update/rollback decisions and self-test reporting. | Read the self-test and unavailable state; don't infer every service is implemented on both kernels. |
| **LexiPanel** | Authenticated sessions, scrypt passwords, role permissions and scoped API keys; origin/CSRF controls on writes, rate limiting, audit records and content-security restrictions. | Until an administrator is created, enrollment is open to anyone who has the **setup code shown on the machine's own screen**; a browser on the machine itself (loopback) may enroll without it. |
| **Files and tool access** | Home-rooted file manager, protected system folders, sealed password vault and a restricted terminal. Agent execution passes through a policy gate with human approval for selected tools. | Privileged actions require administrator/operator authorization; never assume a model response is itself an authorization. |
| **Model service** | Bounded HTTP/model parsing, verified admission options and refusal of unsafe remote cleartext listeners. | Verify model hashes and any exposed API transport; model content and output are not guaranteed trustworthy. |
| **Updates and recovery** | Signed Ed25519 manifests, bounded inputs, rollback protection, backups and controlled restart/restore paths. | Store backups separately; release media still needs its own validation and qualification. |
| **Diagnostics** | Failed Panel requests and crash evidence are recorded for support diagnosis. | Debug kits exclude credentials by design; review logs before sharing any diagnostic bundle. |

## Cryptography that does not rest on one problem

Since version `990f5c8` (December 5, 2026) LexiSuite is built so that no single broken math problem opens anything,
whether the break comes from quantum computers or from a practical shortcut toward P = NP.

- **Our own implementations, in Rust:** ML-KEM (FIPS 203), ML-DSA (FIPS 204), SLH-DSA (FIPS 205), LMS with HSS
  (SP 800-208), SHA-3 and Shamir secret sharing, every parameter set checked against the official test files and an
  independent implementation.
- **Two signatures everywhere.** A classical signature always has a second one from another family (a lattice
  signature or a hash-based one), and both must verify: system updates, the trust store, provenance, enrollment, image
  identity, licenses, evidence and attestation records, release decisions, fleet remote actions, the Panel's
  certificates and the agent's pairing.
- **Key exchange combines unrelated methods.** LexiSuite's own TLS 1.3 uses the hybrid group with a pre-shared secret
  mixed in, and one session key is derived from several exchanges that share no math. LexiOS's SSH runs the hybrid
  exchange first and its host keys carry a second proof. TLS 1.2 is kept only for outside peers.
- **The boot chain.** LexiKernel requires an SLH-DSA-SHA2-256s signature beside RSA on every owner-signed boot object
  once the owner's key is pinned. PC firmware can check only RSA on the first loader; that link is the firmware's.
- **Secrets at rest.** Vault and password-store keys are wrapped so that one broken algorithm opens nothing; key
  backup is a set of printed shares (3 of 5 by default), checked before use; remote access tokens are authenticated by
  HMAC under a 256-bit key.
- **A channel that rests on no math at all.** The owner's approvals can travel over a one-time pad generated from a
  hardware randomness source with health tests and written to two sticks. Against a one-time pad no computation
  helps, P = NP included.
- **No drift back.** The release gate refuses any new use of RSA or an elliptic curve alone, and the Panel reports
  every algorithm in force.

## Limits on sign-in, setup and connections (version `f13f84e`)

Read from the code of `f13f84e`; these are the numbers the Panel enforces.

| What | Limit |
|---|---|
| **Failed sign-ins, per address** | The fifth failure from one address within 15 minutes starts a wait of one second; each further failure doubles it, up to 15 minutes. An IPv4 address, also one written as an IPv4-mapped address, is counted by itself. |
| **Failed sign-ins, per IPv6 network** | Each failure is also counted for the address's /64 network, whose wait starts at the 64th failure. One host guessing wrong does not lock out its neighbours; a guesser rotating addresses inside one network still meets a limit. |
| **Wrong setup codes** | The fifth wrong code from one address makes that address wait one minute; further wrong codes lengthen the wait, up to 15 minutes. A shared count over all addresses starts at 50 wrong codes and slows only addresses that have themselves entered a wrong code, so a person typing the code from the machine's screen for the first time is always checked. |
| **Connections that have not sent a request** | The Panel and the engine's HTTP server admit a connection before reading anything from it. One address may hold at most 16 connections that have not yet sent a complete request head (behind TLS: not yet finished their handshake), one IPv6 /64 network at most 128, half of the pool of 256. A connection over its share is closed at once. Connections from the machine itself are not counted. |
| **Notification web hooks** | Never delivered to a link-local address (cloud metadata services live there), an unspecified, multicast or broadcast address, or a name that does not resolve. This machine and the local network stay allowed. |
| **Engine key** | The Panel hands a native engine its key in a private file, never on the command line. The file is named after its key, so a launch plan, dry run or preview with another key writes another file and leaves a running engine's key file as it is. |

These limits slow guessing and keep one sender from occupying the service. They do not replace a firewall or a trusted network.

## Local, authenticated operation: safe sequence

1. Verify the archive SHA-256 and choose the right USB target; see [Install from USB](Install-From-USB).
2. If using Secure Boot, append only the development certificate and verify the existing firmware trust entries remain; see [Secure Boot](Secure-Boot). A disk-encryption recovery key may be needed.
3. Connect the machine only to a **trusted, controlled network** during enrollment. Enrollment from another machine requires the **setup code shown on the machine's own screen** ([First Boot](First-Boot)); whoever can read that screen can create the administrator account. Complete enrollment promptly; do not publish the page to a shared or untrusted network.
4. Choose separate strong root and Panel administrator credentials. Sign in, review **Access** roles, token scopes and expiry; revoke unused tokens and avoid using the admin terminal for routine model tasks.
5. Review network and firewall exposure. The USB appliance serves the Panel at **port 8090** on the available network: over HTTPS (TLS 1.3, with `Strict-Transport-Security` for one day) on the Linux entry and on an installed disk, with clear text answered only for the machine itself; in clear text on the **1 LexiKernel** entry. Compare the certificate fingerprint on the console with the browser's before the first login. A developer build has different listener defaults. Do not copy development listen settings onto an internet-facing machine.
6. Prefer verified model sources and hash checks; turn on verified-only admission and consider load-time rehashing when tamper assurance outweighs startup cost.
7. Before an update, test backup/recovery and inspect signing and rollback evidence. Do not bypass a signature or kernel-refusal message to get a device running.

## Why fail-closed matters

- A model with a bad or missing required verification hash should not be admitted under verified-only policy. An unsafe hardware revision should be refused, not treated as compatible.
- A non-administrator must not be given administrator-only setup, terminal or system controls by changing the URL; authorization is enforced by the server, not simply by hiding buttons.
- An untrusted agent request is not a substitute for the human confirmation required by policy-gated tools.
- A revoked or expired scoped token must not be treated as a reusable administrator credential.

On version `3a376f8`, **321 of 389** crate roots forbid `unsafe` and another **9** deny it; 170 of 4,362 Rust files contain `unsafe`, in drivers, hardware paths and FFI boundaries.

## Scope of the claims

- The release key is a **development key**. VM Secure Boot and tamper refusals passed; booting this exact secure image on a physical Secure Boot PC has **not** yet been demonstrated.
- First-boot enrollment from another machine requires the setup code from the machine's screen; a browser on the machine itself does not. Finish setup on a trusted LAN before further operation.
- Native LexiKernel GPU operation is **unproven**: its RDNA3 and Turing drivers are in bring-up and run no shader (see [Hardware](Hardware)).
- TLS support in the native runtime intentionally refuses older-than-1.2 TLS, TLS 1.2 without extended master secret, client certificates and encrypted private keys. These refusals are limits, not interchangeable authentication modes.
- The source is proprietary; the license permits running LexiSuite, not redistributing or modifying its source. See [License](License).

## Security-related controls

| Control | What it enforces / consequence |
|---|---|
| **Secure Boot `db` → Append** | Trusts this development image's owner certificate while retaining existing authorized certificates. |
| **First boot → Complete first-boot setup** | Creates initial privileged accounts; unconfigured access is time-sensitive. |
| **First boot → setup code** | Required from any other machine; read it from the machine's own screen. The fifth wrong code from one address makes that address wait (a minute at first, up to 15 minutes); wrong codes from other addresses do not block a first try. |
| **Access → users / roles / API tokens** | Limits who may operate routes and how long scoped credentials stay valid. |
| **Models → verified-only / hash at load** | Rejects unverified model admission when enabled, with extra load-time hashing cost if requested. |
| **Network → firewall preview/apply/confirm/revert** | Reviews network changes and can roll back unconfirmed operations; avoid locking out remote access. |
| **Diagnostic bundle** | Captures logs and failed requests; review it before transfer. |

See [First Boot](First-Boot), [Troubleshooting](Troubleshooting), [Kernels](Kernels) and [FAQ](FAQ).
