---
title: Windows 11
vendor: microsoft
practice: euc
order: 45
---


Windows 11 Enterprise and Education workstations (the scope of ASD's Windows 11 guide); most controls also apply to Pro, and Enterprise-only controls (Credential Guard, hotpatch) say so. Also apply to Azure Virtual Desktop session hosts and Windows 365 Cloud PCs.

::: warning
**Windows 10 is out of support (14 Oct 2025).** Security updates only through paid ESU: needs 22H2, up to three years, free for Windows 10 VMs in Windows 365 and Azure Virtual Desktop. Office 2016 and 2019 ended 14 Oct 2025; Office LTSC 2021 ended Oct 2026.
:::

## Discover

::: checklist
- **Inventory every workstation with Windows version and build (Intune).** **Devices > By platform > Windows**; export OS version. Automated asset discovery at least fortnightly (E8 ML1). See [End-of-life hardware and software review](discover-end-of-life.html).
- **Find Windows devices nobody manages (Defender for Endpoint device inventory).** **Assets > Devices**: **Managed by** = **Unknown**; **Onboarding status** = **Can be onboarded**. See [Attack surface and asset discovery](discover-attack-surface.html).
- **Flag Windows 10 and other end-of-support versions (Defender Vulnerability Management).** Recommendations > **Tags**: **EOS versions**, **Upcoming EOS versions** (up to six months ahead).
:::

## Prioritise

::: checklist
- **Check each Patch Tuesday's exploited Windows flaws the same day.** Security Update Guide notifications, **Exploited** = Yes; known issues: Microsoft 365 admin center **Health > Windows release health** (Windows Enterprise E3/E5 or Education A3/A5). Latest: [Current threats](current-threats-microsoft.html#end-user-computing). See [Rapid Exposure Assessment](prioritise-rapid-exposure.html).
- **Rank workstation vulnerabilities by exploitability (Defender Vulnerability Management, Defender for Endpoint Plan 2).** **Weaknesses** > **Threats**: **Exploit is available**, **Exploit is verified**; **Zero day** tag; watch the exposure score. See [Vulnerability scanning and pen testing](prioritise-vuln-scanning.html).
:::

## Patch

::: checklist
- **Run a Windows 11 version that still receives updates.** 24H2 Home and Pro: ended. 24H2 Enterprise and Education: 12 Oct 2027. 25H2 Enterprise: 10 Oct 2028. 26H2 Enterprise: 9 Oct 2029. ASD recommends the latest version; ML3 requires the latest or previous release. (E8: patch operating systems)
- **Replace Windows 10 devices, or enrol them in ESU as a short bridge.** ASD requires unsupported operating systems replaced from ML1. (E8: patch operating systems)
- **Apply Windows security updates within Essential Eight timeframes.** One month. ML3: 48 hours if Microsoft rates it critical or a working exploit exists, and the same rules for drivers and firmware. Latest exploited: [Current threats](current-threats-microsoft.html#end-user-computing). (E8: patch operating systems)
- **Move every device to the 2023 Secure Boot certificates.** Update both DB and KEK; OEM firmware updates where needed. 2011 Microsoft KEK and UEFI CA expired Jun 2026; Windows Production PCA 2011 on 19 Oct 2026. Devices without the 2023 certificates still start but miss new early-boot protections.
- **Keep Microsoft 365 Apps on Monthly Enterprise Channel or Current Channel.** From Version 2606 (Jul 2026), Semi-Annual Enterprise Channel gets the same updates as Monthly Enterprise Channel. Each Monthly Enterprise Channel version is supported three months. Office updates within two weeks; ML3: 48 hours for critical or exploited. (E8: patch applications)
- **Remove Office 2016, Office 2019 and other unsupported Office versions.** ML1 requires removing unsupported office suites, browsers, email clients and PDF software. ASD recommends Microsoft 365 Apps. (E8: patch applications)
- **Roll out quality updates in rings (Windows Autopatch groups).** Default **Test** and **Last** rings; add rings between them (up to 15). See [Intune and ConfigMgr endpoint patching](patch-endpoints.html).
- **Pause a bad update before it spreads.** Autopatch: **Pause** the approved quality update (up to 8 hours to reach devices; resume by re-approving). Intune update rings: **Pause** (up to 35 days) or **Uninstall** the latest quality update.
:::

## Harden

### Admin access

::: checklist
- **Remove local admin rights from everyday user accounts.** Admins get a separate privileged account with no email or web access (ASD guide; E8 from ML1). Elevation: [Endpoint Privilege Management](microsoft-intune.html). (E8: restrict administrative privileges)
- **Rotate every local admin password (Windows LAPS).** Back up to Entra ID or Active Directory; `Enable password encryption`; ASD values `Password Length` 30, `Password Age (Days)` 365. Legacy Microsoft LAPS deprecated from 23H2; newer versions block its installer. Meets the ML2 managed local admin credentials requirement. (E8: restrict administrative privileges)
- **Block local accounts from network sign-in.** `Apply UAC restrictions to local accounts on network logons` (MS Security Guide templates, Security Compliance Toolkit).
- **Make every elevation prompt ask for credentials on the secure desktop.** `User Account Control: Behavior of the elevation prompt for administrators in Admin Approval Mode` = `Prompt for credentials on the secure desktop`; standard-user prompt = `Automatically deny elevation requests`.
- **Test Administrator protection before your baseline turns it on.** Available (off) from the August 2026 update; Windows 11 security baselines enable it from the October 2026 security update. Not for Cloud PCs, Azure Virtual Desktop session hosts, devices that need Hyper-V, or devices managed with Windows LAPS: keep LAPS devices on `Legacy Admin Approval Mode` until Microsoft removes that limit.
- **Turn on Credential Guard, LSA protection and memory integrity with UEFI lock (Credential Guard: Windows Enterprise E3 or E5).** On by default without UEFI lock on supported 22H2+ Enterprise. ASD: `Turn On Virtualization Based Security` with Credential Guard and code integrity `Enabled with UEFI lock`; `Configure LSASS to run as a protected process` = `Enabled with UEFI Lock`; disable WDigest. ML3 requirements, with Remote Credential Guard. (E8: restrict administrative privileges)
:::

### Configuration

::: checklist
- **Apply the Microsoft security baselines and ASD's hardening guides together.** Windows 11, Microsoft 365 Apps and Edge baselines (Security Compliance Toolkit or Intune). Browsers, Office and PDF software at ML2: the most restrictive of ASD and vendor guidance wins. (E8: user application hardening)
- **Encrypt OS, fixed and removable drives (BitLocker with TPM).** Escrow recovery keys to Entra ID or AD first: `Do not enable BitLocker until recovery information is stored`. ASD accepts the XTS-AES 128-bit default. Kernel DMA Protection: `Enumeration policy for external devices incompatible with Kernel DMA Protection` = `Block All`.
- **Require UEFI Secure Boot, TPM 2.0 and Measured Boot on every workstation.** ASD lists Secure Boot and Measured Boot as high priority; its Windows Hello for Business settings exclude TPM 1.2.
- **Enforce application control (App Control for Business).** Smart App Control switches off within 48 hours on enterprise-managed devices unless a user turns it on. Start from the Smart App Control example policy; Intune as managed installer for line-of-business apps; audit mode first. Add the [Applications that can bypass App Control](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/app-control-for-business/design/applications-that-can-bypass-appcontrol) rules (ML2) and the vulnerable driver blocklist (ML3). Review rulesets at least yearly. (E8: application control)
- **Block Office macros for users without a business need (Microsoft 365 Apps for enterprise; not Microsoft 365 Apps for business).** `VBA Macro Notification Settings` = `Disable all without notification`; turn on `Block macros from running in Office files from the Internet` and `Turn off trusted documents`; `Macro Runtime Scan Scope` = `Enable for all documents`. Macro users: `Disable all except digitally signed macros` (trusted publisher you control) plus `Only trust VBA macros that use V3 signatures`. (E8: restrict Microsoft Office macros)
- **Block Office and PDF readers from starting child processes and writing executables.** ASD's Office and Adobe Reader ASR rules, including `Block Win32 API calls from Office macros`; deploy per [Defender for Endpoint](microsoft-defender-endpoint.html). Prevent OLE package activation in Excel, PowerPoint and Word (`PackagerPrompt` = 2). (E8: user application hardening, restrict Microsoft Office macros)
- **Run PowerShell in Constrained Language Mode, signed scripts only.** An App Control policy puts interactive PowerShell into Constrained Language Mode. `Turn on Script Execution` = `Allow only signed scripts`. Windows PowerShell 2.0 removed from 24H2 from August 2025. Disable .NET Framework 3.5. (E8 ML3: user application hardening)
- **Watch baseline drift per setting (Intune security baselines).** **Endpoint security > Security baselines** > profile > **Per setting status**: fix every **Error** and **Conflict**. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Track device misconfigurations (Microsoft Secure Score for Devices).** Partial Intune support: confirm on the device before treating an Intune-set setting as misconfigured.
:::

## Validate

::: checklist
- **Turn on PowerShell module logging, script block logging and transcription.** `Turn on Module Logging` (module names `*`), `Turn on PowerShell Script Block Logging`, `Turn on PowerShell Transcription`; collect centrally. (E8 ML2: user application hardening)
- **Log command lines in process creation events.** `Include command line in process creation events`. Send workstation event logs to a central platform such as [Microsoft Sentinel](microsoft-sentinel.html), out of attackers' reach to change or delete. (E8 ML2: user application hardening)
- **Centrally log allowed and blocked application control events.** `Microsoft-Windows-CodeIntegrity/Operational`. ML2: centrally logged and protected from change. (E8: application control)
- **Onboard every workstation to Defender for Endpoint and scan for missing patches.** ML1: weekly for office suites, browsers, email clients, PDF software and security products; fortnightly for operating systems. See [Defender for Endpoint](microsoft-defender-endpoint.html). (E8: patch applications, patch operating systems)
- **Check VBS, Credential Guard and memory integrity are actually running.** `Get-CimInstance -Namespace root\Microsoft\Windows\DeviceGuard -ClassName Win32_DeviceGuard` or `msinfo32`. Configured isn't running (e.g. an incompatible driver).
- **Prove devices installed this month's quality update.** Autopatch **Quality update status report** (**Up to Date**, **Not up to Date**, **Not Ready**) or Intune **Reports > Windows Updates > Windows Update Distribution Report**; chase every device not up to date. See [Vulnerability management as a service](validate-vmaas.html).
:::

::: sources
**Sources:** [Hardening Microsoft Windows 11 workstations (ASD, September 2025)](https://www.cyber.gov.au/business-government/protecting-devices-systems/hardening-systems-applications/system-hardening/hardening-microsoft-windows-11-workstations) · [Hardening Microsoft 365, Office 2021, Office 2019 and Office 2016 (ASD)](https://www.cyber.gov.au/business-government/protecting-devices-systems/hardening-systems-applications/system-hardening/hardening-microsoft-365-office-2021-office-2019-and-office-2016) · [Restricting Microsoft Office macros (ASD)](https://www.cyber.gov.au/business-government/protecting-devices-systems/hardening-systems-applications/system-hardening/restricting-microsoft-office-macros) · [Essential Eight maturity model (ASD)](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) · [Windows hardening (ASD's Blueprint for Secure Cloud)](https://blueprint.asd.gov.au/design/endpoints/windows/security/windows-hardening/) · [Windows 11 release information](https://learn.microsoft.com/en-us/windows/release-health/windows11-release-information) · [Security baselines guide](https://learn.microsoft.com/en-us/windows/security/operating-system-security/device-management/windows-security-configuration-framework/windows-security-baselines) · [App Control for Business](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/app-control-for-business/appcontrol) · [Windows LAPS overview](https://learn.microsoft.com/en-us/windows-server/identity/laps/laps-overview) · [Credential Guard](https://learn.microsoft.com/en-us/windows/security/identity-protection/credential-guard/) · [Macros from the internet are blocked by default in Office](https://learn.microsoft.com/en-us/microsoft-365-apps/security/internet-macros-blocked) · [Windows Secure Boot certificate expiration and CA updates](https://support.microsoft.com/help/5062710)
· [Device inventory (Defender for Endpoint)](https://learn.microsoft.com/en-us/defender-endpoint/machines-view-overview) · [End-of-support software and software versions (Defender Vulnerability Management)](https://learn.microsoft.com/en-us/defender-vulnerability-management/tvm-end-of-support-software) · [Technical security notifications (MSRC)](https://www.microsoft.com/en-us/msrc/technical-security-notifications) · [How to check Windows release health](https://learn.microsoft.com/en-us/windows/deployment/update/check-release-health) · [Vulnerabilities in my organization (Defender Vulnerability Management)](https://learn.microsoft.com/en-us/defender-vulnerability-management/tvm-weaknesses) · [Mitigate zero-day vulnerabilities](https://learn.microsoft.com/en-us/defender-vulnerability-management/tvm-zero-day-vulnerabilities) · [Windows Autopatch groups overview](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/deploy/windows-autopatch-groups-overview) · [Windows Autopatch quality updates](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/manage/windows-autopatch-windows-quality-update-overview) · [Manage Windows update rings in Intune](https://learn.microsoft.com/en-us/intune/device-updates/windows/manage-update-rings) · [Monitor security baselines in Intune](https://learn.microsoft.com/en-us/intune/device-security/security-baselines/monitor-baselines) · [Microsoft Secure Score for Devices](https://learn.microsoft.com/en-us/defender-vulnerability-management/tvm-microsoft-secure-score-devices) · [Windows Autopatch quality and feature update reports](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/monitor/windows-autopatch-windows-quality-and-feature-update-reports-overview) · [Monitor Windows quality updates in Intune](https://learn.microsoft.com/en-us/intune/device-updates/windows/monitor-quality-updates)
:::
