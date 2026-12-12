---
title: Microsoft endpoints
short: Microsoft endpoints
order: 50
description: Hardening checklists for Windows 11 workstations, Microsoft Intune, Azure Virtual Desktop and Windows 365, mapped to ASD's Essential Eight and ASD's Windows 11 and Microsoft 365 Apps hardening guides.
eyebrow: End User Computing · Microsoft
---

Workstations are where most intrusions start. A user opens a malicious attachment, runs a macro or installs something they shouldn't, and the attacker works outwards from that one device. The management platform matters just as much: whoever controls Microsoft Intune can push a script, an app or a wipe to every device you own. The controls on this page close those routes: unsupported Windows and Office versions, local admin rights, unrestricted code execution, Office macros, weak admin control of Intune and exposed virtual desktops.

Most of the controls come from ASD's Essential Eight and from ASD's [Hardening Microsoft Windows 11 workstations](https://www.cyber.gov.au/business-government/protecting-devices-systems/hardening-systems-applications/system-hardening/hardening-microsoft-windows-11-workstations) and [Hardening Microsoft 365, Office 2021, Office 2019 and Office 2016](https://www.cyber.gov.au/business-government/protecting-devices-systems/hardening-systems-applications/system-hardening/hardening-microsoft-365-office-2021-office-2019-and-office-2016) guides, with the Microsoft security baselines and ASD's Blueprint for Secure Cloud showing how to deliver them. Where a control meets an Essential Eight requirement, the checklist names the mitigation strategy. Where it helps, it gives the maturity level (ML) too. ASD's guidance is to reach the same maturity level across all eight strategies before moving to a higher one. The regular backups strategy applies mostly to servers and data repositories, so it isn't covered on this page.

Start with the [at-a-glance](#at-a-glance) table, then work through the checklist for each environment you run. Session hosts and Cloud PCs are still Windows 11 devices, so apply the Windows 11 and Intune checklists to them as well. Attack surface reduction rules and Microsoft Defender for Endpoint are covered on the [Security operations](cybersecurity-microsoft-secops.html#defender-endpoint) page, and admin identity and Conditional Access on the [Identity](cybersecurity-microsoft-identity.html#entra-id) page.

## At a glance {#at-a-glance}

| Environment | Start with |
|---|---|
| [Windows 11](#windows-11) | Run a serviced Windows 11 version and replace or cover every Windows 10 device.<br>Remove local admin rights and rotate the local admin password with Windows LAPS.<br>Enforce application control with App Control for Business and Microsoft's blocklists.<br>Block Office macros from the internet and for users who don't need them.<br>Turn on Credential Guard, LSA protection and memory integrity. |
| [Microsoft Intune](#intune) | Give admins least-privilege Intune roles, scoped and just-in-time; avoid Global Administrator.<br>Require a second admin to approve scripts, apps, wipes and role changes (Multi Admin Approval).<br>Mark devices with no compliance policy as not compliant, and require compliant devices in Conditional Access.<br>Enrol corporate devices through Windows Autopilot as standard users and block personal Windows enrolment.<br>Patch with update rings or Windows Autopatch, and expedite critical fixes. |
| [Azure Virtual Desktop and Windows 365](#virtual-desktops) | Require MFA through Conditional Access on the Azure Virtual Desktop, Windows 365 and Windows Cloud Login apps.<br>Never give session hosts a public IP address or open inbound port 3389.<br>Turn on screen capture protection and watermarking for sensitive desktops.<br>Restrict drive, clipboard, printer and USB redirection.<br>Rebuild session hosts from a patched image every month. |

## Licensing and add-ons {#add-ons}

Many controls on this page are part of Windows itself. The ones below depend on licence tier. See [Licensing](add-ons-microsoft.html#licensing) for how the Microsoft 365 plans fit together.

| Capability | Licence | What it does here |
|---|---|---|
| Microsoft Intune Plan 1 | Included in Microsoft 365 E3 and E5 | Enrols and configures devices, deploys security baselines, and evaluates compliance. |
| Intune Plan 2, Remote Help and Advanced Analytics | Included in Microsoft 365 E3 and E5 from July 2026; otherwise sold as separate add-ons or in the Intune Suite | Adds remote help-desk support with role-based access and endpoint analytics. |
| Endpoint Privilege Management | Included in Microsoft 365 E5 from July 2026; otherwise Intune Suite or add-on | Lets standard users run approved tasks elevated, so they don't need local admin rights. |
| [Conditional Access](add-ons-microsoft.html#entra-id-p1-p2) | Entra ID P1 | Requires MFA and compliant devices before users reach company data or virtual desktops. |
| [Privileged Identity Management](add-ons-microsoft.html#entra-id-p1-p2) | Entra ID P2 or Entra ID Governance | Makes Intune admin roles just-in-time. |
| Windows Autopatch | Microsoft 365 Business Premium, A3 or higher, E3 or higher, or F3 | Automates Windows, Microsoft 365 Apps, Edge and Teams updates, plus drivers and firmware. |
| Hotpatch | Windows 11 Enterprise E3 or E5, Microsoft 365 F3, Windows 11 Education A3 or A5, Microsoft 365 Business Premium, or Windows 365 Enterprise | Applies monthly security updates without a restart, outside the quarterly baseline months. |
| Credential Guard | Windows Enterprise E3 or E5, or Windows Education A3 or A5 | Isolates credentials in virtualisation-based security. Not available in Windows Pro. |
| BitLocker, App Control for Business, security baselines | Windows Pro or higher | Encrypts drives, enforces application control and applies Microsoft's recommended settings. |
| Windows LAPS | Free; backup to Entra ID needs Entra ID Free or higher | Rotates and escrows each device's local admin password. |
| [Microsoft Defender for Endpoint](add-ons-microsoft.html#defender-plans) | Defender for Endpoint Plan 1 or Plan 2, Microsoft 365 E3 or E5, Windows Enterprise E3 or E5, or Microsoft Defender Suite (the licences Microsoft lists for multi-session session hosts) | Provides attack surface reduction, EDR and vulnerability data, and feeds device risk into Intune compliance. |
| Azure Virtual Desktop access | Microsoft 365 E3, E5, A3, A5, F3, Business Premium or Student Use Benefit, Windows Enterprise E3 or E5, Windows Education A3 or A5, or Windows VDA per user | Lets internal users connect to Windows 11 Enterprise and multi-session session hosts. |
| Windows 10 Extended Security Updates | Paid per device for organisations; no extra cost for Windows 10 VMs in Windows 365 and Azure Virtual Desktop | Gives Windows 10 22H2 security updates for up to three years after end of support. |

## Windows 11 {#windows-11}

This checklist covers Windows 11 Enterprise and Education workstations, which is the scope of ASD's Windows 11 hardening guide. Most controls also apply to Windows 11 Pro. Where a control needs Enterprise (Credential Guard, hotpatch), the bullet says so. Apply this checklist to Azure Virtual Desktop session hosts and Windows 365 Cloud PCs too.

::: sources
**Sources:** [Hardening Microsoft Windows 11 workstations (ASD, September 2025)](https://www.cyber.gov.au/business-government/protecting-devices-systems/hardening-systems-applications/system-hardening/hardening-microsoft-windows-11-workstations) · [Hardening Microsoft 365, Office 2021, Office 2019 and Office 2016 (ASD)](https://www.cyber.gov.au/business-government/protecting-devices-systems/hardening-systems-applications/system-hardening/hardening-microsoft-365-office-2021-office-2019-and-office-2016) · [Restricting Microsoft Office macros (ASD)](https://www.cyber.gov.au/business-government/protecting-devices-systems/hardening-systems-applications/system-hardening/restricting-microsoft-office-macros) · [Essential Eight maturity model (ASD)](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) · [Windows hardening (ASD's Blueprint for Secure Cloud)](https://blueprint.asd.gov.au/design/endpoints/windows/security/windows-hardening/) · [Windows 11 release information](https://learn.microsoft.com/en-us/windows/release-health/windows11-release-information) · [Security baselines guide](https://learn.microsoft.com/en-us/windows/security/operating-system-security/device-management/windows-security-configuration-framework/windows-security-baselines) · [App Control for Business](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/app-control-for-business/appcontrol) · [Windows LAPS overview](https://learn.microsoft.com/en-us/windows-server/identity/laps/laps-overview) · [Credential Guard](https://learn.microsoft.com/en-us/windows/security/identity-protection/credential-guard/) · [Macros from the internet are blocked by default in Office](https://learn.microsoft.com/en-us/microsoft-365-apps/security/internet-macros-blocked) · [Windows Secure Boot certificate expiration and CA updates](https://support.microsoft.com/help/5062710)
:::

::: warning
**Windows 10 reached end of support on 14 October 2025.** Windows 10 devices outside the paid Extended Security Updates (ESU) program no longer get security updates. ESU needs Windows 10, version 22H2, and gives organisations security updates for up to three years after end of support. It is free for Windows 10 VMs in Windows 365 and Azure Virtual Desktop. Office 2016 and Office 2019 also reached end of support on 14 October 2025, and Office LTSC 2021 support ended in October 2026.
:::

### Patch and lifecycle

::: checklist
- **Run a Windows 11 version that still receives updates.** Version 24H2 Home and Pro have reached end of updates. 24H2 Enterprise and Education are serviced until 12 October 2027. 25H2 Enterprise is serviced until 10 October 2028, and 26H2 Enterprise until 9 October 2029. ASD recommends the latest version, and ML3 requires the latest or previous release (Essential Eight: patch operating systems).
- **Replace Windows 10 devices, or enrol them in ESU until you can.** ASD requires unsupported operating systems to be replaced from ML1. Treat ESU as a short bridge, not a destination (Essential Eight: patch operating systems).
- **Apply Windows security updates within Essential Eight timeframes.** Workstations need updates within one month of release. At ML3, apply them within 48 hours when Microsoft rates the vulnerability critical or a working exploit exists. ML3 applies the same rules to drivers and firmware. See [Current threats](current-threats-microsoft.html#end-user-computing) for the latest exploited Windows vulnerabilities (Essential Eight: patch operating systems).
- **Move every device to the 2023 Secure Boot certificates.** The 2011 Microsoft KEK and UEFI CA certificates expired in June 2026, and the Windows Production PCA 2011 on 19 October 2026. Devices without the 2023 certificates still start, but they miss new early-boot protections. Update both the DB and KEK, and get firmware updates from your OEM where needed.
- **Keep Microsoft 365 Apps on Monthly Enterprise Channel or Current Channel.** From Version 2606 (July 2026), devices on Semi-Annual Enterprise Channel get the same updates as Monthly Enterprise Channel. Each Monthly Enterprise Channel version is supported for three months. Apply Office updates within two weeks, or within 48 hours at ML3 for critical or exploited vulnerabilities (Essential Eight: patch applications).
- **Remove Office 2016, Office 2019 and other unsupported Office versions.** ML1 requires unsupported office suites, browsers, email clients and PDF software to be removed. ASD recommends Microsoft 365 Apps (Essential Eight: patch applications).
:::

### Lock down administration

::: checklist
- **Remove local admin rights from everyday user accounts.** Give staff who administer systems a separate privileged account with no email or web access, as ASD's guide recommends and the Essential Eight requires from ML1. Use [Endpoint Privilege Management](#intune) for tasks that need elevation (Essential Eight: restrict administrative privileges).
- **Rotate every local admin password with Windows LAPS.** Back passwords up to Entra ID or Active Directory, turn on `Enable password encryption`, and use ASD's values: `Password Length` 30 and `Password Age (Days)` 365. Legacy Microsoft LAPS is deprecated from Windows 11 23H2, and newer Windows versions block its installer. This meets the ML2 requirement for managed local admin credentials (Essential Eight: restrict administrative privileges).
- **Block local accounts from network sign-in.** Turn on `Apply UAC restrictions to local accounts on network logons` from the MS Security Guide templates in the Security Compliance Toolkit. An attacker who steals one local password can't then reuse it across the network.
- **Make every elevation prompt ask for credentials on the secure desktop.** Set `User Account Control: Behavior of the elevation prompt for administrators in Admin Approval Mode` to `Prompt for credentials on the secure desktop`. Set the standard-user prompt to `Automatically deny elevation requests`.
- **Test Administrator protection before your baseline turns it on.** It became available, off by default, in the August 2026 update, and the Windows 11 security baselines enable it from the October 2026 security update. Microsoft says not to enable it on Cloud PCs, Azure Virtual Desktop session hosts, devices that need Hyper-V, or devices managed with Windows LAPS. Test it before you roll it out, and keep devices managed with Windows LAPS on `Legacy Admin Approval Mode` until Microsoft removes that limit.
- **Turn on Credential Guard, LSA protection and memory integrity, with UEFI lock.** On supported Windows 11 22H2 and later Enterprise devices, Credential Guard is on by default without UEFI lock. ASD's guide sets `Turn On Virtualization Based Security` with Credential Guard and code integrity `Enabled with UEFI lock`, sets `Configure LSASS to run as a protected process` to `Enabled with UEFI Lock`, and disables WDigest. These are ML3 requirements, along with Remote Credential Guard (Essential Eight: restrict administrative privileges; Credential Guard needs Windows Enterprise E3 or E5).
:::

### Harden the configuration

::: checklist
- **Apply the Microsoft security baselines and ASD's hardening guides together.** Use the Windows 11, Microsoft 365 Apps and Edge baselines from the Security Compliance Toolkit or Intune. For browsers, Office and PDF software, Essential Eight ML2 says the most restrictive of ASD and vendor guidance wins where they conflict (Essential Eight: user application hardening).
- **Encrypt OS, fixed and removable drives with BitLocker and a TPM.** Escrow recovery keys to Entra ID or Active Directory before encryption starts (`Do not enable BitLocker until recovery information is stored`). ASD's guide accepts the XTS-AES 128-bit default. Turn on Kernel DMA Protection with `Enumeration policy for external devices incompatible with Kernel DMA Protection` set to `Block All`.
- **Require UEFI Secure Boot, TPM 2.0 and Measured Boot on every workstation.** ASD lists Secure Boot and Measured Boot as high priorities, and its Windows Hello for Business settings exclude TPM 1.2.
- **Enforce application control with App Control for Business.** Smart App Control switches off within 48 hours on enterprise-managed devices unless a user turns it on, so use App Control. Start from the Smart App Control example policy, and use Intune as a managed installer for line-of-business apps. Test in audit mode first. Add the rules from [Applications that can bypass App Control](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/app-control-for-business/design/applications-that-can-bypass-appcontrol), which ML2 requires, and the vulnerable driver blocklist, which ML3 requires. Review your rulesets at least once a year (Essential Eight: application control).
- **Block Office macros for users who don't have a business need.** Set `VBA Macro Notification Settings` to `Disable all without notification`. Turn on `Block macros from running in Office files from the Internet` and `Turn off trusted documents`, and set `Macro Runtime Scan Scope` to `Enable for all documents`. Where users need macros, allow only macros signed by a trusted publisher you control (`Disable all except digitally signed macros`), and turn on `Only trust VBA macros that use V3 signatures`. These policies work in Microsoft 365 Apps for enterprise, not Microsoft 365 Apps for business (Essential Eight: restrict Microsoft Office macros).
- **Block Office and PDF readers from starting child processes and writing executables.** These are the Office and Adobe Reader attack surface reduction rules in ASD's guide, including `Block Win32 API calls from Office macros`. Deploy them as described in [Defender for Endpoint](cybersecurity-microsoft-secops.html#defender-endpoint). Also prevent OLE package activation in Excel, PowerPoint and Word (`PackagerPrompt` = 2) (Essential Eight: user application hardening, restrict Microsoft Office macros).
- **Run PowerShell in Constrained Language Mode, signed scripts only.** An App Control policy puts interactive PowerShell into Constrained Language Mode. Set `Turn on Script Execution` to `Allow only signed scripts`. Windows PowerShell 2.0 was removed from Windows 11 24H2 from August 2025. Also disable .NET Framework 3.5 (Essential Eight ML3: user application hardening).
:::

### Monitor and detect

::: checklist
- **Turn on PowerShell module logging, script block logging and transcription.** Set `Turn on Module Logging` (module names `*`), `Turn on PowerShell Script Block Logging` and `Turn on PowerShell Transcription`, and collect the events centrally (Essential Eight ML2: user application hardening).
- **Log command lines in process creation events.** Turn on `Include command line in process creation events`. Send workstation event logs to a central log platform such as [Microsoft Sentinel](cybersecurity-microsoft-secops.html#sentinel) so attackers can't change or delete them (Essential Eight ML2: user application hardening).
- **Centrally log allowed and blocked application control events.** App Control writes these to the `Microsoft-Windows-CodeIntegrity/Operational` log. ML2 requires them to be centrally logged and protected from change (Essential Eight: application control).
- **Onboard every workstation to Defender for Endpoint and scan for missing patches.** From ML1, a vulnerability scanner must check office suites, browsers, email clients, PDF software and security products every week, and operating systems every fortnight. See [Defender for Endpoint](cybersecurity-microsoft-secops.html#defender-endpoint) (Essential Eight: patch applications, patch operating systems).
- **Check that VBS, Credential Guard and memory integrity are actually running.** Query the `Win32_DeviceGuard` WMI class or check `msinfo32`. A setting can be configured while the feature isn't running, for example because a driver is incompatible.
:::

## Microsoft Intune {#intune}

This checklist covers the Intune tenant and the policies it pushes to Windows devices. An Intune admin can run scripts, deploy apps and wipe every enrolled device, so protect Intune like a domain controller. The device settings Intune applies are in the [Windows 11](#windows-11) checklist above.

::: sources
**Sources:** [Role-based access control with Microsoft Intune](https://learn.microsoft.com/en-us/intune/fundamentals/role-based-access-control/overview) · [Use Multi Admin Approval in Intune](https://learn.microsoft.com/en-us/intune/fundamentals/role-based-access-control/multi-admin-approval) · [Device compliance policies in Microsoft Intune](https://learn.microsoft.com/en-us/intune/device-security/compliance/overview) · [Windows compliance settings in Microsoft Intune](https://learn.microsoft.com/en-us/intune/device-security/compliance/ref-windows-settings) · [Learn about Intune security baselines for Windows devices](https://learn.microsoft.com/en-us/intune/device-security/security-baselines/overview) · [Overview of enrollment restrictions](https://learn.microsoft.com/en-us/intune/device-enrollment/restrictions) · [Configure Windows Autopilot profiles](https://learn.microsoft.com/en-us/autopilot/profiles) · [What is Windows Autopatch?](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/overview/windows-autopatch-overview) · [Hotpatch updates](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/manage/windows-autopatch-hotpatch-updates) · [Endpoint Privilege Management overview](https://learn.microsoft.com/en-us/intune/epm/overview) · [Automatically hide devices with cleanup rules](https://learn.microsoft.com/en-us/intune/governance/configure-cleanup-rules) · [Overview of security concepts in Windows 365](https://learn.microsoft.com/en-us/windows-365/enterprise/security) · [Device updates (ASD's Blueprint for Secure Cloud)](https://blueprint.asd.gov.au/design/platform/client/device-updates/) · [Device enrolment (ASD's Blueprint for Secure Cloud)](https://blueprint.asd.gov.au/design/platform/client/device-enrolment/)
:::

### Keep current and supported

::: checklist
- **Configure Windows update rings the way ASD's Blueprint does.** Use the General Availability Channel, allow Microsoft product updates, set quality and feature deferrals to 0 days, and keep a 10-day feature update uninstall period (Essential Eight: patch operating systems).
- **Expedite quality updates for critical or actively exploited vulnerabilities.** ASD's Blueprint enables expedited updates to deal with extreme security risks within 48 hours, which is the ML3 timeframe. Check [Current threats](current-threats-microsoft.html#end-user-computing) for the updates to expedite (Essential Eight: patch operating systems).
- **Use Windows Autopatch for Windows, Microsoft 365 Apps, Edge and Teams.** Autopatch rolls updates out in rings and also manages driver and firmware updates, which ML3 requires (Essential Eight: patch operating systems, patch applications; Business Premium, E3 or higher, A3 or higher, or F3).
- **Turn on hotpatch for eligible Windows 11 devices.** In a Windows quality update policy, set `When available, apply without restarting the device ("Hotpatch")` to `Allow`. Devices need Windows 11 24H2 or later with VBS running. They still restart for the quarterly baseline in January, April, July and October (Windows 11 Enterprise E3 or E5 and other eligible licences).
- **Move security baseline profiles to the latest version.** When Microsoft releases a new baseline version, profiles on older versions become read-only. Current versions include Windows 26H2, Microsoft 365 Apps for Enterprise 2512 and Edge 139. Don't use preview baselines in production.
:::

### Lock down administration

::: checklist
- **Give admins built-in or custom Intune roles, not Global Administrator.** Microsoft advises against Global Administrator, and against Intune Administrator for day-to-day work. Use roles such as Help Desk Operator, Policy and Profile Manager or Endpoint Security Manager, or a custom role with only the permissions needed (Essential Eight: restrict administrative privileges).
- **Scope every role assignment with scope groups and scope tags.** Choose only the groups an admin should manage, never `Add all users` or `Add all devices`. Scope tags limit which policies, apps and devices each admin can see.
- **Make Intune admin roles just-in-time (Privileged Identity Management).** Use PIM for the Intune Administrator role, or PIM for Groups with Intune RBAC role assignments. Group-based elevation can take up to 15 minutes to apply. ML3 requires just-in-time administration (Essential Eight: restrict administrative privileges; Entra ID P2 or Entra ID Governance).
- **Require a second admin to approve high-impact changes (Multi Admin Approval).** Create access policies for apps, scripts, device wipe, retire and delete, compliance policies, configuration policies and role-based access control. Approvers must be in a security group directly assigned to an Intune role. Create the role-based access control policy last: it can lock you out of the RBAC changes that Multi Admin Approval itself needs.
- **Require phishing-resistant MFA for every Intune admin (Microsoft Entra Conditional Access, Entra ID P1).** See [Microsoft Entra ID](cybersecurity-microsoft-identity.html#entra-id) for the admin sign-in policies (Essential Eight: multi-factor authentication).
- **Replace standing local admin rights with Endpoint Privilege Management.** Elevation rules let standard users run approved files elevated through a virtual account, not as local administrators. Prefer user-confirmed or support-approved rules to broad automatic rules. Use `Elevate as current user` only when an app fails otherwise (Essential Eight: restrict administrative privileges; Microsoft 365 E5 from July 2026, or Intune Suite).
:::

### Harden the configuration

::: checklist
- **Mark devices with no compliance policy as not compliant.** Set `Mark devices with no compliance policy assigned as` to `Not compliant`. The default, `Compliant`, lets an unassessed device through Conditional Access. Keep `Compliance status validity period (days)` short. The default is 30 days.
- **Make compliance check boot integrity, encryption and Defender health.** In Windows compliance policies, require `Require BitLocker`, `Require Secure Boot to be enabled on the device`, `Require code integrity`, `Firewall`, `Trusted Platform Module (TPM)`, `Antivirus`, `Microsoft Defender Antimalware` and `Real-time protection`. Use `Valid operating system builds` or `Minimum OS version` to block unpatched builds. Cloud PCs don't support BitLocker, so exclude them from the BitLocker requirement.
- **Feed Defender for Endpoint device risk into compliance.** Set `Require the device to be at or under the machine risk score` to `Clear` or `Low`. A device with an active threat then loses access until it is cleaned.
- **Require compliant devices for company data (Microsoft Entra Conditional Access, Entra ID P1).** Use the `Require device to be marked as compliant` grant. See [Microsoft Entra ID](cybersecurity-microsoft-identity.html#entra-id).
- **Enrol corporate devices through Windows Autopilot as standard users.** In the deployment profile, set `User account type` to `Standard`. With `Administrator`, the enrolling user goes straight into the local Administrators group (Essential Eight: restrict administrative privileges).
- **Block personally owned Windows devices from enrolling.** Set this in Device platform restriction. Corporate paths such as Autopilot, Group Policy, provisioning packages and device enrolment managers still work. Microsoft notes that enrolment restrictions aren't a security boundary, so rely on compliance and Conditional Access as well.
- **Deploy the Intune security baselines and resolve conflicts.** Use the Windows, Microsoft 365 Apps for Enterprise, Edge and Defender for Endpoint baselines. Check them against your configuration profiles, because the same setting can have different defaults in different baselines.
:::

### Monitor and detect

::: checklist
- **Review the Intune audit logs for admin actions and approvals.** The logs record Multi Admin Approval requests and approvals. Investigate unexpected script deployments, app assignments, wipes and role changes.
- **Check who holds which Intune permissions every quarter.** Under Tenant administration > Roles > Monitor, use `Admin permissions` and `Roles by permission` to find over-privileged accounts (Essential Eight: restrict administrative privileges).
- **Watch the compliance dashboard and Autopatch update reports.** Investigate devices that are not compliant, not up to date, or haven't reported within the validity period.
- **Hide stale devices with device cleanup rules, and clean up Entra ID too.** Set `Remove devices that haven't checked in for this many days` between 30 and 270. Cleanup only hides Intune records, so remove stale devices from Entra ID separately.
- **Review Endpoint Privilege Management elevation reports.** Unmanaged elevations show who still uses their own admin rights. Use the reports to tighten your rules and remove the remaining local admins.
:::

## Azure Virtual Desktop and Windows 365 {#virtual-desktops}

This checklist covers Azure Virtual Desktop host pools and session hosts, and Windows 365 Cloud PCs. Microsoft runs the virtualisation control plane and the physical hosts, network and datacentre. You are responsible for identity, user devices, app security, the session host operating system, deployment configuration and network controls. Session hosts and Cloud PCs are Windows 11 devices, so the [Windows 11](#windows-11) and [Intune](#intune) checklists apply too.

::: sources
**Sources:** [Security recommendations for Azure Virtual Desktop](https://learn.microsoft.com/en-us/azure/virtual-desktop/security-recommendations) · [Overview of security concepts in Windows 365](https://learn.microsoft.com/en-us/windows-365/enterprise/security) · [Licensing Azure Virtual Desktop](https://learn.microsoft.com/en-us/azure/virtual-desktop/licensing) · [Enforce Microsoft Entra multifactor authentication for Azure Virtual Desktop using Conditional Access](https://learn.microsoft.com/en-us/azure/virtual-desktop/set-up-mfa) · [Set Conditional Access policies for Windows 365](https://learn.microsoft.com/en-us/windows-365/enterprise/set-conditional-access-policies) · [Screen capture protection in Azure Virtual Desktop](https://learn.microsoft.com/en-us/azure/virtual-desktop/screen-capture-protection) · [Watermarking in Azure Virtual Desktop](https://learn.microsoft.com/en-us/azure/virtual-desktop/watermarking) · [Configure the clipboard transfer direction in Azure Virtual Desktop](https://learn.microsoft.com/en-us/azure/virtual-desktop/clipboard-transfer-direction-data-types) · [Manage device redirections for Cloud PCs](https://learn.microsoft.com/en-us/windows-365/enterprise/manage-rdp-device-redirections) · [Session host update](https://learn.microsoft.com/en-us/azure/virtual-desktop/session-host-update) · [Prerequisites for Azure Virtual Desktop](https://learn.microsoft.com/en-us/azure/virtual-desktop/prerequisites) · [Onboard Windows devices in Azure Virtual Desktop to Defender for Endpoint](https://learn.microsoft.com/en-us/defender-endpoint/onboard-windows-multi-session-device) · [Administrator protection](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/administrator-protection/)
:::

### Patch and lifecycle

::: checklist
- **Patch session host images every month and rebuild from them.** Microsoft recommends patching base images monthly. Session host update replaces session hosts from a new image in batches, after first testing one host. Test it on a non-production host pool (Essential Eight: patch operating systems, patch applications).
- **Keep running session hosts and Cloud PCs on current updates between rebuilds.** Use Windows Update or Windows Autopatch, and follow the Windows 11 timeframes above. Hotpatch is available for Windows 365 Enterprise Cloud PCs (Essential Eight: patch operating systems).
- **Build anything you add by hand into the image or Intune.** Session host update removes manual changes to files, registry keys and certificates. Deliver them through the image, Intune or Group Policy, or the security settings will silently disappear.
- **Keep users on a current Windows App or Remote Desktop client.** Screen capture protection and watermarking need supported client versions. Unsupported clients are refused once these features are on. Azure Virtual Desktop doesn't support the Remote Desktop Connection (MSTSC) client.
:::

### Lock down administration

::: checklist
- **Require MFA for every virtual desktop connection (Microsoft Entra Conditional Access, Entra ID P1).** Target the Azure Virtual Desktop app, and the Windows Cloud Login app when single sign-on is on. For Windows 365, add the Windows 365 app. Don't target the Azure Virtual Desktop Azure Resource Manager Provider app. Turn off legacy per-user MFA (Essential Eight: multi-factor authentication).
- **Set a sign-in frequency that matches your risk.** Align the frequency across your virtual desktop policies. `Every time` only works on the Windows Cloud Login app. A Conditional Access policy that targets Windows 365 also affects admin sign-ins to the Azure, Intune and Microsoft 365 portals, so scope it with care.
- **Never give session hosts a public IP address or open inbound port 3389.** Azure Virtual Desktop uses reverse connect and needs no inbound ports. If you must connect directly to troubleshoot, use just-in-time VM access in Defender for Cloud.
- **Don't give users admin rights on session hosts.** If a user really needs admin rights, give them a personal host pool. Never give admin rights in a multi-session pool, where an admin can cross into other users' sessions (Essential Eight: restrict administrative privileges).
- **Keep Administrator protection off on session hosts and Cloud PCs.** Microsoft doesn't support it there yet. If you apply the Security Compliance Toolkit baselines through Group Policy, the October 2026 update turns it on. Set `User Account Control: Configure type of Admin Approval Mode` to `Legacy Admin Approval Mode` for these machines.
:::

### Harden the configuration

::: checklist
- **Turn on screen capture protection for sensitive desktops.** Under Remote Desktop Session Host > Azure Virtual Desktop, enable `Enable screen capture protection` and choose `Block screen capture on client` or `Block screen capture on client and server`. For iOS and Android users, also apply an Intune app protection policy that blocks screen capture, and a Conditional Access policy that requires an app protection policy. Web client users need Microsoft Edge for Business with its own app protection and Conditional Access setup.
- **Turn on watermarking so leaked screenshots can be traced.** Enable `Enable watermarking`, not the deprecated setting, with the connection ID in the QR code. Look up the connection ID in Azure Virtual Desktop Insights or Log Analytics. Watermarks don't apply to RemoteApp.
- **Restrict drive, clipboard, printer and USB redirection.** Keep them off unless there is a business need, using `Do not allow drive redirection`, `Do not allow Clipboard redirection`, `Do not allow client printer redirection` and `Do not allow supported Plug and Play device redirection`. Where users need the clipboard, set `Restrict clipboard transfer from server to client` and `Restrict clipboard transfer from client to server` to `Allow plain text`.
- **Join session hosts to Microsoft Entra ID and manage them with Intune.** ASD's Blueprint uses cloud-native Entra join with Intune. Session hosts joined to Microsoft Entra Domain Services can't be managed by Intune. Group Policy only reaches hybrid-joined Cloud PCs.
- **Apply application control on session hosts; RemoteApp is not a control.** Publishing only some apps doesn't stop users launching others. Use App Control for Business, targeted at devices, as on physical workstations (Essential Eight: application control).
- **Deploy session hosts as Trusted launch VMs with Secure Boot and vTPM.** Trusted launch is the default security type in the Azure portal. Windows 365 enables Secure Boot, vTPM, memory integrity and Credential Guard on Windows 11 gallery images. Use confidential VMs for the most sensitive workloads.
- **Lock idle sessions and set disconnection limits.** Require authentication to unlock. Keep users from different organisations on separate tenants and subscriptions, not in a shared multi-session pool.
:::

### Monitor and detect

::: checklist
- **Onboard session hosts to Defender for Endpoint, one entry per desktop.** Put the non-persistent VDI onboarding script in the golden image as a startup script, but don't onboard the golden image itself. Don't use the Defender for Endpoint security baseline on VMs, because Microsoft doesn't recommend it there. See [Defender for Endpoint](cybersecurity-microsoft-secops.html#defender-endpoint).
- **Collect Azure, Entra ID and session host logs centrally.** Keep the Azure Activity Log, Entra sign-in and audit logs, and session host event logs. If you use Azure Virtual Desktop Insights, add the Azure Monitor agent back after a session host update, for example through Azure Policy, because the update doesn't install it.
- **Check both Azure Virtual Desktop sign-ins in the Entra sign-in logs.** With single sign-on on, a connection should show both the Azure Virtual Desktop and Windows Cloud Login sign-ins succeeding, with the expected Conditional Access policy applied. A missing policy is a gap in your MFA.
- **Turn on Defender for Cloud and work through its recommendations ([Secure Score](add-ons-microsoft.html#secure-score)).** Microsoft recommends the enhanced security features for vulnerability management and compliance checks across the host pool's Azure resources.
:::
