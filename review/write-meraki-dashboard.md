# Dashboard (Meraki & Catalyst): write log

Date: 2026-12-15. File: `guide/content/products/cisco-meraki.md` (was "Meraki organisations"). build.py not run.

## Title and scope

- Front matter `title: Dashboard (Meraki & Catalyst)` (user's change via coordinator; replaces the brief's "Meraki Dashboard"). vendor, practice, order (4) unchanged.
- Scope line: org-wide controls applied once per Dashboard organisation, which manages Meraki devices and Catalyst devices onboarded to it; links to `cisco-meraki-wireless.html`, `cisco-meraki-switches.html`, `cisco-meraki-mx.html`.

## Lines moved out (device pages now carry them)

| Was in | Line |
|---|---|
| Harden > Configuration | **MX: turn on intrusion prevention and malware protection.** Needs Advanced Security or Secure SD-WAN Plus. (to Meraki MX security and SD-WAN) |
| Harden > Configuration | **WPA3-Enterprise (802.1X, Cisco ISE) on corporate SSIDs.** (to Meraki wireless) |
| Harden > Configuration | **802.1X on MS switch ports (Cisco ISE).** (to Meraki switches) |

Also replaced: "Schedule firmware upgrades on every network." became "Set an upgrade window on every network and keep beta firmware off" (same intent, now with the API fields).

## Per-device lines left in place (device writers to carry; remove here once they do)

- Discover: **Confirm only intended MX services face the internet.** (MX)
- Patch: **Upgrade switch networks in stages.** Switch > Staged Upgrades. (switches)
- Validate: **Alert on rogue APs and offline devices.** (rogue APs: wireless; offline devices: all)
- Validate: **Review IDS/IPS and malware events across every network (Advanced Security or Secure SD-WAN Plus).** New, org-level page (Organization > Security Center) but MX events only; the MX page may want its own line.

Kept as network-wide: local status pages; PSIRT subscription; firmware status; rollback.

## Lines added or materially changed (evidence)

| Section | Line | Evidence |
|---|---|---|
| Discover | Track licence expiry: License Info, 30-day grace, then shutdown, devices stop passing client traffic; licensing alerts only to full org admins | https://documentation.meraki.com/Platform_Management/Product_Information/Meraki_Licensing/Co-Termination_Licensing/Co-Term_License_Problem_-_Out_of_Compliance ; Org Settings ("only Organization Admins will receive licensing alerts"; network-only and SAML admins don't) |
| Discover | Register of admins, API keys, OAuth integrations, webhooks (menu paths) | Org Settings (Organization > Integrations > My Integrations); https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/How-Tos/Cisco_Meraki_Dashboard_API (Organization > Configure > API & Webhooks) |
| Prioritise | Firmware status: Warning = EFM within six months; Critical = past EFM, may have vulnerabilities | https://documentation.meraki.com/Platform_Management/Product_Information/Compatibility_and_Firmware/Firmware_Upgrades/Managing_Firmware_Upgrades |
| Patch 1 | Added Automation > Workflows "Schedule Firmware Upgrade for Networks by Tag" | CVD, updated 30 Jul 2026: https://www.cisco.com/c/en/us/solutions/collateral/design-zone/cisco-validated-profiles/CVD-Meraki-Managed-Firmware-Upgrade-Governance-Guide.html |
| Patch 2 | Added "Meraki may schedule critical security updates on a shorter timeline"; ISM sentence unchanged and last | https://documentation.meraki.com/Platform_Management/Product_Information/Compatibility_and_Firmware/Firmware_Upgrades/Meraki_Firmware_Release_Process |
| Patch | Review every Meraki-scheduled upgrade: 7–14 days' email to org admins and alert recipients; runs in maintenance window if no action; some networks not scheduled | Release Process (above); Managing Firmware Upgrades ("some networks may not get an automatic upgrade scheduled") |
| Patch | Upgrade in rings (lab, pilot, production) by network tag; latest recommended stable | CVD (above); Large Scale Design Best Practice ("staged schedule that separates lab, pilot, and production") |
| Harden, access | SAML: Organization > Configure > Settings > Authentication; SAML administrator roles; SAML admins can't use the API or receive emails/alerts | https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/Managing_Dashboard_Access/Configuring_SAML_Single_Sign-on_for_Dashboard |
| Harden, access | Two full org admins, one local break-glass; last non-SAML org admin can't be removed | Admins and Permissions page ("at least two"); SAML article (at least one non-SAML org admin must remain) |
| Harden, access | Local admins: 2FA (support must disable), strong passwords with 12-char option, used passwords, lockout, idle timeout | Org Settings |
| Harden, access | Narrowest role: org Full/Read-only/None; network/tag Full/Read-only/Monitor-only/Guest ambassador; port management; additive | https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/Managing_Dashboard_Access/Managing_Dashboard_Administrators_and_Permissions |
| Harden, access | Decide on Meraki Support access (Block Meraki Support) | Org Settings ("Block Meraki Support" box) |
| Harden, API | API on by default, no off switch | Dashboard API page: "enabled by default on all organizations" |
| Harden, API | Dedicated local admin with narrowest role; key spans every org the admin reaches; read-only keys GET only; SAML admins can't make keys | Dashboard API page; Large Scale Design ("Create a dedicated local administrator for automation") |
| Harden, API | `getOrganizations` exempt from IP ranges; OAuth bypasses them | Dashboard API page; Org Settings |
| Harden, API | Keys never expire, even on password expiry; two per admin; path API keys and access | Dashboard API page; https://developer.cisco.com/meraki/api-v1/authorization/ |
| Harden, API | OAuth 2.0 with minimum scopes for third-party tools | Large Scale Design ("prefer OAuth 2.0"); Org Settings (My Integrations) |
| Harden, config | Upgrade window and `participateInNextBetaRelease` false | CVD ("Keep Participate in next beta release set to false, unless a named pilot requires beta"; PUT body fields) |
| Harden, config | Early Access: test networks only, scope to networks, check opt-out eligibility | https://developer.cisco.com/meraki/api-v1/get-organization-early-access-features-opt-ins/ (`limitScopeToNetworks`, `optOutEligibility`) |
| Drift | Templates: staging test first; one template per site type | Large Scale Design |
| Validate | SIEM: syslog per network doesn't carry config changes; use `configurationChanges` API or webhooks; HTTPS receiver with CA-signed cert | https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/Monitoring_and_Reporting/Meraki_Device_Reporting_-_Syslog%2C_SNMP%2C_and_API ; https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/How-Tos/Webhooks |
| Validate | API analytics review; CSV holds last 100,000 requests | Dashboard API page |
| Validate | Security Center org-wide, email reports, CSV | https://documentation.meraki.com/SASE_and_SD-WAN/MX/Operate_and_Maintain/Monitoring_and_Reporting/Security_Center |
| Validate | Quarterly review adds SAML login history (Organization > Administrators) | SAML article |

## Uncertain / for the reviewer

- **Identity migration.** Meraki is moving some accounts to a new identity system (Cisco SSO via Cisco Customer Identity). For "a small subset" of accounts, MFA, SAML and all Organization > Settings security controls (password, lockout, idle timeout, login IP ranges) are temporarily hidden; Meraki gives no timeline and says contact support. https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Operate_and_Maintain/Managing_Dashboard_Access/Temporary_changes_to_account_management_and_security_settings_affecting_select_users . The Cisco SSO and SMS-MFA-deprecation articles are now behind a Meraki login, so I couldn't verify them (search snippet: SMS MFA ended 17 Nov 2025). Not on the page; consider a one-line warning once Meraki documents it.
- **Menu paths.** Org Settings doc says Organization > Configure > Settings; page now uses that. Early Access: community says Organization > Early Access, a Cisco blog says Organization > Configure > Early Access; kept the brief's "Organization > Early Access". Webhook receivers: the webhooks doc says Network-wide > Configure > Alerts, while other docs mention Organization > Configure > API & Webhooks > Webhooks tab; page avoids naming the receiver path.
- **Org alerts.** Organization > Monitor > Alerts is being replaced by Organization > Actions (Early Access, screenshots to Dec 2026); not added until GA.
- **Licence brackets.** Dashboard features (SSO, roles, API, firmware tools) need no add-on licence, so no bracket; only Security Center (Advanced Security or Secure SD-WAN Plus, carried over from the old MX line) and SAML MFA (Cisco Duo or your IdP) carry one. Patch item 1 has no licence bracket, as before.
- **Not verified, left out:** removed admins' keys stop working (only a search snippet); org-level SNMP version options; webhook shared secret.
- **Cisco Live Protect:** not added; no evidence it supports Meraki-managed devices.
- **Link text elsewhere:** `topics/harden-segmentation.md` and `topics/harden-baselines.md` still say "[Meraki organisations](cisco-meraki.html#harden)" and mention 802.1X here; they need updating to the new title and to point 802.1X at the switch and wireless pages. Not edited (outside my file).
