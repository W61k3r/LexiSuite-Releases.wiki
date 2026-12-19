# LexiEngine Network Access

LexiEngine listens on loopback (127.0.0.1) by default. An address that is not loopback (`--host 0.0.0.0`, or a LAN
address) never stops the start; what the engine does depends on the options given with it:

- With TLS (`--tls-cert`/`--tls-key`, or `--tls-auto`): it serves TLS on that address.
- Without TLS, with an API key the engine accepts (for example `--api-key-file`): every route, health and metrics
  included, needs the key, and the start log warns that the traffic is not encrypted. `--allow-cleartext-lan` asks
  for this mode by name; it needs `--api-key` or `--api-key-file` and cannot be combined with TLS.
- Without TLS and without a key: it serves plain HTTP open to that network, and the start log says so in a warning
  line before the model loads (`listening on ... with plain HTTP and NO API KEY`). Set a key or listen on 127.0.0.1.

A remote client has three explicit transport choices. The choices apply to the native single-model serving entry point (including its composed image and media routes).

## TLS in the engine

Provide a server certificate chain in PEM format and its matching PKCS#8 private key, then choose an address reachable from the client:

```sh
lexi-engine serve -m MODEL.gguf --host 0.0.0.0 --port 8081 \
    --tls-cert engine-cert.pem --tls-key engine-key.pem
```

Use an HTTPS base URL in the client. Trust the issuing CA or explicitly trust the certificate. The server authenticates its certificate to clients; **TLS alone does not authenticate each API client**. If clients should also be authenticated, add `--api-key` or `--api-key-file` and send an `Authorization: Bearer ...` header or `X-API-Key` header.

The TLS key file must be regular, must not be a symlink, and must be owner-readable and inaccessible to other users on Unix systems. The server validates both files and their matching key **before binding**. Invalid or incomplete credentials refuse startup; one TLS flag without the other is an error. TLS traffic terminates in the engine using the first-party TLS state machine, then passes to the engine's existing bounded HTTP/1.1 router via a loopback-only internal transport. Clients must use HTTPS on the configured listener, not HTTP.

**Current restriction:** the implemented server-side handshake supports **TLS 1.3 only**. It rejects TLS 1.1 and TLS 1.2 handshakes, including TLS 1.2 clients that omit extended master secret. Client-side TLS 1.2 support in the shared TLS crate is a separate feature.

## Secure link between LexiAgent and LexiEngine (optional)

When LexiAgent on one machine uses a LexiEngine on another, the two can talk over a link that both ends of LexiSuite
build themselves. It is optional: an engine serves it only when started with `--tls-auto`, and nothing else changes
for other clients of other engines.

What the link is:

- **TLS 1.3 only**, in LexiSuite's own implementation. Older protocol versions are not offered.
- **Hybrid post-quantum key exchange only** (X25519MLKEM768). The session key is safe unless both the classical and
  the post-quantum part are broken, which also covers traffic that is recorded today and attacked later.
- **A second, hash-based signature** (SLH-DSA) on the engine's certificate beside the ordinary one.
- **Trust by pin, not by certificate authority.** The engine makes its own identity once. The agent accepts exactly
  that identity and no other; public certificate authorities play no part, so a certificate issued by someone else
  for the same name is refused.
- **The API key travels inside the tunnel**, and only after the pin has matched.

On the engine machine:

```
lexi-engine ... --host 0.0.0.0 --port 8443 --api-key-file KEYFILE --tls-auto ~/.config/lexiengine/tls
```

The first start makes the identity in that folder (the key file is readable by its owner only) and every later start
reuses it, so the pin stays the same. The start log prints the pin and the matching agent options:

```
lexi-engine: TLS 1.3 with X25519MLKEM768 required, certificate pin <64 hex digits> (new); agent: lexi-agent --endpoint https://HOST:PORT/v1 --endpoint-pin <64 hex digits>
```

On the agent machine, use those two options (or `model_endpoint` and `model_endpoint_pin` in the person's own
`config.json`; a project folder cannot set them):

```
lexi-agent --endpoint https://ENGINE-HOST:8443/v1 --endpoint-pin <64 hex digits> run "..."
```

When the engine also has a key (`--api-key-file FILE`), put the key on the first line of a file on the agent machine
that only its owner can read (`chmod 600`), outside the folder the agent works in, and add
`--model-key-file /path/to/engine.key` (or `model_key_file` in `config.json`). The key is sent only inside this link
and never appears in the session record or output. Plain `http://` to another machine is refused, with or without a
key.

A wrong pin, a missing pin, or an engine that does not offer the hybrid exchange each stop the connection with one
line that names the fix. To give an engine a new identity, move its `--tls-auto` folder aside and start it again; the
new pin then has to be given to its agents.

Who can use it: LexiAgent. An engine started with `--tls-auto` does not accept ordinary OpenAI-style clients, which
do not speak this link; serve those from an engine started with `--tls-cert`/`--tls-key` or the keyed LAN mode below.
`--tls-auto` cannot be combined with either of those on the same engine.

## Authenticated cleartext LAN

For clients that require plain HTTP on a trusted private network, opt in **and** supply an API credential explicitly:

```sh
lexi-engine serve -m MODEL.gguf --host 0.0.0.0 --port 8081 \
    --allow-cleartext-lan --api-key-file engine-api-keys.txt
```

The key file is a private, non-symlink UTF-8 file with one validated key per line. `--api-key` is also accepted, but a file avoids publishing secrets in a process argument list. A key supplied only through an environment variable or unrelated decision credentials is insufficient to activate cleartext LAN mode; an explicit `--api-key` or `--api-key-file` is required. The server refuses empty/invalid keys.

All registered endpoints are protected in this mode, including `/health`, `/v1/health`, `/version`, `/ping`, `/metrics`, and CORS preflight requests. Missing or incorrect keys receive HTTP `401 Unauthorized`. Normal loopback mode keeps existing health behavior. `--allow-cleartext-lan` cannot be combined with `--tls-cert`/`--tls-key`.

**Plain HTTP provides no confidentiality or integrity against network eavesdropping or interception.** The startup log emits a one-line warning that LAN traffic is unencrypted. Use this option only within a network where the consequences of exposed prompts, responses, and API keys are understood. TLS is the preferred mode for remote access.

## Operational notes

- The `--host`, `--bind`, and `--port` options retain their existing address selection and duplicate-address behavior; all public sockets are bound before serving.
- TLS currently uses HTTP/1.1, not HTTP/2. Use a valid server certificate and configure the client to verify it.
- Authentication is scoped to the configured instance. An API key for one service does not automatically grant access to another.
- A private ephemeral loopback port is created for the TLS-to-HTTP transport. Local processes on the same host can access the loopback HTTP transport while the TLS listener is active; enforce host-local trust accordingly.
- The Panel's instance-launch code is unchanged; it can forward the new engine command-line flags when its own control is wired.
- Hardware and external-client interoperability still require testing on the target system. The provided TLS tests use in-memory Unix socket pairs rather than physical or LAN networking.
