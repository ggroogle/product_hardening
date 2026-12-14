---
title: Azure Virtual Desktop and Windows 365
vendor: microsoft
practice: euc
order: 47
---


Azure Virtual Desktop host pools and session hosts, and Windows 365 Cloud PCs. Microsoft runs the control plane, physical hosts, network and datacentre; you own identity, user devices, app security, the session host OS, deployment configuration and network controls. [Windows 11](microsoft-windows-11.html) and [Intune](microsoft-intune.html) apply too.

## Discover

::: checklist
- **Inventory every host pool and session host with OS and agent versions.** `Get-AzWvdSessionHost -ResourceGroupName <rg> -HostPoolName <pool>`: `OSVersion`, `AgentVersion`, `UpdateState`, `Status`. See [Azure and hybrid cloud posture review](discover-azure-posture.html).
- **Inventory Cloud PCs with the rest of your Windows devices (Intune).** **Devices > All devices**; OS version and last check-in. See [End-of-life hardware and software review](discover-end-of-life.html).
:::

## Prioritise

::: checklist
- **Rank session host and Cloud PC vulnerabilities (Defender Vulnerability Management).** One device entry per desktop; **Weaknesses** > **Threats**: **Exploit is available**; fix the image, not just running hosts. See [Vulnerability scanning and pen testing](prioritise-vuln-scanning.html).
- **Triage each Patch Tuesday for session hosts and Cloud PCs the same day.** As for [Windows 11](microsoft-windows-11.html); latest: [Current threats](current-threats-microsoft.html#end-user-computing). See [Rapid Exposure Assessment](prioritise-rapid-exposure.html).
:::

## Patch

::: checklist
- **Patch from a central platform: deploy session host update for Azure Virtual Desktop host pools, and Windows Autopatch for Cloud PCs and personal session hosts (Autopatch: Business Premium, E3/E5, A3/A5, F3 or Windows Enterprise E3/E5 VDA).** Session host update rebuilds hosts in batches from a new Azure Compute Gallery image, Microsoft's recommended way to update in the source image; build the image by hand or with Azure Image Builder. Autopatch covers Windows 365 Enterprise Cloud PCs (provisioning policy **Microsoft managed services > Windows Autopatch**) and personal persistent session hosts, not multi-session or pooled hosts. See [Patch and config automation](patch-automation.html). (E8: patch operating systems, patch applications)
- **Patch exploited flaws in hours, not weeks.** Cloud PCs and personal hosts: expedite the quality update (Intune expedite policy); Windows 365 Enterprise Cloud PCs can take it as a hotpatch without a restart. Pooled hosts: update the image, then **Manage session host update > New update** > **Schedule update now** (host pools with a session host configuration only); until then, drain or isolate exposed hosts (Defender for Endpoint **Isolate device**). ISM: mitigate within 1 hour and remediate within 24 hours if exploitation against you is detected or suspected; 4 and 24 hours if a working exploit exists for an internet-facing asset; 24 and 48 hours for other assets ([ISM-2183 to ISM-2186](framework.html#e8)).
- **Patch session host images monthly and rebuild from them (session host update).** Replaces session hosts from the new image in batches, after testing one host. Test on a non-production host pool. (E8: patch operating systems, patch applications)
- **Keep running session hosts and Cloud PCs current between rebuilds.** Windows Autopatch for Cloud PCs and personal hosts; Windows Update for multi-session hosts, which Autopatch doesn't support; on the Windows 11 timeframes. Hotpatch is available for Windows 365 Enterprise Cloud PCs. (E8: patch operating systems)
- **Build anything added by hand into the image or Intune.** Session host update removes manual changes to files, registry keys and certificates. Deliver them through the image, Intune or Group Policy.
- **Keep users on a current Windows App or Remote Desktop client.** Screen capture protection and watermarking refuse unsupported clients. Azure Virtual Desktop doesn't support the Remote Desktop Connection (MSTSC) client.
- **Put agent updates in a maintenance window (Scheduled Agent Updates).** Host pool > **Scheduled Agent Updates**: up to two two-hour windows; off by default.
:::

## Harden

### Admin access

::: checklist
- **Require MFA for every virtual desktop connection (Microsoft Entra Conditional Access, Entra ID P1).** Target the Azure Virtual Desktop app, plus Windows Cloud Login when single sign-on is on; for Windows 365 add the Windows 365 app. Don't target the Azure Virtual Desktop Azure Resource Manager Provider app. Turn off legacy per-user MFA. (E8: multi-factor authentication)
- **Set a sign-in frequency that matches your risk.** Align it across virtual desktop policies. `Every time` works only on the Windows Cloud Login app. A policy targeting Windows 365 also affects admin sign-ins to the Azure, Intune and Microsoft 365 portals: scope with care.
- **No public IP or inbound port 3389 on session hosts.** Reverse connect needs no inbound ports. Direct troubleshooting: just-in-time VM access in Defender for Cloud.
- **No user admin rights on session hosts.** If needed, a personal host pool; never in a multi-session pool, where an admin can cross into other users' sessions. (E8: restrict administrative privileges)
- **Keep Administrator protection off on session hosts and Cloud PCs.** Not supported there yet; the October 2026 Security Compliance Toolkit baselines turn it on through Group Policy. Set `User Account Control: Configure type of Admin Approval Mode` = `Legacy Admin Approval Mode`.
:::

### Configuration

::: checklist
- **Turn on screen capture protection for sensitive desktops.** Remote Desktop Session Host > Azure Virtual Desktop: `Enable screen capture protection` = `Block screen capture on client` or `Block screen capture on client and server`. iOS and Android: Intune app protection policy blocking screen capture, plus Conditional Access requiring an app protection policy. Web client: Microsoft Edge for Business with its own app protection and Conditional Access.
- **Turn on watermarking.** `Enable watermarking` (not the deprecated setting), with the connection ID in the QR code; look it up in Azure Virtual Desktop Insights or Log Analytics. Doesn't apply to RemoteApp.
- **Restrict drive, clipboard, printer and USB redirection.** Off unless there's a business need: `Do not allow drive redirection`, `Do not allow Clipboard redirection`, `Do not allow client printer redirection`, `Do not allow supported Plug and Play device redirection`. Clipboard needed: `Restrict clipboard transfer from server to client` and `Restrict clipboard transfer from client to server` = `Allow plain text`.
- **Join session hosts to Microsoft Entra ID; manage them with Intune.** ASD's Blueprint uses cloud-native Entra join with Intune. Hosts joined to Microsoft Entra Domain Services can't be managed by Intune. Group Policy reaches only hybrid-joined Cloud PCs.
- **Apply application control on session hosts (App Control for Business, targeted at devices).** RemoteApp is not a control: publishing some apps doesn't stop users launching others. (E8: application control)
- **Deploy session hosts as Trusted launch VMs with Secure Boot and vTPM.** Default security type in the Azure portal. Windows 365 enables Secure Boot, vTPM, memory integrity and Credential Guard on Windows 11 gallery images. Confidential VMs for the most sensitive workloads.
- **Lock idle sessions and set disconnection limits.** Require authentication to unlock. Users from different organisations: separate tenants and subscriptions, not a shared multi-session pool.
:::

### Drift and posture

::: checklist
- **Watch for drift from a central platform: deploy Defender for Cloud OS baseline assessment for session hosts (Defender for Servers Plan 2; Azure Machine Configuration extension) and Intune security baselines for Cloud PCs.** Session hosts are continually compared with the Microsoft cloud security benchmark Windows baseline, and failures lower secure score; Cloud PCs report each baseline setting as Succeeded, Error or Conflict. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Watch Cloud PC baseline drift (Windows 365 Security Baseline, Intune).** **Endpoint security > Security baselines** > Windows 365 Security Baseline profile > **Per setting status**. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Audit host pool settings with Azure Policy.** E.g. `Azure Virtual Desktop hostpools should disable public network access` (Audit) where you use Private Link; review **Policy > Compliance**.
- **Set baseline values on multi-session hosts through the settings catalog (Intune).** Security baselines are available for Windows Enterprise multi-session as values to configure in the settings catalog; other templates (except certificates and device-tunnel VPN) aren't delivered and report **Not applicable**.
- **Give every baseline exception an owner and an expiry date (Azure Policy exemptions).** `expiresOn` ends the exemption; record requester and approver in `metadata`; revisit regularly.
:::

## Validate

::: checklist
- **Onboard session hosts to Defender for Endpoint, one entry per desktop.** Non-persistent VDI onboarding script in the golden image as a startup script; don't onboard the golden image itself. Don't use the Defender for Endpoint security baseline on VMs (Microsoft doesn't recommend it). See [Defender for Endpoint](microsoft-defender-endpoint.html).
- **Collect Azure, Entra ID and session host logs centrally.** Azure Activity Log, Entra sign-in and audit logs, session host event logs. With Azure Virtual Desktop Insights, re-add the Azure Monitor agent after a session host update (e.g. through Azure Policy); the update doesn't install it.
- **Check both Azure Virtual Desktop sign-ins in the Entra sign-in logs.** With single sign-on, Azure Virtual Desktop and Windows Cloud Login should both succeed with the expected Conditional Access policy applied. A missing policy is an MFA gap.
- **Turn on Defender for Cloud and work through its recommendations ([Secure Score](add-ons-microsoft.html#secure-score)).** Enhanced security features for vulnerability management and compliance checks across the host pool's Azure resources.
- **Confirm every session host runs the new image after an update.** `Get-AzWvdSessionHostManagementsUpdateStatus` during; `Get-AzWvdSessionHost` `OSVersion` and `UpdateState` after. Cloud PCs: Intune **Windows Update Distribution Report**. See [Vulnerability management as a service](validate-vmaas.html).
- **Re-validate the security posture on a schedule (Defender for Cloud, Intune).** Session host OS baseline findings and secure score (**Secure Score Over Time** workbook), Azure Policy compliance for host pools, Windows 365 baseline **Per setting status**; set and record a target; track the trend.
:::

::: sources
**Sources:** [Security recommendations for Azure Virtual Desktop](https://learn.microsoft.com/en-us/azure/virtual-desktop/security-recommendations) · [Overview of security concepts in Windows 365](https://learn.microsoft.com/en-us/windows-365/enterprise/security) · [Licensing Azure Virtual Desktop](https://learn.microsoft.com/en-us/azure/virtual-desktop/licensing) · [Enforce Microsoft Entra multifactor authentication for Azure Virtual Desktop using Conditional Access](https://learn.microsoft.com/en-us/azure/virtual-desktop/set-up-mfa) · [Set Conditional Access policies for Windows 365](https://learn.microsoft.com/en-us/windows-365/enterprise/set-conditional-access-policies) · [Screen capture protection in Azure Virtual Desktop](https://learn.microsoft.com/en-us/azure/virtual-desktop/screen-capture-protection) · [Watermarking in Azure Virtual Desktop](https://learn.microsoft.com/en-us/azure/virtual-desktop/watermarking) · [Configure the clipboard transfer direction in Azure Virtual Desktop](https://learn.microsoft.com/en-us/azure/virtual-desktop/clipboard-transfer-direction-data-types) · [Manage device redirections for Cloud PCs](https://learn.microsoft.com/en-us/windows-365/enterprise/manage-rdp-device-redirections) · [Session host update](https://learn.microsoft.com/en-us/azure/virtual-desktop/session-host-update) · [Prerequisites for Azure Virtual Desktop](https://learn.microsoft.com/en-us/azure/virtual-desktop/prerequisites) · [Onboard Windows devices in Azure Virtual Desktop to Defender for Endpoint](https://learn.microsoft.com/en-us/defender-endpoint/onboard-windows-multi-session-device) · [Administrator protection](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/administrator-protection/)
· [ISessionHost interface (Az.DesktopVirtualization)](https://learn.microsoft.com/en-us/dotnet/api/microsoft.azure.powershell.cmdlets.desktopvirtualization.models.isessionhost) · [Vulnerabilities in my organization (Defender Vulnerability Management)](https://learn.microsoft.com/en-us/defender-vulnerability-management/tvm-weaknesses) · [Configure session host update](https://learn.microsoft.com/en-us/azure/virtual-desktop/session-host-update-configure) · [Scheduled Agent Updates for Azure Virtual Desktop](https://learn.microsoft.com/en-us/azure/virtual-desktop/scheduled-agent-updates) · [Intune security baselines overview](https://learn.microsoft.com/en-us/intune/device-security/security-baselines/overview) · [Monitor security baselines in Intune](https://learn.microsoft.com/en-us/intune/device-security/security-baselines/monitor-baselines) · [Azure Policy built-in policy definitions](https://learn.microsoft.com/en-us/azure/governance/policy/samples/built-in-policies) · [Monitor Windows quality updates in Intune](https://learn.microsoft.com/en-us/intune/device-updates/windows/monitor-quality-updates)
· [Register devices with Windows Autopatch groups](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/deploy/windows-autopatch-register-devices) · [Create an Azure Virtual Desktop golden image](https://learn.microsoft.com/en-us/azure/virtual-desktop/set-up-golden-image) · [Hotpatch updates (Windows Autopatch)](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/manage/windows-autopatch-hotpatch-updates) · [Manage Windows quality updates (Intune)](https://learn.microsoft.com/en-us/intune/device-updates/windows/manage-quality-updates) · [Take response actions on a device (Defender for Endpoint)](https://learn.microsoft.com/en-us/defender-endpoint/respond-machine-alerts) · [Guidelines for system management (ISM December 2026, ASD)](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management)
· [Review and remediate OS misconfigurations in Defender for Cloud](https://learn.microsoft.com/en-us/azure/defender-for-cloud/apply-security-baseline) · [Using Azure Virtual Desktop multi-session with Microsoft Intune](https://learn.microsoft.com/en-us/intune/solutions/azure-virtual-desktop-multi-session) · [Azure Policy exemption structure](https://learn.microsoft.com/en-us/azure/governance/policy/concepts/exemption-structure) · [Cloud secure score in Defender for Cloud](https://learn.microsoft.com/en-us/azure/defender-for-cloud/secure-score-security-controls)
:::
