---
title: "Current threats: Microsoft"
short: Microsoft threats
order: 3
eyebrow: As at 12 December 2026
description: The Microsoft vulnerabilities being exploited now, the security updates that fix them, and the Microsoft products that have reached or are nearing end of support.
---

The Microsoft checklists in this guide tell you to "install the latest security update". This page lists the updates that matter most right now. It covers Microsoft vulnerabilities added to the CISA [Known Exploited Vulnerabilities catalogue](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) (KEV) between June 2025 and December 2026, critical alerts from ASD's ACSC, and Microsoft products that have reached end of support.

On-premises server products get the most detail: Exchange Server, SharePoint Server, Windows Server roles, AD FS and SQL Server. Microsoft fixes exploited Windows vulnerabilities in most monthly releases, so those are grouped by month under [End-user computing](#end-user-computing).

::: note
**This page is dated.** It reflects the KEV catalogue, the Microsoft Security Update Guide and ASD's ACSC alerts up to 12 December 2026, and is reviewed each quarter. Before you patch, confirm the update for your exact version in the linked [Microsoft Security Update Guide](https://msrc.microsoft.com/update-guide) entry. For new Australian alerts, check [ASD's ACSC alerts and advisories](https://www.cyber.gov.au/alerts-and-advisories).
:::

::: warning
**Act on these now (December 2026).**

- **Exchange Server SE ([CVE-2026-145693](#exchange-server)):** being exploited, and Microsoft hasn't released a permanent fix. Make sure the Microsoft mitigation is applied.
- **IIS and ASP.NET on .NET Framework ([CVE-2026-142748, CVE-2026-105519 and CVE-2026-145705](#windows-server-iis-and-.net-framework)):** ASD's ACSC has issued two critical alerts, and says Australian organisations are being exploited through CVE-2026-142748. Patch every affected server, restart it, and rotate machine keys.
:::

## Cybersecurity {#cybersecurity}

### Active Directory, AD FS and Microsoft Entra

No Microsoft vulnerabilities in AD DS, AD CS or Entra ID were added to the KEV catalogue between June 2025 and December 2026. These are the identity-related entries:

| Vulnerability | Product | Added to KEV | Impact | Fix |
|---|---|---|---|---|
| [CVE-2026-56155](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-56155) | AD FS on Windows Server 2012 to 2025 | 14 Jul 2026 | An attacker with local access to the AD FS server can gain administrator rights | July 2026 Windows Server security update (e.g. KB5099540 for Windows Server 2022, KB5099536 for Windows Server 2025) |
| [CVE-2025-33073](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2025-33073) | Windows SMB client, all supported Windows and Windows Server versions | 20 Oct 2025 | An attacker who coerces a machine to authenticate to their SMB server can gain SYSTEM | June 2025 security update |

CISA's KEV entry for CVE-2026-56155 also links to Microsoft's [AD FS decommission guide](https://learn.microsoft.com/en-us/windows-server/identity/ad-fs/decommission/adfs-decommission-guide).

**Kerberos RC4 hardening (CVE-2026-20833).** This one isn't in the KEV catalogue, but it changes how your domain controllers behave. Windows updates released from 14 April 2026 change the KDC default for `DefaultDomainSupportedEncTypes` to AES-SHA1 only (`0x18`). Updates released from July 2026 remove the `RC4DefaultDisablementPhase` registry value, which was the way to roll back. Look for the related audit events in each domain controller's System log. For any service that still needs RC4, enable RC4 explicitly in its `msDS-SupportedEncryptionTypes` attribute. See [KB5073381](https://support.microsoft.com/help/5073381).

**Microsoft Entra Connect Sync.** Upgrade to version 2.6.84.0 or later and configure application-based authentication by **7 April 2027**. After that date, synchronisation fails on older versions until you upgrade. Each 2.x version retires 12 months after a newer version is released. Version 2.6.92.0 (23 September 2026) includes security fixes. Version 1.x is unsupported and no longer synchronises. [CVE-2026-20961](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-20961) (8 December 2026, Important, CVSS 7.2) was publicly disclosed but isn't known to be exploited. An attacker who can change on-premises AD accounts could use hard matching ("Syncjacking") to take over a privileged Entra ID account. Microsoft's fix blocks hard matching to cloud accounts that hold an assigned or eligible Entra role, or that are already linked to an on-premises object. Watch Connect Sync and Cloud Sync for `InvalidHardMatch` errors, and fix the affected account mappings. See [Hardening updates for Microsoft Entra Connect Sync](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/harden-update-ad-fs-pingfederate) and the [version release history](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/reference-connect-version-history).

### Microsoft Defender

Three Defender Antivirus flaws were exploited in 2026. Defender updates its platform and engine automatically by default. Check that every device reports at least the fixed version.

| Vulnerability | Added to KEV | Impact | Fixed in |
|---|---|---|---|
| [CVE-2026-33825](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-33825) | 22 Apr 2026. Known ransomware use | Local elevation to SYSTEM | Antimalware Platform 4.18.26030.3011 |
| [CVE-2026-41091](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-41091) | 20 May 2026 | Local elevation to SYSTEM | Malware Protection Engine 1.1.26040.8 |
| [CVE-2026-45498](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-45498) | 20 May 2026 | Local denial of service | Antimalware Platform 4.18.26040.7 |

Microsoft says devices with Defender Antivirus disabled aren't exploitable, even if vulnerability scanners flag the files on disk.

### End of support and end of service

| Product | Status |
|---|---|
| Advanced Threat Analytics 1.x | Support ended 13 January 2026 |
| Microsoft Entra Connect Sync 1.x | Unsupported. Synchronisation doesn't work |
| Microsoft Entra Connect Sync versions earlier than 2.6.84.0 | Synchronisation stops on 7 April 2027 |
| Microsoft Sentinel in the Azure portal | Support ends 31 March 2027. After that, Sentinel is available only in the Microsoft Defender portal |

## Hybrid cloud {#hybrid-cloud}

### Windows Server, IIS and .NET Framework

::: warning
ASD's ACSC published critical alerts on [10 December](https://www.cyber.gov.au/alert/critical-vulnerability-in-microsoft-net-framework) and [11 December 2026](https://www.cyber.gov.au/alert/further-critical-vulnerabilities-in-microsoft-web-applications). It is aware of active exploitation of Australian organisations through CVE-2026-142748. ASD lists Exchange Server (Outlook on the web), SharePoint, Remote Desktop Web Access, WSUS and custom ASP.NET applications among the products that may be affected. .NET 5 and later, .NET Core and ASP.NET Core are not affected.
:::

| Vulnerability | Product | Added to KEV | Impact | Fix |
|---|---|---|---|---|
| [CVE-2026-142748](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748) | .NET Framework (ASP.NET) | 9 Dec 2026. Known ransomware use | Unauthenticated remote code execution through a crafted request to an ASP.NET application that allows runtime compilation (CVSS 9.8) | .NET Framework security update of 8 December 2026 |
| [CVE-2026-105519](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-105519) | IIS | 10 Dec 2026 | Unauthenticated bypass of application access restrictions, and remote code execution in the worst case. It needs an application that uses ASP.NET Forms authentication with configuration-based access restrictions | Out-of-band update of 10 December 2026: KB5143580 (Windows Server 2025), KB5143584 (2022), KB5143582 (2019), KB5143581 (2016). Restart to complete it. On 11 December, Microsoft also listed Visual Studio 2017, 2019, 2022 and 2026 updates for this flaw |
| [CVE-2026-145705](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145705) | HTTP.sys | Not in KEV (ASD critical alert) | Unauthenticated memory disclosure. ASD warns that it can expose machine keys, which can lead to remote code execution | December 2026 security update (8 December) |
| [CVE-2025-59287](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2025-59287) | Windows Server Update Services (WSUS) | 24 Oct 2025 | Unauthenticated remote code execution (CVSS 9.8) | Out-of-band update of 23 October 2025. Until it's installed, disable the WSUS role or block ports 8530 and 8531 on the host firewall |
| [CVE-2026-33824](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-33824) | IKE service extensions (IKEv2) | 18 Aug 2026 | Unauthenticated remote code execution (CVSS 9.8) | April 2026 security update. Block UDP 500 and 4500 where IKE isn't used, and allow them only from known peers where it is |

**What ASD and Microsoft say to do for the December IIS and .NET flaws:**

- **Patch first:** start with internet-facing IIS servers, then servers hosting sensitive applications, then the rest. Restart each server after patching.
- **Rotate ASP.NET machine keys:** ASD strongly recommends rotation as a precaution.
- **Check for compromise:** patching doesn't fix a server that's already compromised. Review logs for malicious web requests and unusual process creation. If you find suspicious activity, preserve logs, disk images and memory captures, then investigate.
- **Treat WAF rules as interim only:** Microsoft says Azure WAF protections don't replace the update, even for servers behind Azure Front Door.

**Source:** [MSRC customer guidance for CVE-2026-105519](https://www.microsoft.com/en-us/msrc/blog/2026/12/customer-guidance-for-the-out-of-band-iis-security-update-cve-2026-105519)

### Hyper-V

No Hyper-V vulnerabilities were added to the KEV catalogue between June 2025 and December 2026. Hyper-V hosts still need every monthly Windows Server update. They also need the 2023 Secure Boot certificates (see [Secure Boot certificates](#secure-boot-certificates)).

### SQL Server

| Vulnerability | Added to KEV | Impact | Fix |
|---|---|---|---|
| [CVE-2019-1068](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2019-1068) | 26 Aug 2026 | Remote code execution as the Database Engine service account | July 2019 security updates for SQL Server 2014, 2016 and 2017 |

This 2019 flaw was only added to the KEV catalogue in 2026. Old SQL Server builds stay exploitable for years. Keep every instance on a supported build with current updates.

### Azure

| Vulnerability | Added to KEV | Impact | What to do |
|---|---|---|---|
| [CVE-2026-139934](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-139934) | 4 Dec 2026 | Unauthenticated administrative operations, including secrets management, on Azure API Management **Classic** tiers (Developer, Basic, Standard, Premium) | Microsoft fixed the platform on 19 November 2026, but that doesn't invalidate exposed credentials. Check the Azure Service Health notice (Tracking ID MZK9-GH0). For exposed instances, rotate the credentials and secrets stored in API Management, rotate the Key Vault secrets it references, and investigate activity on the systems they grant access to. The v2 and Consumption tiers aren't affected |

**Source:** [Rotating credentials in Azure API Management](https://techcommunity.microsoft.com/blog/integrationsonazureblog/rotating-credentials-in-azure-api-management/4575478)

### End of support and end of service

| Product | Status |
|---|---|
| Windows Server 2012 and 2012 R2 | Extended support ended 10 October 2023. The final paid Extended Security Updates year (Year 3) ended 13 October 2026 |
| Windows Server 2016, Hyper-V Server 2016, IIS 10 on Windows Server 2016 | Support ends 12 January 2027 |
| System Center 2016 | Support ends 11 January 2027 |
| Windows Server 2022 | Mainstream support ended 13 October 2026. Security updates continue in extended support |
| SQL Server 2014 | Extended support ended 9 July 2024. Paid Extended Security Updates Year 3 ends 12 July 2027 |
| SQL Server 2016 | Support ended 14 July 2026. Paid Extended Security Updates are available until July 2029 |
| SQL Server 2017 | Support ends 12 October 2027 |

## Collaboration {#collaboration}

### Exchange Server

::: warning
**CVE-2026-145693 is being exploited and has no permanent fix yet.** It affects Exchange Server Subscription Edition (SE) at every update level. Exchange 2016 and 2019 are out of support, and Microsoft describes them as permanently vulnerable. Microsoft no longer tests them for vulnerabilities or releases updates for them. Exchange Online is not affected.
:::

| Vulnerability | Product | Added to KEV | Impact | Fix |
|---|---|---|---|---|
| [CVE-2026-145693](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145693) | Exchange SE, Outlook on the web | 7 Dec 2026 | An unauthenticated attacker sends a crafted email. When the user views it in Outlook on the web, the attacker's script runs in the user's session and can read or send mail as that user (CVSS 9.3) | No security update yet. Apply Microsoft's mitigation (below) |
| [CVE-2026-42897](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-42897) | Exchange SE, 2019 and 2016, Outlook on the web | 15 May 2026 | Cross-site scripting: a crafted email can run JavaScript in the user's browser | Microsoft recommends the July 2026 security updates, which also fix [CVE-2026-55008](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-55008) |
| [CVE-2023-21529](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2023-21529) | Exchange 2013, 2016 and 2019 | 13 Apr 2026. Known ransomware use | Remote code execution by an authenticated user | February 2023 security update (KB5023038) |
| [CVE-2025-53786](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2025-53786) | Exchange hybrid | Not in KEV. Subject of [CISA Emergency Directive 25-02](https://www.cisa.gov/news-events/directives/ed-25-02-mitigate-microsoft-exchange-vulnerability) (7 Aug 2025) | An attacker with admin access to an on-premises Exchange server can escalate into Exchange Online without leaving easily detected traces, because both share one service principal | April 2025 Hotfix Update or later (Exchange SE includes support). Then deploy the dedicated Exchange hybrid app and reset the shared service principal's `keyCredentials`. Reset them even if you no longer use hybrid |

**Mitigating CVE-2026-145693.** It uses the same mitigation as CVE-2026-42897. If that mitigation is still applied, the server is already covered, so don't remove it.

- **Exchange Emergency Mitigation Service:** applies the mitigation automatically on Exchange SE servers running a June 2026 or later build. It's on by default, so check it hasn't been turned off.
- **Exchange On-premises Mitigation Tool:** for servers that can't use the service (for example, air-gapped servers), download the latest version from [aka.ms/UnifiedEOMT](https://aka.ms/UnifiedEOMT) and run `.\EOMT.ps1 -CVE "CVE-2026-145693"` from an elevated Exchange Management Shell. The MSRC FAQ still says to specify CVE-2026-42897. Don't: the current tool treats servers with the July 2026 or later update as fixed for CVE-2026-42897, so it skips them.
- **Confirm it's applied:** run the [Exchange Health Checker](https://aka.ms/ExchangeHealthChecker).
- **Know its limits:** the mitigation doesn't protect Outlook on the web sessions in Internet Explorer or Edge in IE mode. Known side effects include broken calendar printing in Outlook on the web.

**December 2026 Exchange SE update.** Microsoft released the December 2026 security update for Exchange SE RTM on 8 December 2026, and added one for CU1 on 10 December. They don't fix CVE-2026-145693, but you should install them. Microsoft also says to install the .NET Framework update for CVE-2026-142748 on every Exchange server. Exchange SE CU1 (10 December 2026) needs a new product key. After installing CU1, install the latest security update.

**Sources:** [Addressing the Exchange Server December 2026 vulnerability](https://techcommunity.microsoft.com/blog/exchange/addressing-the-exchange-server-december-2026-vulnerability-cve-2026-145693/4579588) · [Released: December 2026 Exchange Server Security Updates](https://techcommunity.microsoft.com/blog/exchange/released-december-2026-exchange-server-security-updates/4579442) · [Released: Exchange SE CU1](https://techcommunity.microsoft.com/blog/exchange/released-exchange-subscription-edition-se-cumulative-update-1/4581076)

### SharePoint Server

**ToolShell (July 2025).** Attackers chained [CVE-2025-49706](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2025-49706) and [CVE-2025-49704](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2025-49704) (added to KEV on 22 July 2025) with their patch bypasses, including [CVE-2025-53770](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2025-53770) (Critical, CVSS 9.8, added to KEV on 20 July 2025). Together they allowed unauthenticated remote code execution on internet-facing on-premises SharePoint servers. Microsoft named the attackers as Linen Typhoon and Violet Typhoon, and Storm-2603, which deployed Warlock ransomware. SharePoint Online was not affected.

- **Updates:** KB5002768 (Subscription Edition), KB5002754 plus language pack KB5002753 (2019), and KB5002760 plus KB5002759 (2016).
- **After updating:** turn on AMSI integration in Full Mode and run Defender Antivirus on every SharePoint server. Rotate the ASP.NET machine keys with `Set-SPMachineKey` or the Machine Key Rotation Job, then run `iisreset` on every server.

**Source:** [Disrupting active exploitation of on-premises SharePoint vulnerabilities](https://www.microsoft.com/en-us/security/blog/2025/07/22/disrupting-active-exploitation-of-on-premises-sharepoint-vulnerabilities/)

**Exploited in 2026.** Eight more SharePoint Server flaws were added to the KEV catalogue in 2026. Install the latest security update for your version, and confirm each farm is at or above the build in each MSRC entry. MSRC lists the matching SharePoint 2019 and 2016 packages for every flaw.

| Vulnerability | Added to KEV | Impact | Security update (Subscription Edition KB) |
|---|---|---|---|
| [CVE-2026-20963](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-20963) | 18 Mar 2026 | Unauthenticated remote code execution (CVSS 9.8) | January 2026 (KB5002822) |
| [CVE-2026-32201](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-32201) | 14 Apr 2026 | Unauthenticated spoofing | April 2026 (KB5002853) |
| [CVE-2026-45659](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-45659) | 1 Jul 2026. Known ransomware use | Remote code execution by any user with Site Member rights | May 2026 (KB5002863) |
| [CVE-2026-56164](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-56164) | 14 Jul 2026 | Unauthenticated elevation of privilege | July 2026 (KB5002882) |
| [CVE-2026-58644](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-58644) | 16 Jul 2026 | Remote code execution (Critical, CVSS 9.8) | July 2026 (KB5002873) |
| [CVE-2026-50522](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-50522) | 22 Jul 2026 | Remote code execution (Critical, CVSS 9.8) | July 2026 (KB5002882) |
| [CVE-2026-55040](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-55040) | 18 Aug 2026 | Authentication bypass that allows an anonymous connection (Critical, CVSS 9.1) | July 2026 (KB5002882) |
| [CVE-2026-65660](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-65660) | 25 Sep 2026 | Remote code execution by a low-privileged authenticated user | August 2026 (KB5002893) |

For CVE-2026-56164, Microsoft also recommends AMSI scanning of SharePoint and IIS worker processes, with Request Body Scan mode set to Full. SharePoint 2016 and 2019 reached end of support on 14 July 2026. Microsoft still listed August 2026 updates for them for CVE-2026-65660, but don't plan on further fixes. Move to SharePoint Server Subscription Edition or SharePoint Online.

### Exchange Online, SharePoint Online and Teams

Exchange Online and SharePoint Online weren't affected by the on-premises Exchange and SharePoint flaws above. No Teams vulnerabilities were added to the KEV catalogue in this period. Two Exchange Online retirements affect how apps connect:

- **SMTP AUTH with Basic authentication:** at the end of December 2026, it's turned off by default for existing tenants, though admins can turn it back on. Tenants created after December 2026 can't use it by default. Microsoft will announce the final removal date in the second half of 2027. Move apps and devices that send mail to OAuth. See [Updated Exchange Online SMTP AUTH Basic Authentication deprecation timeline](https://techcommunity.microsoft.com/blog/exchange/updated-exchange-online-smtp-auth-basic-authentication-deprecation-timeline/4489835).
- **Exchange Web Services (EWS) in Exchange Online:** blocked from 1 October 2026 in tenants where `EWSEnabled` was still unset. Admins can turn it back on until April 2027, and it's permanently turned off on 1 April 2027. Apps must move to Microsoft Graph. EWS in Exchange Server isn't being retired. See [Exchange Online EWS, your time is almost up](https://techcommunity.microsoft.com/blog/exchange/exchange-online-ews-your-time-is-almost-up/4492361).

### End of support and end of service

| Product | Status |
|---|---|
| Exchange Server 2016 and 2019 | Support ended 14 October 2025. The paid Extended Security Update program ended in October 2026 and won't be extended. Microsoft releases no further updates. Move to Exchange Server SE or Exchange Online |
| SharePoint Server 2016 and 2019, Project Server 2016 and 2019 | Support ended 14 July 2026 |
| SharePoint Designer 2013 and InfoPath 2013 | Support ended 14 July 2026 |
| Skype for Business Server 2015 and 2019 | Support ended 14 October 2025 |
| Exchange Online SMTP AUTH with Basic authentication | Off by default for existing tenants from the end of December 2026. Final removal date to be announced in the second half of 2027 |
| Exchange Web Services in Exchange Online | Blocked by default from 1 October 2026. Permanently turned off on 1 April 2027 |

## End-user computing {#end-user-computing}

### Windows 11 and Windows 10

Microsoft fixed exploited Windows vulnerabilities in most monthly security updates in this period. You don't need to track each one. Install every monthly cumulative update within your patching timeframe (Essential Eight: patch operating systems). These Windows client vulnerabilities from this period are in the KEV catalogue:

| Security update | Exploited vulnerabilities (KEV) |
|---|---|
| June 2025 | [CVE-2025-33053](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2025-33053) Internet Shortcut files remote code execution |
| October 2025 | [CVE-2025-24990](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2025-24990) Agere Modem driver, [CVE-2025-59230](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2025-59230) Remote Access Connection Manager (both elevation of privilege) |
| November 2025 | [CVE-2025-62215](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2025-62215) Windows kernel, [CVE-2025-60710](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2025-60710) Host Process for Windows Tasks (both elevation of privilege; CVE-2025-60710 has known ransomware use) |
| December 2025 | [CVE-2025-62221](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2025-62221) Cloud Files Mini Filter Driver elevation of privilege |
| January 2026 | [CVE-2026-20805](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-20805) Desktop Window Manager information disclosure |
| February 2026 | [CVE-2026-21510](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-21510) Windows Shell and [CVE-2026-21513](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-21513) MSHTML security feature bypasses; [CVE-2026-21519](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-21519) Desktop Window Manager and [CVE-2026-21533](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-21533) Remote Desktop Services elevation of privilege; [CVE-2026-21525](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-21525) Remote Access Connection Manager denial of service |
| April 2026 | [CVE-2026-32202](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-32202) Windows Shell spoofing |
| August 2026 | [CVE-2026-68820](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-68820) Ancillary Function Driver for WinSock elevation of privilege |
| September 2026 | [CVE-2026-81963](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-81963) Windows Update Stack and [CVE-2026-85880](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-85880) ALPC (both elevation of privilege) |
| October 2026 | [CVE-2026-96951](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-96951) Windows Shell security feature bypass |

The December 2026 update (8 December) fixed no exploited Windows client flaws. It did fix a publicly disclosed one: [CVE-2026-135312](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-135312), a Windows Narrator lock screen bypass that needs physical access. It affects Windows 11 24H2 and later and Windows Server 2025, on devices that offer a Microsoft account sign-in option.

CISA also added older Windows, Internet Explorer, DirectX, VBA and Office flaws from 2007 to 2023 to the KEV catalogue in this period. Most of them threaten systems that are already unsupported, so replace or isolate those systems. The two newest, Windows Common Log File System driver flaws from 2021 and 2023, are fixed in current cumulative updates.

#### Secure Boot certificates {#secure-boot-certificates}

The Microsoft Secure Boot certificates from 2011 expired in 2026: Microsoft Corporation KEK CA 2011 on 24 June, Microsoft UEFI CA 2011 on 27 June, and Microsoft Windows Production PCA 2011 on 19 October. Devices without the 2023 replacement certificates still start and install normal Windows updates. They no longer receive new protections for the early boot process, such as Boot Manager, DB and DBX updates. Update both the KEK and the DB on every Windows device and server. Microsoft manages this for many devices. If you manage updates yourself, follow [Windows Secure Boot certificate expiration and CA updates](https://support.microsoft.com/help/5062710).

### Office and Microsoft 365 Apps

| Vulnerability | Product | Added to KEV | Impact | Fix |
|---|---|---|---|---|
| [CVE-2026-21509](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-21509) | Microsoft 365 Apps, Office 2016 to LTSC 2024 | 26 Jan 2026 | A malicious file bypasses Office's OLE protections when opened | Microsoft 365 Apps and Office 2021 and later: protected by a service-side change once the apps are restarted. Office 2016 and 2019: security update of 26 January 2026 (KB5002713 for Office 2016) |
| [CVE-2026-21514](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-21514) | Word | 10 Feb 2026 | Security feature bypass when a malicious file is opened | February 2026 security update |
| [CVE-2026-124194](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-124194) | Outlook in Microsoft 365 Apps, Office LTSC 2021 and LTSC 2024 | 10 Nov 2026 | Opening a crafted message file makes Outlook connect to an attacker's server without the usual warning, which exposes the user's NTLMv2 hash | November 2026 update |

### Intune and Configuration Manager

No Intune vulnerabilities were added to the KEV catalogue in this period.

| Vulnerability | Added to KEV | Impact | Fix |
|---|---|---|---|
| [CVE-2024-43468](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2024-43468) Configuration Manager | 12 Feb 2026 | Unauthenticated SQL injection that lets an attacker run commands on the site server or its database (CVSS 9.8) | In-console update KB29166583 for versions 2303, 2309 and 2403, or a later supported version |

### End of support and end of service

| Product | Status |
|---|---|
| Windows 10 (Home, Pro, Enterprise, Education) | Support ended 14 October 2025. Organisations can buy Extended Security Updates for up to three years after that date. They're free for Windows 10 virtual machines in Windows 365, Azure Virtual Desktop and Azure |
| Windows 10 Enterprise 2016 LTSB | Support ended 13 October 2026 |
| Windows 10 Enterprise LTSC 2021 | Support ends 12 January 2027 |
| Windows 11 Home and Pro, version 24H2 | Servicing ended 13 October 2026 |
| Windows 11 Enterprise and Education, version 23H2 | Servicing ended 10 November 2026 |
| Windows 11 Enterprise and Education, version 24H2 | Servicing ends 12 October 2027 |
| Office 2016 and Office 2019 | Support ended 14 October 2025 |
| Office 2021 and Office LTSC 2021 | Support ended 13 October 2026 |
| Configuration Manager, version 2409 | Servicing ended 6 June 2026 |

::: sources
**Sources:** [CISA Known Exploited Vulnerabilities catalogue](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) · [Microsoft Security Update Guide](https://msrc.microsoft.com/update-guide) · [ASD's ACSC: Critical vulnerability in Microsoft .NET Framework](https://www.cyber.gov.au/alert/critical-vulnerability-in-microsoft-net-framework) · [ASD's ACSC: Further critical vulnerabilities in Microsoft web applications](https://www.cyber.gov.au/alert/further-critical-vulnerabilities-in-microsoft-web-applications) · [Ending Support in 2025](https://learn.microsoft.com/en-us/lifecycle/end-of-support/end-of-support-2025) · [Ending Support in 2026](https://learn.microsoft.com/en-us/lifecycle/end-of-support/end-of-support-2026) · [Ending Support in 2027](https://learn.microsoft.com/en-us/lifecycle/end-of-support/end-of-support-2027) · [Extended Security Updates for Windows 10](https://learn.microsoft.com/en-us/windows/whats-new/extended-security-updates) · [Reminder: Exchange 2016 and 2019 ESU program ends in October 2026](https://techcommunity.microsoft.com/blog/exchange/reminder-exchange-2016-and-2019-esu-program-ends-in-october-2026/4539033) · [Microsoft Sentinel in the Microsoft Defender portal](https://learn.microsoft.com/en-us/azure/sentinel/microsoft-sentinel-defender-portal)
:::
