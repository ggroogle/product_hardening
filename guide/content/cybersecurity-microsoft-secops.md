---
title: Microsoft security operations
short: Microsoft security operations
order: 31
eyebrow: Cybersecurity · Microsoft
description: Hardening checklists for the Microsoft security tools themselves, covering the Microsoft Defender portal and unified RBAC, Defender for Endpoint, Defender for Office 365, Defender for Identity, Microsoft Sentinel and Microsoft Purview auditing.
---

Your security tools only protect what they can see and what they're allowed to act on. A Defender for Endpoint sensor that was never onboarded, an attack surface reduction rule left in audit mode, a Defender for Identity sensor missing from one domain controller or a Sentinel data connector that stopped sending data all leave gaps that attackers look for. The security tools are also high-value targets in their own right. Anyone who can change their settings, exclusions or permissions can switch off your detection.

This page covers how to configure and lock down the Microsoft security stack so it actually covers your estate. It doesn't compare products. Start with the at-a-glance table, check your licences against the licensing table, then work through the checklist for each product you run. Microsoft renames products, settings and licences often (the Microsoft 365 E5 Security and E5 Compliance add-ons are now the Microsoft Defender Suite and Microsoft Purview Suite), so check names in your own portal. Current vulnerabilities and fixes are kept on the [current threats](current-threats-microsoft.html#cybersecurity) page rather than in these checklists.

## At a glance {#at-a-glance}

| Environment | Start with |
|---|---|
| [Defender portal and RBAC](#defender-xdr) | Activate unified RBAC for every workload and replace standing Global Administrator use with custom roles.<br>Set every device group to **Full - remediate threats automatically**.<br>Meet the prerequisites for automatic attack disruption.<br>Work through Secure Score recommendations and review them monthly. |
| [Defender for Endpoint](#defender-endpoint) | Onboard every workstation and server, and find the rest with device discovery.<br>Turn on tamper protection tenant-wide.<br>Move attack surface reduction rules from audit to block.<br>Put network protection in block mode; use EDR in block mode alongside third-party antivirus. |
| [Defender for Office 365](#defender-office) | Apply the Standard preset to everyone and Strict to priority accounts.<br>Add executives and partner domains to impersonation protection.<br>Publish SPF, DKIM and DMARC at `p=reject`, including parked domains.<br>Route user-reported messages to a SecOps mailbox. |
| [Defender for Identity](#defender-identity) | Install sensors on every domain controller, AD FS, AD CS and Entra Connect server.<br>Move eligible domain controllers to sensor v3.x.<br>Turn on automatic Windows auditing configuration.<br>Clear every open health issue. |
| [Microsoft Sentinel](#sentinel) | Move to the Defender portal before Azure portal support ends on 31 March 2027.<br>Connect Defender XDR, Microsoft 365, Entra ID and domain controller logs.<br>Assign least-privilege Sentinel roles at resource group level.<br>Turn on health and audit monitoring. |
| [Microsoft Purview](#purview) | Confirm unified audit logging is on, especially in Business Premium tenants.<br>Confirm mailbox auditing is on and remove audit bypasses.<br>Set audit retention to meet your investigation needs.<br>Run new DLP policies in simulation mode before enforcing. |

## Licensing and add-ons {#add-ons}

Most controls on this page depend on licence tier. Microsoft 365 E5 includes all of the Defender and Purview capabilities below except server protection and Sentinel, which are licensed or billed separately. Microsoft 365 E3 customers can add the [Microsoft Defender Suite](add-ons-microsoft.html#defender-plans) (formerly Microsoft 365 E5 Security) and the [Microsoft Purview Suite](add-ons-microsoft.html#purview) (formerly Microsoft 365 E5 Compliance). See [licensing](add-ons-microsoft.html#licensing) for the full picture.

| Capability | Licence | What it does here |
|---|---|---|
| [Defender for Endpoint Plan 1](add-ons-microsoft.html#defender-plans) | Microsoft 365 E3, or standalone | Next-generation antivirus, attack surface reduction rules, network protection and device groups. |
| [Defender for Endpoint Plan 2](add-ons-microsoft.html#defender-plans) | Microsoft 365 E5, Microsoft Defender Suite, Windows 10/11 Enterprise E5, or standalone | Adds EDR, EDR in block mode, automated investigation and remediation, core vulnerability management and automatic attack disruption. |
| Defender for Endpoint on servers | Defender for Servers Plan 1 or Plan 2, or Defender for Endpoint for Servers | Server licences are separate; Plan 1 and Plan 2 user licences don't cover servers. |
| Microsoft Defender for Business | Microsoft 365 Business Premium (up to 300 users) | Endpoint protection with EDR and automated investigation for small and medium businesses. |
| [Defender for Office 365 Plan 1](add-ons-microsoft.html#defender-plans) | Microsoft 365 E3, Microsoft 365 Business Premium, Office 365 E3 | Safe Links, Safe Attachments (including SharePoint, OneDrive and Teams) and impersonation protection. |
| [Defender for Office 365 Plan 2](add-ons-microsoft.html#defender-plans) | Microsoft 365 E5, Office 365 E5, Microsoft Defender Suite | Adds Threat Explorer, automated investigation and response, priority account protection and attack simulation training. |
| [Defender for Identity](add-ons-microsoft.html#defender-plans) | Microsoft 365 E5, EMS E5, Microsoft Defender Suite, or standalone | Sensors on domain controllers and identity servers detect attacks on Active Directory. |
| [Microsoft Sentinel](add-ons-microsoft.html#sentinel) | Azure consumption (pay-as-you-go or commitment tiers) | SIEM for Microsoft and non-Microsoft logs. Some sources, such as Office 365 (Exchange, SharePoint and Teams) audit logs and Defender alerts, are free to ingest. |
| [Purview Audit (Premium)](add-ons-microsoft.html#purview) | Microsoft 365 E5, Office 365 E5, Microsoft Purview Suite, Microsoft 365 E5 eDiscovery & Audit | One-year audit retention, custom audit retention policies and extra audit detail, such as the sensitivity label on `MailItemsAccessed` records. 10-year retention needs a per-user add-on. |
| [Purview DLP and auto-labelling](add-ons-microsoft.html#purview) | DLP for Exchange, SharePoint and OneDrive: Microsoft 365 E3/E5 or Business Premium. Teams and endpoint DLP, and automatic labelling: Microsoft 365 E5, Microsoft Purview Suite or E5 Information Protection and Governance | Stops sensitive data leaving through email, files, chat and devices. |
| [Microsoft Secure Score](add-ons-microsoft.html#secure-score) | Included | Measures your configuration against Microsoft's recommendations across Defender, Entra ID, Exchange Online, Teams and more. |

## Microsoft Defender XDR portal and RBAC {#defender-xdr}

The Microsoft Defender portal (security.microsoft.com) is where Defender for Endpoint, Office 365, Identity and Cloud Apps, Microsoft Sentinel and Exposure Management come together. Its permissions model and automation settings decide who can change your defences and how fast threats are contained. Apply this checklist before you tune the individual products.

::: sources
**Sources:** [Microsoft Defender unified role-based access control (RBAC)](https://learn.microsoft.com/en-us/defender-xdr/manage-rbac) · [Configure automated investigation and response capabilities in Microsoft Defender XDR](https://learn.microsoft.com/en-us/defender-xdr/m365d-configure-auto-investigation-response) · [Configure automatic attack disruption in Microsoft Defender XDR](https://learn.microsoft.com/en-us/defender-xdr/configure-attack-disruption) · [Microsoft Secure Score](https://learn.microsoft.com/en-us/defender-xdr/microsoft-secure-score) · [Investigate alerts in Microsoft Defender XDR](https://learn.microsoft.com/en-us/defender-xdr/investigate-alerts) · [Microsoft Defender XDR prerequisites](https://learn.microsoft.com/en-us/defender-xdr/prerequisites)
:::

### Keep current and supported

::: checklist
- **Check that your licences cover every Defender capability you rely on.** Automatic attack disruption and threat analytics both need Defender for Endpoint Plan 2. Check **Billing** > **Licenses** in the Microsoft 365 admin center.
- **Track Defender changes in the Microsoft 365 Message center.** Defaults change without a release you control. For example, unified RBAC became the default for new Defender for Office 365 Plan 2 organisations from July 2026.
- **Review threat analytics for threats affecting your estate (Defender for Endpoint P2).** Each report shows exposed devices and the mitigations still outstanding. Check fixes against the latest security updates on [current threats](current-threats-microsoft.html#cybersecurity).
- **Pilot preview features on a small scope first.** Preview features can change or be withdrawn, so don't make your protection depend on one.
:::

### Lock down administration

::: checklist
- **Activate Microsoft Defender unified RBAC for every workload (Microsoft Defender portal).** Until you activate a workload, its old permission model still applies. Activate Microsoft Sentinel separately for each workspace. (Essential Eight: restrict administrative privileges)
- **Grant analysts custom unified RBAC roles, not Microsoft Entra global roles.** Security Administrators keep their rights after activation, so remove standing Entra roles from people who now have a custom role. Keep Global Administrator for emergencies only.
- **Delegate role management with the Authorization permission.** A custom role with **Authorization** lets a named group manage Defender roles without holding an Entra global role.
- **Scope access to device groups and identity scopes.** Use Defender for Endpoint device groups and Defender for Identity scoped access so regional or outsourced teams only see and act on their own assets.
- **Remove excess Azure roles on Sentinel workspaces.** Sentinel pages in the Defender portal still honour Azure (ARM) roles, so a user with broader Azure rights sees more than their unified RBAC role allows. Unified RBAC doesn't support service principals; keep those on Azure RBAC.
- **Protect security admins with phishing-resistant MFA and just-in-time elevation.** See the [Entra ID checklist](cybersecurity-microsoft-identity.html#entra-id). (Essential Eight: multi-factor authentication)
:::

### Harden the configuration

::: checklist
- **Set every device group to Full - remediate threats automatically (Defender for Endpoint P2).** Check **System** > **Settings** > **Endpoints** > **Device groups**. Microsoft recommends Full; **Semi** still lets attack disruption act without approval.
- **Meet every prerequisite for automatic attack disruption (Defender for Endpoint P2).** Use **Standard discovery** for device discovery, let Defender for Identity act through the domain controller's local system account, and connect Microsoft 365 to Defender for Cloud Apps with every option selected.
- **Exclude devices from attack disruption only when you must.** Setting a device group to **No automated response** removes containment, and Microsoft advises using it only for a small number of devices.
- **Check that automation can't undo containment.** Scripts that re-enable disabled accounts can reverse a user that attack disruption has contained.
- **Tune noisy alerts with narrow alert tuning rules instead of disabling detections.** Alert tuning hides or resolves expected activity. Scope each rule tightly and review the built-in rules too.
- **Set Entra ID Protection alert levels deliberately.** Under **Settings** > **Microsoft Defender XDR** > **Alert service settings**, the default is **High-risk detections only**. Choose **High + Medium** or **All detections** if your team can handle the volume.
:::

### Monitor and detect

::: checklist
- **Review Microsoft Secure Score every month (Microsoft Defender portal).** Assign owners to recommended actions. Only mark an action as covered by a third party or alternate mitigation when that is true.
- **Grant Secure Score access through unified RBAC permissions.** **Exposure Management (read)** and **Exposure Management (manage)** give least-privilege access without an Entra admin role.
- **Approve or reject pending actions in the Action center daily.** Automated investigation never remediates email automatically; every email action waits for your approval.
- **Classify every resolved alert.** Mark each one as true positive, informational (expected activity) or false positive. Microsoft uses classifications to improve detection quality, and they keep your metrics honest.
- **Check critical asset tags so the right incidents rise to the top.** Exposure Management tags critical devices and identities automatically; add your own crown-jewel assets.
- **Keep Defender data beyond 30 days in Microsoft Sentinel.** Advanced hunting keeps 30 days by default. See the [Sentinel checklist](#sentinel) for retention. (Essential Eight: event logging requirements)
:::

## Microsoft Defender for Endpoint {#defender-endpoint}

This checklist covers Defender for Endpoint and Microsoft Defender Antivirus on Windows clients and servers, with notes for macOS and Linux. Most hardening settings here, including attack surface reduction rules and network protection, need Defender Antivirus in active mode. If you run another antivirus product, Defender Antivirus runs in passive mode and you rely on EDR in block mode instead. Endpoint settings for Windows 11 itself are on the [end user computing](end-user-computing-microsoft.html#windows-11) page.

::: note
**Tamper protection is becoming configuration protection.** Microsoft is previewing *configuration protection*, which extends tamper protection to the whole Defender Antivirus configuration. Where it's available, Intune shows the tamper protection setting as **Configuration protection (Device)**. Microsoft recommends using either tamper protection or configuration protection, not both. Check the current status before changing production policy.
:::

::: sources
**Sources:** [Tamper protection overview](https://learn.microsoft.com/en-us/defender-endpoint/tamper-protection-overview) · [ASR rules reference](https://learn.microsoft.com/en-us/defender-endpoint/attack-surface-reduction-rules-reference) · [Endpoint detection and response in block mode](https://learn.microsoft.com/en-us/defender-endpoint/edr-in-block-mode) · [Use network protection to help prevent connections to malicious or suspicious sites](https://learn.microsoft.com/en-us/defender-endpoint/network-protection) · [Microsoft Defender for Endpoint device discovery overview](https://learn.microsoft.com/en-us/defender-endpoint/device-discovery) · [Configure Advanced Features in Microsoft Defender for Endpoint](https://learn.microsoft.com/en-us/defender-endpoint/advanced-features) · [Onboard servers to Microsoft Defender](https://learn.microsoft.com/en-us/defender-endpoint/onboard-server) · [Configuration protection in Microsoft Defender for Endpoint](https://learn.microsoft.com/en-us/defender-endpoint/secure-controlled-configuration) · [ASD Essential Eight maturity model](https://www.cyber.gov.au/publication/essential-eight-maturity-model)
:::

### Patch and lifecycle

::: checklist
- **Onboard every workstation and server (Defender for Endpoint).** A device without the sensor has no EDR, no attack disruption and no vulnerability data. Verify each one in the device inventory and run a detection test.
- **License servers separately (Defender for Servers or Defender for Endpoint for Servers).** Plan 1 and Plan 2 user licences don't cover servers. Microsoft recommends Defender for Servers Plan 2 for most organisations.
- **Move Windows Server 2012 R2 and 2016 to the modern unified solution.** The older Microsoft Monitoring Agent (MMA) based onboarding offers far fewer features. Approve KB5005292 so the sensor keeps updating.
- **Keep Defender Antivirus platform, engine and security intelligence current.** Tamper protection, EDR in block mode and network protection all have minimum platform versions. Check `AMProductVersion` and `AMEngineVersion` with `Get-MpComputerStatus`.
- **Replace operating systems that are out of support.** Defender can't make up for an operating system that no longer gets security fixes. Windows Server 2016 extended support ends on 12 January 2027. (Essential Eight: patch operating systems)
- **Use vulnerability management to find missing patches (Defender for Endpoint P2).** Security recommendations rank missing updates by exposure across your devices. (Essential Eight: patch applications; patch operating systems)
:::

### Lock down administration

::: checklist
- **Scope endpoint permissions with device groups and unified RBAC.** Device groups work in Plan 1 and Plan 2, and limit who can see and act on each group of devices. (Essential Eight: restrict administrative privileges)
- **Limit live response to named responders.** Turn on live response only for the roles that need it, and keep **Allow unsigned script execution in live response** off.
- **Use troubleshooting mode instead of turning off tamper protection.** Troubleshooting mode lifts protection on one device for a limited time, so the setting isn't left off by mistake.
- **Turn on authenticated telemetry.** Authenticated telemetry stops attackers spoofing telemetry into your Defender dashboard.
- **Set `DisableLocalAdminMerge` to `true` on Intune-managed devices.** It stops settings made by local administrators, such as their own exclusions, merging with your managed policy, and tamper protection through Intune requires it.
:::

### Harden the configuration

::: checklist
- **Turn on tamper protection tenant-wide (Defender for Endpoint).** Go to **Settings** > **Endpoints** > **Advanced features**. It stops real-time, behaviour monitoring and cloud protection being turned off, and can protect your antivirus exclusions.
- **Turn on cloud-delivered protection on every device.** Tamper protection, EDR in block mode and several attack surface reduction rules depend on it.
- **Block the three standard protection rules on every device (Defender for Endpoint P1).** They block abuse of vulnerable signed drivers, credential theft from LSASS and persistence through WMI event subscriptions. The LSASS rule isn't needed where LSA protection is on.
- **Block Office and Adobe Reader child processes, executable content and code injection (P1).** Use the matching attack surface reduction rules, testing in audit mode first. (Essential Eight: user application hardening)
- **Block Win32 API calls from Office macros (Defender for Endpoint P1).** This attack surface reduction rule meets the Maturity Level Two macro requirement. (Essential Eight: restrict Microsoft Office macros)
- **Put network protection in block mode (Defender for Endpoint P1).** Custom indicators and web content filtering only work outside Edge in block mode. On Windows Server, also set `AllowNetworkProtectionOnWinServer`. Turn on **Convert warn verdict to block** so users can't click past warnings.
- **Turn on EDR in block mode where another antivirus is primary (Defender for Endpoint P2).** It remediates threats that EDR detects but the other product missed. Attack surface reduction rules, network protection and indicators don't work in passive mode.
:::

### Monitor and detect

::: checklist
- **Keep device discovery in Standard mode and onboard what it finds.** Standard discovery is the default and finds unmanaged workstations, servers and network devices. Attack disruption needs it to contain devices. (Essential Eight: automated asset discovery at least fortnightly)
- **Review attack surface reduction audit events before switching rules to block.** Query `DeviceEvents` for `Asr...Audited` action types and add narrow exclusions only for confirmed business needs.
- **Alert on tampering attempts.** Query `DeviceEvents` for `TamperingAttempt`, and act on the **Turn on Tamper Protection** security recommendation for any device still missing it.
- **Watch network protection blocks.** The `ExploitGuardNetworkProtectionBlocked` action type shows blocks. Disable QUIC and Encrypted Client Hello in non-Microsoft browsers so domain blocking works.
- **Check sensor health and onboarding status every week.** Devices with an inactive or misconfigured sensor drop out of detection without warning.
:::

## Microsoft Defender for Office 365 and Exchange Online Protection {#defender-office}

This checklist covers email and collaboration protection in Microsoft 365. Microsoft now calls Exchange Online Protection (EOP) "the built-in security features for all cloud mailboxes". These cover anti-malware, anti-spam and anti-spoofing for every tenant. Defender for Office 365 adds Safe Links, Safe Attachments, impersonation protection and, in Plan 2, investigation and response. CISA has replaced its SCuBA Defender baseline with the Security Suite baseline (ScubaGear v2.0.0). This checklist cites it alongside the SCuBA Exchange Online baseline. Exchange Online mailbox settings are on the [collaboration](collaboration-microsoft.html#exchange-online) page.

::: sources
**Sources:** [Preset security policies](https://learn.microsoft.com/en-us/defender-office-365/preset-security-policies) · [Why do I need Microsoft Defender for Office 365?](https://learn.microsoft.com/en-us/defender-office-365/mdo-about) · [Turn on Safe Attachments for SharePoint, OneDrive, and Microsoft Teams](https://learn.microsoft.com/en-us/defender-office-365/safe-attachments-for-spo-odfb-teams-configure) · [Set up DMARC to validate email in Microsoft 365](https://learn.microsoft.com/en-us/defender-office-365/email-authentication-dmarc-configure) · [Configure user reported message settings](https://learn.microsoft.com/en-us/defender-office-365/submissions-user-reported-messages-custom-mailbox) · [Configure and review priority account protection](https://learn.microsoft.com/en-us/defender-office-365/priority-accounts-turn-on-priority-account-protection) · [CISA M365 Secure Configuration Security Suite Baseline](https://github.com/cisagov/ScubaGear/blob/main/PowerShell/ScubaGear/baselines/securitysuite.md) · [CISA M365 Secure Configuration Baseline for Exchange Online](https://github.com/cisagov/ScubaGear/blob/main/PowerShell/ScubaGear/baselines/exo.md)
:::

### Keep current and supported

::: checklist
- **License every user that benefits from Defender for Office 365.** This includes shared mailboxes that benefit, and every SharePoint, OneDrive and Teams user once Safe Attachments covers those services.
- **Compare custom policies to Microsoft's recommendations with Configuration analyzer.** Configuration analyzer shows where custom policies are weaker than the Standard and Strict settings, and tracks configuration drift over time.
- **Re-check against the SCuBA baselines when CISA updates them.** Run ScubaGear against your tenant and record why you accept any gap.
:::

### Lock down administration

::: checklist
- **Activate unified RBAC for Email & collaboration (Microsoft Defender portal).** Turn on both the **Defender for Office 365** and **Exchange Online permissions** toggles. Exchange Online and Security & Compliance PowerShell still use Exchange roles, so review **Organization Management** membership too. (Essential Eight: restrict administrative privileges)
- **Keep malware and high-confidence phishing releases admin-only.** By default, only admins can release these from quarantine. Don't give users quarantine policies that let them release them.
- **Don't allow-list domains or IP addresses in anti-spam policies.** SCuBA says allowed domains shall not be added, and IP allow lists and safe lists should not be used. Use time-limited Tenant Allow/Block List entries for genuine false positives.
:::

### Harden the configuration

::: checklist
- **Apply the Standard preset policy to all recipients (Defender for Office 365 P1).** Preset policies apply Microsoft's recommended settings, and almost none of their settings can be changed. Users outside Standard and Strict get only the default policies plus Built-in protection, which gives basic Safe Links and Safe Attachments.
- **Apply the Strict preset policy to executives and other high-value targets.** Strict quarantines more spam and bulk mail. Tag these users as priority accounts and leave **Priority account protection** on (Defender for Office 365 P2).
- **Add executives and key partner domains to impersonation protection (Defender for Office 365 P1).** Preset policies protect up to 350 users and 50 custom domains; your accepted domains are covered automatically.
- **Turn on Safe Attachments for SharePoint, OneDrive and Teams (Defender for Office 365 P1).** Turn on **Turn on Defender for Office 365 for SharePoint, OneDrive, and Microsoft Teams**, then run `Set-SPOTenant -DisallowInfectedFileDownload $true`.
- **Publish SPF, DKIM and DMARC for every domain, ending at `p=reject`.** Move from `p=none` through `quarantine` to `reject`. Publish `v=DMARC1; p=reject` for parked domains and for your `*.onmicrosoft.com` domain if you don't send from it.
- **Keep Honor DMARC record policy on in anti-phishing policies.** Inbound mail that fails the sender's `p=reject` policy is then rejected. Use trusted ARC sealers rather than overrides for forwarders.
- **Turn off automatic forwarding to external domains.** Set it in the outbound spam policy. SCuBA requires it, because attackers use forwarding to take copies of a compromised user's mail.
:::

### Monitor and detect

::: checklist
- **Send user-reported messages to Microsoft and a SecOps reporting mailbox.** Select **Monitor reported messages in Outlook** and the built-in **Report** button. Make the mailbox a SecOps mailbox in the advanced delivery policy and exclude it from DLP.
- **Turn on the email alerts in the SCuBA Security Suite baseline.** These include **Suspicious email sending patterns detected**, **Suspicious Email Forwarding Activity**, **Suspicious Connector Activity** and **A potentially malicious URL click was detected**. Send alerts to a monitored mailbox or your SIEM.
- **Alert on malware found in SharePoint, OneDrive and Teams files.** Create an alert policy on the **Detected malware in file** activity.
- **Review DMARC aggregate reports in a dedicated mailbox.** Watch for legitimate senders that fail, and spoofing of your domains, before tightening the policy.
- **Run attack simulation training with your user reporting (Defender for Office 365 P2).** Track how many users report the simulation as well as how many click.
:::

## Microsoft Defender for Identity {#defender-identity}

Defender for Identity uses sensors on your identity servers to detect attacks on on-premises Active Directory, such as Kerberoasting, DCSync and golden tickets. It also lets automatic attack disruption disable compromised accounts. It can only see what its sensors see, so one domain controller without a sensor is a blind spot. Hardening Active Directory itself is on the [identity](cybersecurity-microsoft-identity.html#active-directory) page.

::: sources
**Sources:** [Deploy the Microsoft Defender for Identity sensor v3.x](https://learn.microsoft.com/en-us/defender-for-identity/deploy/deploy-sensor-v3) · [Microsoft Defender for Identity sensor v2.x prerequisites](https://learn.microsoft.com/en-us/defender-for-identity/deploy/prerequisites-sensor-version-2) · [Manage action accounts in Microsoft Defender for Identity](https://learn.microsoft.com/en-us/defender-for-identity/deploy/manage-action-accounts) · [Identity security health issues in Microsoft Defender](https://learn.microsoft.com/en-us/defender-for-identity/health-alerts) · [ASD Detecting and mitigating Active Directory compromises](https://www.cyber.gov.au/publication/detecting-and-mitigating-active-directory-compromises)
:::

### Patch and lifecycle

::: checklist
- **Move domain controllers on Windows Server 2019 or later to sensor v3.x.** The v3.x sensor is activated through Defender for Endpoint onboarding (eligible servers can also onboard without it) and needs the September 2026 or later cumulative update (sensor 3.0.10 or later).
- **Keep v2.x sensors on supported versions.** Act on **Sensor outdated** health issues straight away; an outdated sensor stops communicating with the cloud service.
- **Replace domain controllers running Windows Server 2012 R2 or 2016.** Sensors keep reporting, but features that depend on the operating system may not work. Windows Server 2016 extended support ends on 12 January 2027.
- **Run `Test-MdiReadiness.ps1` before every deployment or upgrade.** It checks auditing, permissions and connectivity. It's also on the **Identities** > **Tools** page.
:::

### Lock down administration

::: checklist
- **Keep the action account as the domain controller's local system account.** Microsoft recommends the default. v3.x sensors only support it, so select **Automatically use the sensor's local system account**.
- **If you use a gMSA action account on v2.x, keep it separate and scoped.** Don't reuse it as the Directory Service Account or on servers that aren't domain controllers. Grant only reset-password and `userAccountControl` rights.
- **Use a read-only gMSA as the Directory Service Account for v2.x sensors.** Remove the workspace Directory Service Account once every sensor runs v3.x, which uses the local system account instead.
- **Limit who can change identity settings with unified RBAC and scoped access.** Changing sensors, action accounts or exclusions can blind detection. (Essential Eight: restrict administrative privileges)
:::

### Harden the configuration

::: checklist
- **Install a sensor on every domain controller, including read-only domain controllers.** One unmonitored domain controller is enough for an attacker to work unseen.
- **Install sensors on AD FS, AD CS and Entra Connect servers.** Cover AD FS federation servers (not Web Application Proxy), online AD CS servers with the Certification Authority role, and both active and staging Entra Connect servers.
- **Turn on Automatic Windows auditing configuration.** Find it under **Settings** > **Identities** > **Advanced features** for v3.x sensors. Otherwise, configure advanced audit policy, NTLM auditing (event 8004), object auditing, and AD FS and AD CS auditing by hand.
- **Grant the sensor read access to the Entra Connect (ADSync) database.** Without it, the sensor can't read the Entra Connect configuration and raises a health issue.
- **Size sensor hosts correctly.** Set the power plan to **High Performance**, give virtual domain controllers fully reserved memory (no dynamic memory), and disable Large Send Offload on VMware.
:::

### Monitor and detect

::: checklist
- **Clear every open health issue (Settings > Identities > Health issues).** Prioritise **Sensor stopped communicating**, **Sensor service failed to start** and any "auditing is not enabled" issue, because each one silently removes detections.
- **Suppress health issues only for planned maintenance.** Suppression lasts seven days. Reopen it when the server returns so the issue closes automatically.
- **Test detections against the techniques in ASD's Active Directory guidance.** ASD's guidance covers common techniques such as Kerberoasting and password spraying. Confirm that each technique you test raises an alert.
- **Stream identity alerts and events to Microsoft Sentinel.** The Defender XDR connector carries `IdentityDirectoryEvents`, `IdentityLogonEvents` and `IdentityQueryEvents` for longer retention. (Essential Eight: privileged user account and security group management events are centrally logged)
:::

## Microsoft Sentinel {#sentinel}

Microsoft Sentinel is Microsoft's SIEM. It collects logs from Microsoft and non-Microsoft sources, runs analytics rules over them and keeps them for investigation. A SIEM holds a copy of your most sensitive operational data and is often the single place detections run, which makes it a target. Harden access to the workspace as carefully as you harden what feeds it.

::: warning
**Sentinel in the Azure portal ends on 31 March 2027.** After that date Sentinel is only available in the Microsoft Defender portal, and Azure portal pages already redirect there. Moving has no extra cost, and your logs stay in your Log Analytics workspace. It does change alert correlation, automation rule behaviour and some APIs, so plan and test the move now.
:::

::: sources
**Sources:** [Microsoft Sentinel in the Microsoft Defender portal](https://learn.microsoft.com/en-us/azure/sentinel/microsoft-sentinel-defender-portal) · [Transition your Microsoft Sentinel environment to the Defender portal](https://learn.microsoft.com/en-us/azure/sentinel/move-to-defender) · [Roles and permissions in the Microsoft Sentinel platform](https://learn.microsoft.com/en-us/azure/sentinel/roles) · [Manage tables, tiers, and retention in Sentinel](https://learn.microsoft.com/en-us/azure/sentinel/manage-table-tiers-retention) · [Auditing and health monitoring in Microsoft Sentinel](https://learn.microsoft.com/en-us/azure/sentinel/health-audit) · [Plan costs and understand pricing and billing](https://learn.microsoft.com/en-us/azure/sentinel/billing) · [Windows security event sets that can be sent to Microsoft Sentinel](https://learn.microsoft.com/en-us/azure/sentinel/windows-security-event-id-reference) · [ASD Best practices for event logging and threat detection](https://www.cyber.gov.au/publication/best-practices-for-event-logging-and-threat-detection)
:::

### Keep current and supported

::: checklist
- **Onboard every Sentinel workspace to the Defender portal before 31 March 2027.** Choose a primary workspace. Only it receives Defender XDR alerts, and only its alerts are correlated with Defender data.
- **Fix automation rules that break after onboarding.** Rules that use the incident description or incident title, or that filter on the incident provider, need rewriting. Use analytics rule names and tags instead.
- **Keep Content hub solutions updated.** Solutions deliver your connectors, analytics rules and parsers; apply available updates and review changed rules.
- **Collect Windows events with the Azure Monitor Agent connector.** Use **Windows Security Events via AMA**; many built-in rules query its `SecurityEvent` table.
:::

### Lock down administration

::: checklist
- **Assign Sentinel roles at the resource group, by job.** Give analysts **Microsoft Sentinel Responder**, engineers **Microsoft Sentinel Contributor**, and playbook runners **Microsoft Sentinel Playbook Operator**. Roles are cumulative. (Essential Eight: restrict administrative privileges)
- **Remove broad Azure Owner, Contributor and Log Analytics roles from the workspace.** They grant access to Sentinel data and settings outside the Sentinel roles, and the Defender portal still honours them.
- **Restrict who can change retention or delete tables.** Changing tiers or retention needs **Log Analytics Contributor**-level rights; give them only to people with a justified need, as ASD recommends. (Essential Eight: event logs are protected from unauthorised modification and deletion)
- **Limit access to sensitive tables with resource-context or table-level RBAC.** The `IdentityInfo` table loses table-level RBAC after you move to the Defender portal, so check who can query it.
- **Lock down the playbook resource group.** Any automation rule can run any playbook in a resource group that Sentinel's service account can reach.
:::

### Harden the configuration

::: checklist
- **Connect the Microsoft Defender XDR connector and turn off Microsoft incident creation rules.** This avoids duplicate incidents. The connector is enabled automatically when you onboard to the Defender portal.
- **Connect the free Microsoft sources first.** These include Azure Activity, Microsoft 365 (Exchange, SharePoint and Teams audit logs), and alerts from Defender and Entra ID Protection. Entra ID sign-in and audit logs are paid but essential.
- **Collect the Common Windows security event set from domain controllers and key servers.** **Common** keeps a full user audit trail; **Minimal** drops events such as sign-outs. (Essential Eight: privileged access events are centrally logged)
- **Turn on analytics rules for every connected source.** Install the Content hub solution for each source and enable its rules. In the Defender portal, Defender's correlation engine replaces Fusion.
- **Set retention long enough to investigate late discoveries.** Analytics-tier retention is free for up to 90 days. Extend total retention in the data lake (up to 12 years); ASD notes some incidents take up to 18 months to discover.
- **Keep detection data in the Analytics tier.** Moving a table to the Data Lake tier stops analytics rules, custom detections and hunting on it.
:::

### Monitor and detect

::: checklist
- **Turn on Sentinel auditing and health monitoring.** It writes to `SentinelHealth` (free) and `SentinelAudit` (billable). Use the `_SentinelHealth()` and `_SentinelAudit()` functions in queries.
- **Alert when a data connector goes quiet.** Table insights only displays data, so create a scheduled analytics rule on `SentinelHealth` or `Usage` for each critical source.
- **Alert on changes to analytics rules.** Use `SentinelAudit` to show who changed or disabled a rule, and when.
- **Turn on UEBA.** ASD recommends considering user and entity behavioural analytics to find attackers who use built-in admin tools (living off the land).
- **Act on SOC optimization recommendations.** They flag missing data, unused tables and detection gaps against the threats you're exposed to.
:::

## Microsoft Purview {#purview}

Microsoft Purview holds the Microsoft 365 audit log, which most cloud investigations depend on, along with sensitivity labels and data loss prevention (DLP). This checklist covers the Purview controls that matter for security operations: making sure audit data exists and is kept, and setting up basic labelling and DLP safely. It doesn't cover records management or eDiscovery.

::: sources
**Sources:** [Learn about auditing solutions in Microsoft Purview](https://learn.microsoft.com/en-us/purview/audit-solutions-overview) · [Turn auditing on or off](https://learn.microsoft.com/en-us/purview/audit-log-enable-disable) · [Manage mailbox auditing](https://learn.microsoft.com/en-us/purview/audit-mailboxes) · [Enable sensitivity labels for files in SharePoint and OneDrive](https://learn.microsoft.com/en-us/purview/sensitivity-labels-sharepoint-onedrive-files) · [Learn about data loss prevention simulation mode](https://learn.microsoft.com/en-us/purview/dlp-simulation-mode-learn) · [Microsoft Purview service description](https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-purview-service-description) · [CISA M365 Secure Configuration Security Suite Baseline](https://github.com/cisagov/ScubaGear/blob/main/PowerShell/ScubaGear/baselines/securitysuite.md)
:::

### Keep current and supported

::: checklist
- **Confirm unified audit logging is on (Purview Audit (Standard)).** Run `Get-AdminAuditLogConfig | Format-List UnifiedAuditLogIngestionEnabled` in Exchange Online PowerShell. Auditing isn't on by default in Business Basic, Standard or Premium tenants. SCuBA requires it.
- **Confirm mailbox auditing is on by default.** `Get-OrganizationConfig | Format-List AuditDisabled` should return `False`. Defender attack disruption also relies on mailbox events such as `MailItemsAccessed` and `UpdateInboxRules`.
- **Keep the default mailbox audit actions.** Customising the audited actions stops new Microsoft-managed actions being added. Use `-DefaultAuditSet Admin,Delegate,Owner` to restore the defaults.
:::

### Lock down administration

::: checklist
- **Limit the Audit Logs role to the people who need it.** Holders can turn off auditing for the whole organisation. By default, the **Compliance Management** and **Organization Management** role groups include it. (Essential Eight: restrict administrative privileges)
- **Remove mailbox audit bypass from every account.** `Set-MailboxAuditBypassAssociation` stops all mailbox actions by that user being logged. Check with `Get-MailboxAuditBypassAssociation`.
- **Manage DLP and insider risk permissions in Purview, not Defender.** Defender unified RBAC doesn't cover these experiences, even when you open them from the Defender portal.
:::

### Harden the configuration

::: checklist
- **Keep audit logs searchable for at least 12 months (Purview Audit (Premium)).** Standard keeps 180 days. Premium keeps Entra ID, Exchange, SharePoint and OneDrive records for a year by default. SCuBA requires 3 months searchable and 12 months retrievable. (Essential Eight: event logging requirements)
- **Create audit retention policies for other high-value workloads (Purview Audit (Premium)).** Records from other services default to 180 days. Use the 10-year add-on only for users who need it.
- **Copy audit logs to Sentinel for longer, protected retention.** Exchange, SharePoint and Teams audit data is free to ingest into Sentinel, so you can keep it beyond your Purview retention under separate Azure access control.
- **Turn on sensitivity labels for files in SharePoint and OneDrive.** Run `Set-SPOTenant -EnableAIPIntegration $true`. Until you do, DLP, search and eDiscovery can't process label-encrypted files.
- **Publish new labels to a test group first.** Wait at least an hour to verify behaviour in SharePoint and OneDrive, and a day before releasing widely.
- **Start every DLP policy in simulation mode.** Run it in simulation, tune false positives, then enforce. Exchange, SharePoint and OneDrive DLP is in Microsoft 365 E3; Teams and endpoint DLP need E5-level licences.
:::

### Monitor and detect

::: checklist
- **Alert when someone turns auditing off.** Search for `Set-AdminAuditLogConfig` operations with `Search-UnifiedAuditLog`, or alert on them in Sentinel.
- **Review DLP alerts in the Defender portal incident queue.** Simulation-mode alerts stay in the simulation dashboard and don't reach Defender, so check both while tuning.
- **Monitor sensitivity label removals and downgrades.** SharePoint and OneDrive log **Removed sensitivity label from file** and **Changed sensitivity label applied to file** events once labels are turned on.
- **Test that you can retrieve last year's audit records.** Run a search for an old event before you need it in an incident.
:::
