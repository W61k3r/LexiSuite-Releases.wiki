# Panel Network and Access

The access area lets an administrator inspect interfaces, change network addressing with a confirmation checkpoint, review firewall changes before applying them, configure time and services, manage account permissions and credentials, apply branding and license settings, and inspect distribution qualification. Every change remains owned by the existing Panel route; these pages do not execute arbitrary host commands.

## Find the controls

| Capability | Screen | What it does |
| --- | --- | --- |
| Network inventory and DHCP | `/rust/network` | Inspect active interfaces, edit addressing and DNS, preview, apply, then confirm or revert. |
| Firewall | `/rust/system/firewall` | Check owner, preview a candidate policy, apply it with an automatic revert deadline, then confirm or revert. |
| Time and services | `/rust/system/time`, `/rust/system/services` | Review clock and synchronization; inspect and operate managed instance services. |
| Users and roles | `/rust/access` | Inspect the authentication mode, account roles, instance permissions and compatibility keys. |
| Scoped client credentials | `/rust/access/automation` | Create, list, rotate and revoke automation tokens. Only create and rotate responses show new secrets. |
| Limited user | `/rust/access/limited-user` | Create a read-only user with no instance-control permissions. |
| Verification and layout | `/rust/access/settings` | Control verified-only model visibility and optional multi-server navigation. |
| Branding and commercial license | `/rust/system/branding`, `/rust/appliance/license` | Use validated branding and license owner controls. |
| Distribution readiness | `/rust/access/qualification` | Inspect installation, security and qualification owner reports; these are read-only reports. |
| Guided actions | `/rust/access/guides` | Run one reviewed action at a time and inspect its owner evidence. |

## Safely change network or firewall access

1. Open **Network interfaces** at `/rust/network`. Inspect the active interface and network owner; there is no private-address-only restriction.
2. **Save network profile** stores a host tuning profile without applying it. **Delete network profile** removes only the saved profile, after confirmation. **Trial network tuning** and **Measure network tuning** submit reviewed, temporary tuning requests; neither implies that a performance gain has been demonstrated.
3. For **DHCP addressing**, review whether automatic addressing is appropriate. Use the addressing editor's **Preview** before **Apply network profile**. Reconnect before **Confirm network profile**; otherwise use **Revert network profile** or let the checkpoint restore the prior configuration.
4. Open **Firewall status** at `/rust/system/firewall`. If the policy belongs to another manager, the host firewall editor will refuse to claim it. A separate appliance firewall owner is used on LexiOS.
5. Use **Preview firewall rules** to inspect the generated policy difference. Review the allowed Panel source networks and TCP port carefully. Preview does not modify the host.
6. Use **Apply reviewed firewall rules** only after acknowledging possible lockout. The host owner requires the exact preview plan token; a pending transaction carries an automatic revert deadline.
7. Open a fresh Panel connection from the intended network. **Confirm firewall rules** before the deadline only after checking connectivity. If it fails, use **Revert firewall rules** or allow automatic restoration.
8. The guided version is **Open access safely with a firewall preview** at `/rust/access/guides/access.firewall-safe-exposure`: **Inspect firewall owner**, **Preview policy difference**, **Apply after confirming lockout risk**, **Confirm only after reconnecting**. The guide accepts a complete, reviewed policy JSON exported from the host firewall editor. The owner still checks its schema and state.

Do not treat a successful preview as permission to bypass an external firewall manager, or a successful apply as proof that remote connectivity works.

Host addressing and the network status use the Panel's system helper. Until an administrator has granted it, the
page says so and names the one command to run in a terminal, `sudo /usr/local/bin/lexipanel-installer grant --level
admin`; the same text is on [Storage](Panel-Storage-Backup-Updates).

## HTTPS on port 8090 (new in `f13f84e`)

On the **2 LexiOS on Linux 7.4** boot entry and on a disk installed from the image, the Panel serves **HTTPS by itself** on port 8090. A TLS 1.3 front end holds the public socket and passes each connection to the Panel inside the machine:

| Who connects | What happens |
|---|---|
| A browser or client over TLS | The TLS handshake completes, and the request reaches the Panel. Every answer carries `Strict-Transport-Security: max-age=86400` (one day). |
| A clear-text request from the machine itself | It is answered as before (health checks, the console, local tools). |
| A clear-text request from another host | It gets a redirect to `https://` and is closed. Nothing of it reaches the Panel. |

**Check the certificate once.** The Panel makes its own certificate, so the browser warns on the first visit. The machine's console shows the address (`LexiPanel setup: https://<address>:8090/setup` before enrollment, `LexiPanel: https://<address>:8090/` after it). Below the address it prints the line `Certificate SHA-256 (compare with the browser's warning):` and the fingerprint in two rows of colon-separated pairs. Accept the certificate only if the browser shows the same fingerprint.

**A new address, a new certificate.** When the machine has an IPv4 address that the Panel's own certificate does not name, the Panel makes a new certificate at its next start. The new certificate still names the addresses the old one named, so a machine that moves between networks settles on one certificate. The console shows the new fingerprint.

**Your own certificate.** Start the Panel with `LEXI_TLS_CERT` and `LEXI_TLS_KEY`, both set, both paths. A certificate you supply is never replaced. Setting only one of the two is refused. If the certificate file holds intermediate certificates after the leaf, the Panel presents the whole chain in the file's order (since `f13f84e`; before, only the leaf was sent).

**Limits before sign-in (since `f13f84e`).** One address may hold at most 16 connections that have not finished their TLS handshake or sent a complete request, and one IPv6 /64 network at most 128; connections from the machine itself are not counted. Failed sign-ins are counted per address (the fifth within 15 minutes starts a wait that doubles up to 15 minutes) and, for IPv6, also per /64 network (from the 64th failure). The numbers are on [Security](Security).

**Other machines and entries.** A Panel started by hand serves TLS when `LEXI_TLS=1` is set or a certificate and key are given. Without TLS, a Panel listening on another address than the machine itself refuses to start in clear text unless multi-user sign-in is on and `LEXI_ALLOW_PLAINTEXT_LAN=1` is set. Use that only on an isolated network. The **1 LexiKernel** entry of this version starts the Panel with `LEXI_ALLOW_PLAINTEXT_LAN=1`, in clear text on the local network.

**Behind a reverse proxy.** Turn on multi-user sign-in before a proxy on the same machine passes other people's requests to the Panel, and let the proxy send the visitor's address and the host name the visitor asked for; in nginx: `proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;` and `proxy_set_header Host $http_host;`.

## Native account and security settings

On `/rust/access`, **Access roles** shows the current authentication mode and signed-in role. The **Users** card provides **Create account**, **Save account changes**, and **Delete account**, with type and instance permissions validated by the existing account owner. Only the local root account may manage protected administrators; a regular administrator cannot override that restriction. The **API keys** card offers **Create key**, **Create scoped key**, and **Revoke** through native forms. Revoke and delete require explicit confirmation. The key is shown only in the immediate creation result.

**Result vault status** shows whether the result vault is configured, writing encrypted records, or unlocked. Use **Enable result vault**, **Unlock result vault**, **Lock result vault**, **Encrypt existing results**, and **Disable result vault** from the native page. Save recovery material before enabling encryption: existing sealed results cannot be recovered without it.

**Back up the vault's keys as shares (new in `990f5c8`, December 5, 2026).** The result vault encrypts finished results (Compare
runs, qualification records, optimizer and Bench runs) so that a copied disk does not give them away. Reading them
needs the vault's passphrase or key file; lose both and the results are gone. A key backup protects against that.
It splits the vault's keys into *shares*: several printable pieces of text, of which a chosen number together open
the vault again, while fewer than that number reveal nothing. Example: make 5 shares, any 3 of which restore the
vault; give them to five people or keep them in five places, so losing two still leaves a way back in.

1. On **System → Users & access**, under **Result vault**, unlock the vault.
2. Set **Shares needed** (default 3) and **Shares to make** (default 5; 2 to 16, and at least as many as are
   needed), tick the confirmation and choose **Back up keys as shares**.
3. The shares are shown once, with the *set* (which backup they belong to) and a *check key*. Nothing is stored on
   the machine: print or copy each share to a different holder, and keep the set and the check key apart from the
   shares.
4. If the passphrase or key file is lost, paste the shares (one per line), the set and the check key into the form
   below it and choose **Open vault from shares**.
5. On a new installation, where no vault exists yet, the same place offers **Restore vault from backup**: paste the
   shares, the set and the check key, and choose a new passphrase (12 characters or more) or a new key file for this
   machine.

A vault made by an earlier version has no key backup yet. While it is unlocked the page offers **Upgrade vault**,
which adds what a backup is made from; nothing already stored is changed, and if anything goes wrong the vault is
left as it was. The routes are `POST /api/vault/backup`, `POST /api/vault/restore` and `POST /api/vault/upgrade`.

At `/rust/access/settings`, **Model verification policy** reports whether unverified models are hidden. **Set model verification** changes only library visibility, without deleting files. **Panel layout** changes whether the multi-server navigation section is shown; it does not join or leave a fleet. Changes require an administrator and a confirmation checkbox.

A viewer can inspect their access mode but cannot see or submit account, credential, vault, model-verification, layout, networking or firewall mutation forms. The native pages use standard form submission and display owner responses; no browser scripting is required for these operations.

## Give a client a scoped credential, then rotate it

1. Open `/rust/access/automation`. Under **Create client token**, supply **Account owner**, **Client label (up to 64 characters)**, **Role**, **Route-family scopes (comma-separated)** and **Expires after days (1–3650)**. Prefer a read-only role and only the route families the client needs.
2. Select **Create scoped token**. The response presents the secret once; copy it directly to the client’s protected credential store. The **Issued automation tokens** inventory displays identifiers, scopes, roles and expiration, not secrets or hashes.
3. At a planned client cutover, open **Rotate client token**, enter **Existing token ID**, choose **New expiry in days**, check the confirmation and select **Rotate token**. The previous secret becomes invalid immediately. Update the client with the newly displayed secret.
4. For a credential no longer needed, use **Revoke client token**, **Existing token ID**, and the confirmation; its requests will then fail.
5. The guided version is **Issue and later rotate a client token** at `/rust/access/guides/access.client-token`: **Review existing tokens**, **Create client credential**, **Rotate on the client cutover**. A create-step undo revokes its token; rotating cannot restore the previous secret.

The new scoped-token API uses `/api/tokens/create`, `/api/tokens/list`, `/api/tokens/rotate` and `/api/tokens/revoke`. Credentials do not grant greater authority than their owner; they cannot administer other credentials.

## Add a least-privilege user

1. On `/rust/access`, inspect **Access roles** and current users. Open `/rust/access/limited-user`.
2. In **Create read-only account**, enter **User name** and **Initial password** (at least ten characters), then check the confirmation before **Create limited user**.
3. The owner sets `role` to `viewer`, `instance_control` to `false`, and `instances` to an empty list. Return to **Instance permissions** to inspect assignments; change them only if explicitly required.
4. The guided version is **Add a user with limited permissions** at `/rust/access/guides/access.limited-user`: **Review account policy** and **Create read-only user**. Until an account is relied on, the guide offers a delete undo through the same account owner.

Read-only users cannot issue or rotate tokens, change the firewall, or create accounts through the access forms.

Accounts and the sign-in mode are changed by an administrator who is signed in with name and password, not with an API key. The last account cannot be deleted, and the last person's account cannot be changed into an API account: make another account first.

An API key makes, rotates and revokes only keys of its own account, with its own role or less, and what it makes or
rotates ends when that key ends at the latest; the answer and the page say so. For a longer time, or for the keys of
another account, sign in with name and password. In a terminal that is `lexi-ctl --sign-in NAME` before the command.

## Paired devices

**System > Network > Paired devices** (`/rust/agent/pairing`) says whether LexiAgent devices can pair with this Panel,
lists what pairing needs and names the next step. It shows a pairing code, revokes a device, installs a pad volume and
takes in a signed LexiAgent release for the devices. From a terminal: `lexi-ctl pairing state`.

**Pairing starts only after this machine's TPM has passed `lexi-tpm-anchor qualify`.** Without the owner's setting pairing is
off and the Panel works as before. When something is missing, the page and `lexi-ctl pairing state` name it, no device can
connect, and the rest of the Panel keeps working.

What pairing needs, in this order (`lexi-tpm-anchor --help` and `lexi pairing --help` list the commands):

1. A TPM 2.0 chip, turned on in the firmware setup. Linux shows it as `/dev/tpmrm0`.
2. The chip's identity: a salt key at `0x81010020` and a pin file in `/etc/lexios/tpm-pins`. As root, once:
   `lexi-tpm-anchor enroll /dev/tpmrm0 0x01500084`. If the TPM has an owner password, add the name of a file that holds it
   (mode 0600, no line end). A key or pin file that is there and differs is refused and left alone.
3. Two private folders for the Panel's service, named in `LEXI_TPM_STATE_DIR` and `LEXI_TPM_AUTH_DIR`.
4. An index in the TPM, made by `lexi-tpm-anchor provision`. It needs the TPM's platform password, which many computers
   lock before Linux starts.
5. The check: `lexi-tpm-anchor qualify /dev/tpmrm0 0x01500084`. The Panel accepts the chip only after this check has
   passed on the same chip, firmware and index.
6. The Panel folder: `lexi pairing setup ADMINISTRATOR IP:PORT NAME` in a local terminal, as the account the Panel runs as,
   with the Panel stopped. It writes the setting below, `pairing.lock`, `pairing-checkpoints` and the four files of
   `pairing-keys`, and prints the pin of the new certificate. It never changes a file that is there. The certificate is good
   for ten years. To replace it, unpair the devices, stop the Panel, move `pairing-keys` and `pairing-startup.json` away, run the
   command again, and enroll and pair each device with the new `suite-chain.pem`.
7. The device registry: `lexi pairing provision-registry` in a local terminal, once. Then start the Panel again.

On the device, the first five steps are the same with index `0x01500083` and the account of the person. Then, with
`lexi-agent features on pairing` and the Panel's `pairing-keys/suite-chain.pem` copied over: `lexi-agent enroll suite-chain.pem
NAME`. It prints the certificate's pin; compare it with the one the Panel printed. `suite-chain.pem` holds no secret; never copy
the other three files. After that, `lexi-agent pair https://IP:PORT`.

The setting is `pairing-startup.json`, mode 0600, owned by the account the Panel runs as:

```json
{
  "enabled": true,
  "owner": "root",
  "tpm_device": "/dev/tpmrm0",
  "tpm_index_base": 22020228,
  "address": "192.0.2.10:8445",
  "tls_name": "panel.example",
  "gateway_host": "panel.example",
  "gateway_address": "192.0.2.10:8445",
  "gateway_pin": "64 hexadecimal digits"
}
```

`owner` is an administrator of the Panel. `address` is where devices connect. `gateway_host` and `gateway_address` repeat
`tls_name` and `address`, and `gateway_pin` is the SHA-256 of the first certificate in `suite-chain.pem`; `lexi pairing setup`
writes them so. They are for the Panel's models over the pairing link, which this version does not offer yet: LexiAgent
refuses `--model-route paired`, and the Panel gives no device access to its models. For a model on another machine use
`lexi-agent --endpoint https://HOST:PORT/v1 --endpoint-pin HEX`.
`22020228` is index `0x01500084`; LexiAgent uses `0x01500083`. Give each service its own index. Optional fields: `release_keys`, `pad_store_root` and `pad_volume_root`.

## Time, services, identity and distribution

Open **Clock and time zone** at `/rust/system/time` to see synchronization status before **Change time settings**. Open **Managed services** at `/rust/system/services` to inspect the actual instance service state and use its existing start, stop or restart controls with the correct role. Open **Host permissions** at `/rust/system` to preview privileged helper permissions before any authorized fix. **White-label branding**, **Brand license**, and **Commercial license** each delegate to the existing validated owners; supplying a receipt is not itself proof of an entitlement.

At `/rust/access/qualification`, **Distribution install plan** displays package prerequisites, **Distribution security** displays security/network prerequisites, and **Security qualification** reports redacted checks and blockers. These reports do not install packages, change firewall rules, prove a live boot or authorize a release. The existing detailed `/rust/distro` and `/rust/distro/security` screens remain available.

## Control reference

The control names and single-sentence help descriptions below are the access registry entries. Screens use the paths shown in the table above; native help markers expose the same text beside relevant controls.

| Control | Tooltip | Native page | Owner routes |
| --- | --- | --- | --- |
| **Save network profile** | Saves a reviewed host tuning profile without applying it to a live interface. | `/rust/network` | `POST /api/network/profiles/save` |
| **Delete network profile** | Removes a saved network tuning profile but does not change the live interface. | `/rust/network` | `POST /api/network/profiles/delete` |
| **Trial network tuning** | Runs a temporary reversible tuning trial with safety checks before any recommendation. | `/rust/network` | `POST /api/network/tuning/trial` |
| **Measure network tuning** | Measures transfer and inference performance before recommending an interface adjustment. | `/rust/network` | `POST /api/network/tuning/run` |
| **Result vault status** | Shows whether completed results are encrypted and whether the private key is unlocked. | `/rust/access` | `GET /api/vault` |
| **Enable result vault** | Enables encryption of future finished results; losing recovery keys prevents decryption. | `/rust/access` | `POST /api/vault/enable` |
| **Unlock result vault** | Unlocks the private key in memory so authorized results can be read. | `/rust/access` | `POST /api/vault/unlock` |
| **Lock result vault** | Forgets the in-memory private key without destroying encrypted records. | `/rust/access` | `POST /api/vault/lock` |
| **Encrypt existing results** | Encrypts eligible finished result records with the configured vault public key. | `/rust/access` | `POST /api/vault/seal-existing` |
| **Disable result vault** | Stops encrypting new results; records already encrypted remain protected. | `/rust/access` | `POST /api/vault/disable` |
| **Model verification policy** | Shows whether models without verified hashes are hidden from the library. | `/rust/access/settings` | `GET /api/library/security` |
| **Set model verification** | Enables or disables verified-only visibility without deleting any stored model files. | `/rust/access/settings` | `POST /api/library/security` |
| **Panel layout** | Controls visibility of multi-server navigation without changing fleet membership. | `/rust/access/settings` | Native layout owner |
| **Network interfaces** | Shows detected interfaces and current addressing without restricting which networks you may use. | `/rust/network` | `GET /api/network/inventory` |
| **DHCP addressing** | Previews automatic addressing and DNS changes before applying them with a rollback checkpoint. | `/rust/network` | `GET /api/system/network/addressing`, `POST /api/system/network/addressing/preview` |
| **Apply network profile** | Applies the reviewed network profile and starts a confirmation deadline to prevent permanent lockout. | `/rust/network` | `POST /api/system/network/addressing/apply` |
| **Confirm network profile** | Keeps a pending network change after you have verified connectivity. | `/rust/network` | `POST /api/system/network/addressing/confirm` |
| **Revert network profile** | Restores the previous network configuration while the checkpoint remains active. | `/rust/network` | `POST /api/system/network/addressing/revert` |
| **Firewall status** | Displays the firewall owner and pending changes; external managers cannot be silently overwritten. | `/rust/system/firewall` | `GET /api/system/firewall`, `GET /api/appliance/firewall` |
| **Preview firewall rules** | Shows a ruleset difference before any firewall change is made. | `/rust/system/firewall` | `POST /api/system/firewall/preview` |
| **Apply reviewed firewall rules** | Applies only the reviewed policy and starts automatic reversion unless it is confirmed. | `/rust/system/firewall` | `POST /api/system/firewall/apply` |
| **Confirm firewall rules** | Keeps firewall changes only after access to the Panel has been verified. | `/rust/system/firewall` | `POST /api/system/firewall/confirm` |
| **Revert firewall rules** | Restores the earlier owned ruleset during an active firewall transaction. | `/rust/system/firewall` | `POST /api/system/firewall/revert` |
| **Clock and time zone** | Displays the current time zone, synchronization state and supported time controls. | `/rust/system/time` | `GET /api/system/time` |
| **Change time settings** | Changes a time zone or synchronization setting only after explicit confirmation. | `/rust/system/time` | `POST /api/system/time/set` |
| **Managed services** | Shows actual instance service states and their start, stop and restart controls. | `/rust/system/services` | `GET /api/instances`, `POST /api/start`, `POST /api/stop`, `POST /api/restart` |
| **Access roles** | Displays the current authentication mode, signed-in role and accessible account inventory. | `/rust/access` | `GET /api/auth` |
| **Create limited user** | Creates a user without instance-control privileges unless you explicitly grant them. | `/rust/access` | `POST /api/auth/users` |
| **Delete user** | Removes a selected account only when its security restrictions permit deletion. | `/rust/access` | `POST /api/auth/users/delete` |
| **Instance permissions** | Limits a user to selected instances and controls whether they may operate those instances. | `/rust/access` | `POST /api/auth/users` |
| **Authentication mode** | Changes between single-user and multi-user authentication after a deliberate confirmation. | `/rust/access` | `POST /api/auth/mode` |
| **Create scoped token** | Creates a client token with a limited role, route-family scope and expiry; the secret appears only once. | `/rust/access/automation` | `POST /api/tokens/create` |
| **List scoped tokens** | Lists token identifiers, scopes and expiry without revealing their secrets or hashes. | `/rust/access/automation` | `GET /api/tokens/list` |
| **Rotate scoped token** | Replaces a client's token secret immediately and invalidates its previous value. | `/rust/access/automation` | `POST /api/tokens/rotate` |
| **Revoke scoped token** | Permanently invalidates one selected client token. | `/rust/access/automation` | `POST /api/tokens/revoke` |
| **Legacy API keys** | Shows existing API-key management for compatibility; scoped tokens are preferred for new clients. | `/rust/access` | `POST /api/auth/keys/create`, `POST /api/auth/keys/revoke` |
| **Host permissions** | Reviews the host helper permission plan before asking for an administrator credential to apply it. | `/rust/system` | `POST /api/permissions/preview`, `POST /api/permissions/fix` |
| **White-label branding** | Updates visible Panel branding through the existing brand owner. | `/rust/system/branding` | `GET /api/brand`, `POST /api/brand/update`, `POST /api/brand/asset` |
| **Brand license** | Installs or removes a validated branding license through the brand owner. | `/rust/system/branding` | `POST /api/brand/license`, `POST /api/brand/license/remove` |
| **Commercial license** | Shows license mode and receipt workflows without treating an unverified receipt as a valid entitlement. | `/rust/appliance/license` | `GET /api/appliance/license/status`, `POST /api/appliance/license/mode`, `POST /api/appliance/license/receipt`, `POST /api/appliance/license/recover` |
| **Distribution install plan** | Displays detected package prerequisites without executing host installation commands. | `/rust/access/qualification` | `GET /api/distro/install` |
| **Distribution security** | Displays host security and network prerequisites without changing security policy. | `/rust/access/qualification` | `GET /api/distro/security` |
| **Security qualification** | Shows redacted owner qualification checks and blockers; a report is not a deployment approval. | `/rust/access/qualification` | `GET /api/distro/security/qualification` |

## Related guides

See [Panel Instances](Panel-Instances) for instance control and service effects, [Panel Storage Backup Updates](Panel-Storage-Backup-Updates) for recovery before disruptive host work, and [Panel LexiOS and Secure Boot](Panel-LexiOS-and-Secure-Boot) for appliance boot and trust qualification.
