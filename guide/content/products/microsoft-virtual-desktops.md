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
- **Patch session host images monthly and rebuild from them (session host update).** Replaces session hosts from the new image in batches, after testing one host. Test on a non-production host pool. (E8: patch operating systems, patch applications)
- **Keep running session hosts and Cloud PCs current between rebuilds.** Windows Update or Windows Autopatch, on the Windows 11 timeframes. Hotpatch is available for Windows 365 Enterprise Cloud PCs. (E8: patch operating systems)
- **Build anything added by hand into the image or Intune.** Session host update removes manual changes to files, registry keys and certificates. Deliver them through the image, Intune or Group Policy.
- **Keep users on a current Windows App or Remote Desktop client.** Screen capture protection and watermarking refuse unsupported clients. Azure Virtual Desktop doesn't support the Remote Desktop Connection (MSTSC) client.
- **Rebuild out of cycle for critical or exploited flaws (session host update).** **Manage session host update > New update** > **Schedule update now**; Pause, Resume, Cancel, Retry. Pooled host pools with a session host configuration only. See [Patch and config automation](patch-automation.html).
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
- **Watch Cloud PC baseline drift (Windows 365 Security Baseline, Intune).** **Endpoint security > Security baselines** > Windows 365 Security Baseline profile > **Per setting status**. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Audit host pool settings with Azure Policy.** E.g. `Azure Virtual Desktop hostpools should disable public network access` (Audit) where you use Private Link; review **Policy > Compliance**.
:::

## Validate

::: checklist
- **Onboard session hosts to Defender for Endpoint, one entry per desktop.** Non-persistent VDI onboarding script in the golden image as a startup script; don't onboard the golden image itself. Don't use the Defender for Endpoint security baseline on VMs (Microsoft doesn't recommend it). See [Defender for Endpoint](microsoft-defender-endpoint.html).
- **Collect Azure, Entra ID and session host logs centrally.** Azure Activity Log, Entra sign-in and audit logs, session host event logs. With Azure Virtual Desktop Insights, re-add the Azure Monitor agent after a session host update (e.g. through Azure Policy); the update doesn't install it.
- **Check both Azure Virtual Desktop sign-ins in the Entra sign-in logs.** With single sign-on, Azure Virtual Desktop and Windows Cloud Login should both succeed with the expected Conditional Access policy applied. A missing policy is an MFA gap.
- **Turn on Defender for Cloud and work through its recommendations ([Secure Score](add-ons-microsoft.html#secure-score)).** Enhanced security features for vulnerability management and compliance checks across the host pool's Azure resources.
- **Confirm every session host runs the new image after an update.** `Get-AzWvdSessionHostManagementsUpdateStatus` during; `Get-AzWvdSessionHost` `OSVersion` and `UpdateState` after. Cloud PCs: Intune **Windows Update Distribution Report**. See [Vulnerability management as a service](validate-vmaas.html).
:::

::: sources
**Sources:** [Security recommendations for Azure Virtual Desktop](https://learn.microsoft.com/en-us/azure/virtual-desktop/security-recommendations) · [Overview of security concepts in Windows 365](https://learn.microsoft.com/en-us/windows-365/enterprise/security) · [Licensing Azure Virtual Desktop](https://learn.microsoft.com/en-us/azure/virtual-desktop/licensing) · [Enforce Microsoft Entra multifactor authentication for Azure Virtual Desktop using Conditional Access](https://learn.microsoft.com/en-us/azure/virtual-desktop/set-up-mfa) · [Set Conditional Access policies for Windows 365](https://learn.microsoft.com/en-us/windows-365/enterprise/set-conditional-access-policies) · [Screen capture protection in Azure Virtual Desktop](https://learn.microsoft.com/en-us/azure/virtual-desktop/screen-capture-protection) · [Watermarking in Azure Virtual Desktop](https://learn.microsoft.com/en-us/azure/virtual-desktop/watermarking) · [Configure the clipboard transfer direction in Azure Virtual Desktop](https://learn.microsoft.com/en-us/azure/virtual-desktop/clipboard-transfer-direction-data-types) · [Manage device redirections for Cloud PCs](https://learn.microsoft.com/en-us/windows-365/enterprise/manage-rdp-device-redirections) · [Session host update](https://learn.microsoft.com/en-us/azure/virtual-desktop/session-host-update) · [Prerequisites for Azure Virtual Desktop](https://learn.microsoft.com/en-us/azure/virtual-desktop/prerequisites) · [Onboard Windows devices in Azure Virtual Desktop to Defender for Endpoint](https://learn.microsoft.com/en-us/defender-endpoint/onboard-windows-multi-session-device) · [Administrator protection](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/administrator-protection/)
· [ISessionHost interface (Az.DesktopVirtualization)](https://learn.microsoft.com/en-us/dotnet/api/microsoft.azure.powershell.cmdlets.desktopvirtualization.models.isessionhost) · [Vulnerabilities in my organization (Defender Vulnerability Management)](https://learn.microsoft.com/en-us/defender-vulnerability-management/tvm-weaknesses) · [Configure session host update](https://learn.microsoft.com/en-us/azure/virtual-desktop/session-host-update-configure) · [Scheduled Agent Updates for Azure Virtual Desktop](https://learn.microsoft.com/en-us/azure/virtual-desktop/scheduled-agent-updates) · [Intune security baselines overview](https://learn.microsoft.com/en-us/intune/device-security/security-baselines/overview) · [Monitor security baselines in Intune](https://learn.microsoft.com/en-us/intune/device-security/security-baselines/monitor-baselines) · [Azure Policy built-in policy definitions](https://learn.microsoft.com/en-us/azure/governance/policy/samples/built-in-policies) · [Monitor Windows quality updates in Intune](https://learn.microsoft.com/en-us/intune/device-updates/windows/monitor-quality-updates)
:::
