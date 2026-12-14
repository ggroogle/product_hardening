# Write log: Patch platform and rapid-response controls, Microsoft identity and SecOps pages

Date: 15 December 2026. Scope: `## Patch` and `::: sources` in 11 files in `guide/content/products/`: active-directory, ad-cs, ad-fs, entra-connect, entra-id, defender-xdr, defender-endpoint, defender-office, defender-identity, sentinel, purview. No other groups were touched. I did not run build.py.

**What changed on every page.**
- Item 1 is now a platform control: **Patch from a central platform: deploy …**.
- Item 2 is now the rapid-response control: **Patch exploited flaws in hours, not weeks.** It ends with "ISM: mitigate within 1 hour, remediate within 24 hours when exploited."
- Existing emergency-change and "keep current" lines were folded into these two items instead of being repeated.
- Each sources block gained a new last line with the ISM link plus the new Microsoft pages.

## Shared evidence (verified 15 Dec 2026)

| Claim | Evidence |
|---|---|
| Azure Update Manager covers Azure VMs and non-Azure servers through Azure Arc; 24-hour periodic assessment; Patch Tuesday schedules; can apply WSUS-published updates | [AUM overview](https://learn.microsoft.com/en-us/azure/update-manager/overview) (updated 29 Nov 2026) |
| Arc is required for non-Azure machines; billed per Arc server per month; no charge with Defender for Servers Plan 2, SA or Windows Server subscription licences, Windows Server pay-as-you-go, or ESU enabled by Arc; "Update now" / one-time update; Windows 10/11 → Microsoft recommends Intune | [AUM FAQ](https://learn.microsoft.com/en-us/azure/update-manager/update-manager-faq) |
| SA attestation gives AUM at no extra cost; Hotpatch for WS2025 via Arc isn't subject to those licence terms | [Windows Server Management enabled by Azure Arc](https://learn.microsoft.com/en-us/azure/azure-arc/servers/windows-server-management-overview) |
| Tier 0 (DC, CA) on Arc: dedicated subscription, extension allowlist, `azcmagent config set extensions.allowlist` | [Azure Arc security overview](https://learn.microsoft.com/en-us/azure/azure-arc/servers/security-overview) |
| Hotpatch on Arc-connected WS2025 Standard/Datacenter is now no extra cost. Planned and unplanned (zero-day) baselines need a restart. No automatic rollback. AUM can orchestrate it | [Hotpatch for Windows Server](https://learn.microsoft.com/en-us/windows-server/get-started/hotpatch) |
| WSUS is no longer actively developed and is removed from Windows Server 2028 (preview); it stays supported on earlier releases | [Features removed or no longer developed](https://learn.microsoft.com/en-us/windows-server/get-started/removed-deprecated-features-windows-server) |
| Configuration Manager software updates (SUP runs on WSUS); manual deployment for out-of-band updates; **Installation deadline: As soon as possible**; covers Windows and Office updates | [CM software updates intro](https://learn.microsoft.com/en-us/intune/configmgr/sum/understand/software-updates-introduction), [Manually deploy software updates](https://learn.microsoft.com/en-us/intune/configmgr/sum/deploy-use/manually-deploy-software-updates) |
| Defender for Endpoint isolation is in Plan 1 and Plan 2, and works on Windows Server 2012 R2 and later. Attack disruption can contain DCs as critical assets | [Take response actions on a device](https://learn.microsoft.com/en-us/defender-endpoint/respond-machine-alerts) |
| Intune expedite policies for quality updates: Intune Plan 1 plus a Windows licence with the Autopatch entitlement | [Manage Windows quality updates (Intune)](https://learn.microsoft.com/en-us/intune/device-updates/windows/manage-quality-updates) |
| Autopatch covers Windows, Microsoft 365 Apps, Edge and Teams. Licences: Business Premium, A3+, E3+, F3. Aims for 90% of eligible devices on a supported Monthly Enterprise Channel version | [What is Windows Autopatch?](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/overview/windows-autopatch-overview) |
| ISM-2183: mitigate within 1 hour and remediate within 24 hours when exploitation is detected or suspected. ISM-2185: 4 h / 24 h when a working exploit exists for internet-facing servers and online services | [ISM Dec 2026: Guidelines for system management](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management) (downloaded; WebFetch timed out) |
| E8 timeframes: non-internet-facing server OS one month (48 h at ML3 when critical/exploited); internet-facing server OS 48 h if critical/exploited, else two weeks; security products two weeks (48 h at ML3) | [E8 maturity model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) |
| Windows Server 2016 extended end 13 Jan 2027 06:59 PT (that is, end of 12 Jan PT); ESU years 1 to 3 | [Lifecycle: Windows Server 2016](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2016) |

## microsoft-active-directory.md

- **Platform item (new, top):** Azure Update Manager through Azure Arc for every DC (licence as above), with Configuration Manager as the alternative. It notes that WSUS alone is no longer developed and adds the Tier 0 extension allowlist. Evidence: AUM overview and FAQ, Arc security overview.
- **Rapid-response item (new, 2nd):** pre-approved emergency change, AUM one-time update or CM "As soon as possible", Hotpatch on WS2025, workaround plus Defender for Endpoint containment, and a tested rollback. Folded from: *"Pre-approve an emergency change for critical or exploited DC fixes, valid during change freezes. One month; 48 hours at ML3 when critical or exploited."*
- *"Patch domain controllers within Essential Eight timeframes, exploited flaws first."* → **"Patch domain controllers within Essential Eight timeframes."** I added the timeframes that had been on the emergency-change line: one month; 48 hours at ML3 when critical or exploited.
- *"Patch domain controllers in rings … Azure Update Manager maintenance schedules (Azure Arc), or WSUS (deprecated, still supported)."* → "… One Azure Update Manager maintenance configuration per ring, dynamic scope by tag." The platform choice now lives in item 1.
- Reordered: lifecycle, cadence and ring items now come before the baseline, backup and forest-recovery items.
- **Uncertain / for the owner:** the baseline, backup and forest-recovery items are hardening or recovery controls, not patch-process controls. They belong in Harden, but I left them because I was told not to edit other groups.

## microsoft-ad-cs.md

- **Platform item (new):** AUM through Arc for every online CA. Arc's Tier 0 guidance names CA servers explicitly. CM is the alternative.
- **Rapid-response item:** folded from *"Patch every online CA as quickly as domain controllers. Some template weaknesses close only by patching the CA."* It now puts CAs on the DCs' emergency change and adds AUM one-time / CM ASAP, a workaround and Defender for Endpoint isolation.
- *"Patch issuing CAs one at a time … Use the same ring and emergency change as domain controllers."* → "… Same rings as domain controllers." The emergency change moved to item 2.
- **Uncertain:** I could not find a Microsoft source on patching an offline root CA, so I left it out.

## microsoft-ad-fs.md

- **Platform item:** AUM through Arc for AD FS and WAP, plus Entra Connect Health for AD FS (Entra ID P1 or P2). The [AD FS best practices](https://learn.microsoft.com/en-us/windows-server/identity/ad-fs/deployment/best-practices-securing-ad-fs) page says keeping AD FS and WAP current is "the most important security recommendation". It also says Connect Health alerts when a server misses an important AD FS or WAP update.
  - Merged two items into it: *"Keep AD FS and WAP servers current."* and *"Track AD FS health and missing updates (Entra Connect Health, Entra ID P1)."*
- **Rapid-response item:** folded from *"Pre-approve an emergency change for WAP fixes. 48 hours if critical or exploited, otherwise two weeks."* It keeps the E8 internet-facing timeframes and adds the ISM 4-hour mitigation for the internet-facing WAP when a working exploit exists (ISM-2185).
- *"Patch one farm node at a time."* now ends with the Patch and config automation link, moved from the old emergency-change line.
- **Uncertain:** the [Connect Health alert catalog](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-health-alert-catalog) doesn't list a "missing update" alert by name. The claim rests on the best-practices page. "Take an exposed WAP out of the load balancer" is a generic operational mitigation, not a Microsoft-documented step.

## microsoft-entra-connect.md

- **Platform item:** Entra Connect Sync automatic upgrade plus AUM through Arc for the server OS. It rewrites and moves the old line *"Keep upgrading after the deadline; turn on auto upgrade. Each 2.x version retires 12 months after a newer one is released. Auto upgrade needs 2.3.20.0+ and an Express-settings (LocalDB) install …"*
  - Eligibility verified on [Automatic upgrade](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-install-automatic-upgrade): Express/LocalDB, LocalDB under 8 GB, TLS 1.2, health upload not disabled, uses Connect Health infrastructure, `Get-ADSyncAutoUpgrade -Detail`, randomised start.
  - 2.3.20.0 is from [Hardening updates](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/harden-update-ad-fs-pingfederate).
  - Auto upgrade pushes critical fixes per the [version history](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/reference-connect-version-history).
- **Rapid-response item (new):** don't wait for auto upgrade; swing-upgrade staging first under an emergency change; AUM one-time update for the OS; workaround plus Defender for Endpoint isolation.
- *"Upgrade every Entra Connect Sync server to 2.6.84.0 or later before 7 April 2027."* now also says "Each 2.x version retires 12 months after a newer one is released." That sentence moved from the old auto-upgrade item; the 12-month policy is verified on the version history.
- *"Upgrade the staging server first …"* now includes "upgrade staging servers too", moved from the old auto-upgrade item.
- **Not included:** the brief suggested "Entra Connect Health to track versions". I could not verify that Connect Health for sync reports or alerts on the installed version: [Connect Health with sync](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-health-sync) and the alert catalog list no such alert. I left it out.

## microsoft-entra-id.md

- **Platform item (new):** AUM through Arc for the servers that host Entra agents, with each agent's Microsoft updater kept on. Microsoft patches the Entra service itself.
  - Private network connectors update automatically through the Connector Updater; not every release is automatic; reinstall if the updater is missing. Evidence: [connectors](https://learn.microsoft.com/en-us/entra/global-secure-access/concept-connectors).
  - Password Protection proxy: auto-upgrade is on by default and Microsoft recommends always enabling it. The DC agent has no auto-upgrade: it needs a new MSI and always a restart. Evidence: [Password Protection deploy](https://learn.microsoft.com/en-us/entra/identity/authentication/howto-password-ban-bad-on-premises-deploy).
- **Rapid-response item (new):** same-day version check (`Get-AzureADPasswordProtectionProxy` / `…DCAgent`, connector status), manual connector update, Conditional Access block (Entra ID P1) and a workaround.
- Other items unchanged. I re-checked the Authentication methods migration path (**Manage migration** > **Migration Complete**) on [How to migrate](https://learn.microsoft.com/en-us/entra/identity/authentication/how-to-authentication-methods-manage); it's still current.
- **Uncertain:** the proxy auto-upgrades only for critical security patches, so a non-critical fix still needs a manual update. That's covered implicitly by "check versions the same day".

## microsoft-defender-xdr.md

- **Platform item:** Intune endpoint security policies plus AUM through Arc for domain controllers.
  - Security settings management covers servers and non-enrolled devices. It needs a Defender for Endpoint licence and isn't available through Defender for Servers alone. Evidence: [Security settings management](https://learn.microsoft.com/en-us/intune/device-security/microsoft-defender/security-settings-management), whose **Defender Update controls** profile is supported.
  - Rewritten from *"Keep every Defender agent and sensor you own on automatic, staged updates."* The staging half stays as a ring item (below).
- **Rapid-response item:** folded from *"Pre-approve an emergency change for Defender security fixes. Two weeks; 48 hours at ML3 when critical or exploited."* Adds CM ASAP / WSUS push, `MpCmdRun.exe -RevertPlatform` rollback, attack disruption, isolation and ASR rules.
- **Fix (wrong):** *"Automatic attack disruption and threat analytics need Defender for Endpoint Plan 2."* → attack disruption needs a qualifying subscription (e.g. Microsoft 365 E5, Defender for Endpoint Plan 2 or Defender for Office 365 Plan 2) and each product deployed for its own actions. Threat analytics needs a Defender licence other than Defender for Endpoint P1. Evidence: [Configure attack disruption](https://learn.microsoft.com/en-us/defender-xdr/configure-attack-disruption), [Threat analytics](https://learn.microsoft.com/en-us/defender-xdr/threat-analytics).
- **Fix:** *"Review threat analytics … (Defender for Endpoint P2)."* → "(a Defender licence other than Defender for Endpoint P1)".
- *"Keep every Defender agent and sensor you own on automatic, staged updates."* → **"Stage every Defender agent and sensor update."** It now names SDP channels for Defender for Endpoint and v2.x **Delayed update** for Defender for Identity.
- Verified unchanged: unified RBAC becomes the default for new Defender for Office 365 Plan 2 organisations from July 2026 ([manage-rbac](https://learn.microsoft.com/en-us/defender-xdr/manage-rbac)).

## microsoft-defender-endpoint.md

- **Platform item (new):** Intune endpoint security policies: Intune Plan 1 for enrolled devices; security settings management for the rest, with a Defender for Endpoint licence.
  - Platform (KB4052623), engine and EDR sensor (KB5005292) updates come through Windows Update, WSUS or CM.
  - Evidence: [Defender Antivirus updates](https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-antivirus-updates) and [gradual rollout](https://learn.microsoft.com/en-us/defender-endpoint/manage-gradual-rollout), whose management tools are Group Policy, Intune, PowerShell and security settings management.
- **Rapid-response item:** folded from *"Get every device onto the fixed Defender platform within two weeks; 48 hours at ML3 when critical or exploited. (E8: patch applications)"*. Adds CM ASAP / WSUS, Intune expedite for clients, AUM one-time update for servers, isolation (Plan 1 or 2), ASR rules, a workaround and `-RevertPlatform`.
- **Out of date → fixed:** *"Stage … **Preview** for a pilot, **Staged** for about 10%, **Broad** for the rest. Move to the new SDP channels before May 2027."* → names the SDP channels (preview): **Validation Channel** (1% or less), **Release Channel - Early / Fast / Broad**, and **Delayed Channel** (about 48 h after Broad, critical infrastructure only). Existing policies map across. Verified on the gradual rollout page (updated 10 Dec 2026).
- *"Keep Defender Antivirus platform … current."* adds "Versions older than N-2 are unsupported." (Defender Antivirus updates page).

## microsoft-defender-office.md

- **Platform item (new):** Windows Autopatch through Intune (Business Premium, A3+, E3+ or F3) for the Outlook and Microsoft 365 Apps clients. Microsoft runs the service; CM can deploy Office updates instead.
- **Rapid-response item (new):** deploy the fixed Office build under the emergency change (CM ASAP covers Office updates); block senders, URLs and files in the Tenant Allow/Block List; Office ASR rules; a workaround.
- No other Patch changes.
- **Uncertain:** I found no documented Microsoft "expedite" for Microsoft 365 Apps builds comparable to Windows expedite, so the item uses CM ASAP rather than claiming one.

## microsoft-defender-identity.md

- **Platform item:** AUM through Arc (or CM) for domain controllers, because sensor v3.x is delivered by the Windows cumulative update; v2.x stays on automatic update. Merged from *"Update v3.x sensors with the domain controller's Windows updates. Delivered as part of the cumulative update: same ring and emergency change as the DC."* Evidence: [sensor-settings](https://learn.microsoft.com/en-us/defender-for-identity/sensor-settings): v3.x updates through Windows Update and has no per-sensor Delayed update.
- **Rapid-response item (new):**
  - v2.x sensors poll every few minutes and update one at a time; delayed sensors follow 72 h later.
  - v3.x fixes ride the DC's emergency change.
  - Act on the **Sensor outdated (v2)** and **(v3)** health issues ([health-alerts](https://learn.microsoft.com/en-us/defender-for-identity/health-alerts)).
  - Contain with response actions (disable the account, reset the password) and attack disruption ([deploy-sensor-v3](https://learn.microsoft.com/en-us/defender-for-identity/deploy/deploy-sensor-v3)).
- Re-verified unchanged: the v3.x prerequisites (WS2019+, September 2026 CU, sensor 3.0.10, onboarding to Defender for Endpoint or the alternative path) and Delayed update = 72 hours.

## microsoft-sentinel.md

- **Platform item:** Azure Monitor Agent through Azure Policy with automatic extension upgrade (Arc for non-Azure servers), plus Content hub updates.
  - Merged from *"Keep Content hub solutions updated. They deliver connectors, analytics rules and parsers; review changed rules."*
  - Evidence: [AMA manage](https://learn.microsoft.com/en-us/azure/azure-monitor/agents/azure-monitor-agent-manage): Policy install, Arc required, automatic extension upgrade, only agents from the past year supported.
  - Evidence: [Content hub](https://learn.microsoft.com/en-us/azure/sentinel/sentinel-solutions-deploy): **Updates** count, bulk **Install/Update**, standalone content auto-updates, created content untouched.
- **Rapid-response item (new):** manual AMA upgrade when a fix can't wait (automatic rollout takes weeks), AUM one-time update for forwarder hosts, same-day solution update, and containment through Defender XDR.
- Re-verified unchanged: Sentinel leaves the Azure portal after 31 March 2027 (Content hub page) and the primary-workspace correlation ([move-to-defender](https://learn.microsoft.com/en-us/azure/sentinel/move-to-defender)).
- **Sources fix:** removed an empty separator (`· ·`) in the sources block.
- **Uncertain:** move-to-defender calls content-as-code from repositories "Public preview" for the unified Sentinel and Defender flow. The Repositories item may need a "(preview)" tag; I left it as is.

## microsoft-purview.md

- **Platform item (new):** Intune with Windows Autopatch (Business Premium, A3+, E3+ or F3) for the devices Purview enforces on. Endpoint DLP needs anti-malware client 4.18.2110+ (KB4052623) within N-2 and supported, current Microsoft 365 Apps; onboarding is shared with Defender for Endpoint through Intune or CM. Evidence: [Purview device onboarding](https://learn.microsoft.com/en-us/purview/device-onboarding-overview).
- **Rapid-response item (new):** Intune expedite for Windows, CM ASAP for the Defender platform or Office build, Defender for Endpoint isolation and a workaround.
- **Sources fix:** removed an empty separator (`· ·`).
- **For the owner:** the four existing Patch items here (audit logging, mailbox audit, default audit actions, retirements) are configuration and lifecycle controls, not patch-process controls. They're unchanged.

## Not verified / left out

- Entra Connect Health as a version tracker (see Entra Connect above).
- Patching an offline root CA.
- Microsoft 365 Apps "expedite".
- Some baseline lines in the AD and Purview Patch groups really belong in Harden. Moving them needs an edit outside `## Patch`.
