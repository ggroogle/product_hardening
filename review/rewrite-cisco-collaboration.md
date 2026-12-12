# Rewrite log: Cisco collaboration product pages (December 2026 format)

Date: 2026-12-12. Scope: condense six pages in `guide/content/products/` to the terse format of `cisco-catalyst-standalone.md` / `cisco-catalyst-center.md` (STYLE.md, "Page format (December 2026 redesign…)").
Originals were backed up to the session scratchpad before editing. build.py was not run.

Applied to all six files:
- Front matter unchanged; every internal link (`current-threats-cisco.html#collaboration`, `add-ons-cisco.html#backup-assure`, `cisco-unified-cm.html`, `cisco-calling-edge.html`) and every `::: sources` link is unchanged (checked by diffing the link sets).
- Groups renamed to Patch / Admin access / Hardening / Monitoring, plus Toll fraud (UCM, DI, Webex Calling, edge), Sign-in (Webex Calling), Call flows and Customer data (Contact Center).
- "Why" sentences were cut unless the reason is itself useful to the reader (e.g. "Toll fraud usually runs overnight and at weekends" kept, because it sets the alert window).
- No Essential Eight mappings existed in these pages, so there was nothing to shorten.
- None of the pages had a `::: warning`, and none was added.

## Control counts

| File | Before | After | Changes |
|---|---|---|---|
| cisco-unified-cm.md | 21 | 20 | 1 merge |
| cisco-webex-calling.md | 20 | 19 | 1 merge |
| cisco-dedicated-instance.md | 21 | 21 | `::: note` folded into a control |
| cisco-contact-center.md | 20 | 20 | none |
| cisco-video-devices.md | 19 | 19 | none |
| cisco-calling-edge.md | 21 | 21 | none (edge group split into Admin access + Hardening) |
| **Total** | **122** | **120** | |

### Merges and removals
- **cisco-unified-cm.md:** merged "Upgrade Unified CM, Unity Connection and IM and Presence to a supported SU" with "Replace releases past end of software maintenance". Both say "run a release Cisco still patches". The merged line keeps both facts.
- **cisco-webex-calling.md:** merged "Keep international and premium calls blocked by default" with "Allow international calls only for users who need them". They are one default-deny control with exceptions. The merged line keeps "blocked by default in outgoing call permissions", the org/location check, and the Allow / Block / Authorization Code / Auto-transfer options.
- **cisco-dedicated-instance.md:** the `::: note` "Don't scan Dedicated Instance for vulnerabilities" is now folded into the ownership control: "Cisco … owns its vulnerability management; partners and customers aren't permitted to scan it."
- No controls removed.

### Moves (no content change)
- UCM and DI: the "Disable the PC port" control moved to Hardening. In UCM, "Encrypt signalling and media" also moved to Hardening.
- DI: the network-limit and trunk TLS/SRTP controls moved from "Ownership and connectivity" to Hardening.
- Edge: "Replace the default admin" and "Allow admin pages only from management networks" are now in their own Admin access group.

## Added commands and paths (expert review needed)

10 unique additions; 12 occurrences, because two are repeated on the DI page.

### Unified CM / Dedicated Instance
I could not check these in Cisco docs: cisco.com returned a bot-block stub to direct fetches, and I didn't spend web search on them. They are based on my working knowledge of the Unified CM admin UI and CLI, which I'm confident of. Please confirm them against the Release 15 security/admin guides.
1. `User Management > User Settings > Credential Policy` (UCM, "Lock accounts after failed logins").
2. `utils ctl set-cluster mixed-mode` (UCM, encryption control): the tokenless CLI command to enable mixed mode (since 10.0).
3. `System > Service Parameters > Cisco CallManager` (UCM and DI, off-net transfer and conference block): where `Block OffNet to OffNet Transfer` and `Drop Ad Hoc Conference` live (clusterwide parameters).
4. `System > Cisco Unified CM`: tick `Auto-registration Disabled on this Cisco Unified Communications Manager` (UCM and DI, auto-registration control).
   - DI caveat: please confirm that Dedicated Instance customers or partners have admin rights to Service Parameters and the Cisco Unified CM page. If Cisco manages these settings in DI, remove additions 3 and 4 from the DI page.

### RoomOS video devices
Checked against the Cisco Board, Desk, and Room Series API Reference Guide, RoomOS 26.2 (D15556.01, the same PDF cited in the page's sources). I used a text extraction of it that was already in the session scratchpad.
5. `UserInterface SettingsMenu Mode: Locked` (default `Unlocked`). The original said `SettingsMenu Mode`. The guide says: "Locked: You must sign in with an administrator's username and passphrase to access Device settings."
6. `NetworkServices HTTP Mode: Off` or `HTTPS`. The original said `HTTP Mode`. Value space: `HTTP+HTTPS/HTTPS/Off`.
7. `NetworkServices SSH Mode: Off` (default `On`). The original said `SSH Mode`. Value space `Off/On`, default `On`. The default is a new fact, added because it tells readers they must act.
8. `NetworkServices SNMP Mode: Off`. The original said `SNMP Mode`. Value space `Off/ReadOnly/ReadWrite`; default `Off`.
9. `Conference AutoAnswer Mode: Off`. The original said `AutoAnswer`. The guide confirms the default is `Off`.
10. `SIP ListenPort: Off`. The original said the same, without the `xConfiguration` prefix. The guide says: "SIP ListenPort should be Off when the device is registered to a SIP Proxy."

The scope line now says these are `xConfiguration` paths. The original said "Setting names come from the RoomOS API".

## Possible errors in the originals (flagged, not fixed)
- **Video, factory reset:** "Factory reset devices before reuse or disposal. Remove credentials, certificates and configuration first." A factory reset itself removes these, so "first" reads as a manual step before the reset. I kept the original wording. Suggest: "Factory reset before reuse or disposal; this removes credentials, certificates and configuration."
- **Webex Calling, MFA:** "Control Hub supports mandatory MFA; enforce it at your identity provider." This mixes Webex-native MFA with IdP-enforced MFA under SSO. Under SSO, the IdP enforces MFA; Control Hub's own MFA setting applies to non-SSO sign-in. Worth clarifying. Kept as-is.
- **UCM, backup:** the DRS/Backup Assure control lists UCCX, which isn't in this page's scope (UCM, Unity Connection, IM and Presence). The statement isn't wrong, but UCCX may belong on a contact-centre page. Kept.
- **UCM / DI, auto-registration:** auto-registration is, I believe, disabled by default on new Unified CM installs. I haven't checked this, so I didn't add it. If confirmed, the control could read "keep auto-registration disabled".
- **Edge, Patch group:** "Upgrade Expressway to a supported, fixed release" and "Check every edge node against Cisco security advisories" nearly overlap. I kept both because the second extends the check to CUBE and Local Gateway routers. A reviewer may want to merge them.
- **Edge, intrusion protection:** the page names "automated intrusion protection", but there's no menu path. I didn't add one because I couldn't check the X15.5 guide (it was bot-blocked).
