---
title: On-premises Active Directory Domain Services
vendor: microsoft
practice: security
order: 18
---

Domain controllers, the privileged accounts that manage them, and their Kerberos, NTLM and LDAP settings. Applies to on-premises and hybrid domains, including those that sync to Microsoft Entra ID.

## Discover

::: checklist
- **Inventory every domain controller in the forest at least fortnightly.** `(Get-ADForest).Domains | %{ Get-ADDomainController -Filter * -Server $_ } | Select HostName, Site, OperatingSystem, IsReadOnly`. See [Attack surface and asset discovery](discover-attack-surface.html). (E8: automated asset discovery at least fortnightly)
- **Find domain controllers without a Defender for Identity sensor (Defender for Identity).** Secure Score recommended action **Unmonitored domain controllers**.
- **Find domain-joined servers on unsupported Windows Server releases.** `Get-ADComputer -Filter 'OperatingSystem -like "*2008*" -or OperatingSystem -like "*2012*"' -Properties OperatingSystem, LastLogonDate`.
- **Confirm every Tier 0 server is a classified critical asset (Exposure Management).** **Exposure management** > **Critical assets**: domain controllers, AD CS, AD FS and Entra Connect servers.
:::

## Prioritise

::: checklist
- **Subscribe to Security Update Guide Notifications and ASD's ACSC alerts.** MSRC Technical Security Notifications; cyber.gov.au alert sign-up. See [Rapid Exposure Assessment](prioritise-rapid-exposure.html).
- **Triage each new exploited Windows Server or AD flaw against the DC inventory the same day.** CISA KEV; [Current threats](current-threats-microsoft.html#cybersecurity). Record a decision and an owner.
- **Work Defender for Identity posture assessments in Secure Score (Defender for Identity).** **Recommended actions**, category **Identity**: e.g. **Modify unsecure Kerberos delegations to prevent impersonation**, **Remove non-admin accounts with DCSync permissions**, **Disable Print spooler service on domain controllers**.
- **Fix attack-path choke points into Tier 0 first (Exposure Management).** **Attack surface** > **Attack path** > **Choke points**.
:::

## Patch

::: checklist
- **Patch from a central platform: deploy Azure Update Manager through Azure Arc for every domain controller (billed per Arc-enabled server; no extra charge with Software Assurance attestation, Windows Server pay-as-you-go or Defender for Servers Plan 2).** Assesses each DC every 24 hours, schedules maintenance windows from Patch Tuesday and reports compliance; Configuration Manager software updates is the on-premises alternative (WSUS alone is no longer developed). Tier 0: Microsoft recommends a dedicated Azure subscription and an extension allowlist (`azcmagent config set extensions.allowlist`). See [Server, IIS and .NET patching](patch-server-iis-net.html).
- **Patch exploited flaws in hours, not weeks.** Pre-approve an emergency change for DC fixes, valid during change freezes; deploy with an Azure Update Manager one-time update (or a Configuration Manager deployment with an **As soon as possible** deadline) to a pilot DC, then the rest; Hotpatch (Windows Server 2025 through Azure Arc, no extra cost) avoids the restart except in baseline months, including unplanned zero-day baselines; until the fix lands, apply Microsoft's documented workaround and contain compromised hosts with Defender for Endpoint; keep a tested rollback (uninstall the update; Hotpatch has no automatic rollback). ISM: mitigate within 1 hour and remediate within 24 hours if exploitation against you is detected or suspected; 4 and 24 hours if a working exploit exists for an internet-facing asset; 24 and 48 hours for other assets ([ISM-2183 to ISM-2186](framework.html#e8)).
- **Replace domain controllers on Windows Server 2012 / 2012 R2.** Extended support ended 10 Oct 2023: no security fixes. (E8: patch operating systems)
- **Move domain controllers off Windows Server 2016.** Extended support ends 12 Jan 2027; after that, fixes only through paid Extended Security Updates.
- **Patch domain controllers within Essential Eight timeframes.** One month; 48 hours at ML3 when critical or exploited. Fixed releases: [Current threats](current-threats-microsoft.html#cybersecurity). (E8: patch operating systems)
- **Patch domain controllers in rings: a pilot DC per site, then the rest.** One Azure Update Manager maintenance configuration per ring, dynamic scope by tag. See [Patch and config automation](patch-automation.html).
- **Apply the Microsoft security baseline for your Windows Server release.** Compare DC GPOs with the baseline in the Security Compliance Toolkit (Policy Analyzer). The Windows Server 2025 baseline disables RC4 for Kerberos.
- **Encrypt domain controller backups; restrict them to backup administrators.** They contain every password hash. (E8: regular backups)
- **Keep a tested forest recovery plan; enable the AD Recycle Bin.** Follow Microsoft's AD Forest Recovery Guide; test restores in DR exercises. `Enable-ADOptionalFeature 'Recycle Bin Feature' -Scope ForestOrConfigurationSet -Target <forest>`.
:::

## Harden

### Admin access

::: checklist
- **Tiered admin model with identity servers in Tier 0.** Tier 0: domain controllers, [AD CS](microsoft-ad-cs.html), [AD FS](microsoft-ad-fs.html), [Entra Connect](microsoft-entra-connect.html), backup servers. Never use Tier 0 credentials on lower tiers. (E8: restrict administrative privileges)
- **Administer Tier 0 only from privileged access workstations or jump servers.** Privileged accounts: no web browsing, no email, no sign-in to user workstations.
- **Minimise Domain Admins, Enterprise Admins and Administrators.** Review DCSync rights every 6 months. Revalidate privileged access every 12 months; disable it after 45 days of inactivity.
- **Privileged users in Protected Users, marked sensitive.** Set *Account is sensitive and cannot be delegated*. DC-side protections need the Windows Server 2012 R2 domain functional level or later. Never add service or computer accounts.
- **Windows LAPS for local administrator and DSRM passwords.** Local admin, break-glass and service account credentials: long, unique, unpredictable, managed. Legacy Microsoft LAPS is deprecated: migrate to Windows LAPS with encrypted password storage.
- **Run services as group Managed Service Accounts (gMSAs).** Long, automatically rotated passwords. Otherwise a unique managed password of 30+ characters. Keep service accounts out of privileged groups.
:::

### Configuration

::: checklist
- **Move Kerberos to AES; remove RC4 dependencies.** April 2026 updates set the DC default to AES-SHA1 only for accounts without an explicit setting; July 2026 updates remove the rollback setting. Find RC4 use in events 4768 and 4769 and KDCSVC events 201–209, then set `msDS-SupportedEncryptionTypes` or reset passwords on RC4-only accounts.
- **Reset the krbtgt password twice, every six months and after any suspected compromise.** Wait at least the maximum ticket lifetime (10 hours by default) between the two resets.
- **Require Kerberos pre-authentication; minimise SPNs on user accounts.** Blocks AS-REP roasting and reduces Kerberoasting targets. Accounts with SPNs: AES only, least privilege.
- **Set `ms-DS-MachineAccountQuota` to 0; remove unconstrained delegation.** `Set-ADDomain -Identity <domain> -Replace @{"ms-DS-MachineAccountQuota"="0"}`. Where delegation is needed, use resource-based constrained delegation.
- **Run only AD DS on domain controllers; protect LSASS.** No other applications. Disable Print Spooler: `Stop-Service Spooler; Set-Service Spooler -StartupType Disabled` (also stops pruning of stale printer objects in AD). LSA protection: `HKLM\SYSTEM\CurrentControlSet\Control\Lsa` `RunAsPPL` = 1. Apply Microsoft's vulnerable driver blocklist.
- **Require LDAP signing, then channel binding, on every domain controller.** *Domain controller: LDAP server signing requirements* = *Require signing* (Windows Server 2025 requires it by default unless an existing policy says otherwise; 2022 and earlier don't). Find unsigned clients with events 2887 and 2889 first. Then *Domain controller: LDAP server channel binding token requirements* = *Always* once events 3039, 3074 and 3075 show clients are ready (new Windows Server 2025 deployments default to *When supported*).
- **Disable NTLMv1 and SMBv1; reduce NTLM everywhere.** *Network security: LAN Manager authentication level* = *Send NTLMv2 response only. Refuse LM & NTLM*. `Set-SmbServerConfiguration -EnableSMB1Protocol $false` (Windows Server 2019–2025 don't install SMBv1). Find NTLM use with enhanced NTLM auditing; Microsoft plans to disable network NTLM by default in the next major Windows Server release.
:::

### Drift and posture

::: checklist
- **Watch for drift from a central platform: deploy Defender for Identity posture assessments (Defender for Identity).** Sensors check domain controllers, accounts and Group Policy against Microsoft's identity assessments (e.g. *Resolve unsecure domain configurations*, *Unmonitored domain controllers*); results in Secure Score **Recommended actions** (filter **Identity**), statuses and scores refresh every 24 hours. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Re-run Policy Analyzer against the current Microsoft baseline after every baseline release or DC GPO change.** Security Compliance Toolkit. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Review initiative and Secure Score drops that affect identity (Exposure Management).** **Exposure management** > **Exposure insights** > **Events**; Secure Score **Metrics & trends** > **Regression trend**.
- **Act on Defender for Identity alerts for high-risk directory changes (Defender for Identity).** *Suspicious additions to sensitive groups*, *Suspicious modification of domain AdminSdHolder*, *Group Policy Tampering* (a GPO change that turns off Defender Antivirus).
- **Give every accepted posture exception an owner and an expiry date.** Mark the Secure Score action **Risk accepted**; record owner, reason and expiry in its notes; re-review at expiry.
:::

## Validate

::: checklist
- **Centrally log the DC events in ASD's Appendix B; protect logs from deletion.** Include 4662, 4724, 4738, 4741, 4768, 4769, 5136 and 1102, plus privileged access and group management events. (E8: restrict administrative privileges)
- **Defender for Identity sensor on every domain controller (Defender for Identity).** v3.x sensor on Windows Server 2019 or later. Review its posture assessments in Secure Score.
- **Check `sIDHistory` weekly; alert on `msDS-KeyCredentialLink` changes.** Unexpected values signal SID History or Shadow Credentials persistence. Enable *Audit Directory Service Changes*.
- **Remove Group Policy Preference passwords from SYSVOL.** Scan for clear-text credentials at least monthly.
- **Hunt for Golden Tickets.** Service ticket requests (4769) with no matching TGT request (4768), RC4 tickets, unusual ticket lifetimes.
- **Plant canary objects in AD.** Deny read on decoy objects; alert on event 4662 for their GUIDs. Any read attempt means enumeration.
- **Confirm every domain controller runs the fixed build after each cycle.** `Get-HotFix -ComputerName <dc>` or Azure Update Manager assessment; rescan with your vulnerability scanner. See [Exposure validation](validate-exposure-tenable.html).
- **Confirm each identity posture fix closes (Defender for Identity).** Secure Score action status **Completed**; scores refresh every 24 hours. See [Vulnerability management as a service](validate-vmaas.html).
- **Test the canary-object alert after every logging or SIEM change.** Read a decoy object from a test account; confirm the event 4662 alert reaches the on-call team. See [MDR and managed SOC](validate-mdr.html).
- **Re-validate the security posture on a schedule (Defender for Identity).** Re-check the identity assessments in Secure Score and re-run Policy Analyzer against the Microsoft baseline, or an Active Directory security report such as PingCastle or Purple Knight (third-party, named by ASD); set and record a target; track the trend.
:::

::: sources
**Sources:** [ASD: Detecting and mitigating Active Directory compromises](https://www.cyber.gov.au/business-government/detecting-responding-to-threats/detecting-and-mitigating-active-directory-compromises) (last reviewed September 2026) · [ASD: Essential Eight maturity model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) · [Microsoft: Enterprise access model](https://learn.microsoft.com/en-us/security/privileged-access-workstations/privileged-access-access-model) · [Protected Users security group](https://learn.microsoft.com/en-us/windows-server/security/credentials-protection-and-management/protected-users-security-group) · [Windows LAPS overview](https://learn.microsoft.com/en-us/windows-server/identity/laps/laps-overview) · [Beyond RC4 for Windows authentication](https://www.microsoft.com/en-us/windows-server/blog/2025/12/03/beyond-rc4-for-windows-authentication) · [KB5073381: Kerberos KDC usage of RC4 (CVE-2026-20833)](https://support.microsoft.com/en-us/kb/5073381) · [Advancing Windows security: disabling NTLM by default](https://techcommunity.microsoft.com/blog/windows-itpro-blog/advancing-windows-security-disabling-ntlm-by-default/4489526) · [LDAP signing overview](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/ldap-signing) · [LDAP channel binding](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/ldap-channel-binding) · [Detect, enable, and disable SMBv1, SMBv2, and SMBv3](https://learn.microsoft.com/en-us/windows-server/storage/file-server/troubleshoot/detect-enable-and-disable-smbv1-v2-v3) · [AD Forest Recovery: reset the krbtgt password](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/forest-recovery-guide/ad-forest-recovery-reset-the-krbtgt-password) · [Microsoft Security Compliance Toolkit](https://learn.microsoft.com/en-us/windows/security/operating-system-security/device-management/windows-security-configuration-framework/security-compliance-toolkit-10)
· [ASD: Patching applications and operating systems](https://www.cyber.gov.au/publication/patching-applications-and-operating-systems) · [ASD's ACSC alerts and advisories](https://www.cyber.gov.au/alerts-and-advisories) · [MSRC technical security notifications](https://www.microsoft.com/en-us/msrc/technical-security-notifications) · [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) · [Get-ADForest](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-adforest) · [Get-ADComputer](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-adcomputer) · [Get-HotFix](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-hotfix) · [Identity security posture assessments](https://learn.microsoft.com/en-us/defender-for-identity/security-assessment) · [Identity infrastructure security assessments](https://learn.microsoft.com/en-us/defender-for-identity/security-posture-assessments/identity-infrastructure) · [Accounts security posture assessments](https://learn.microsoft.com/en-us/defender-for-identity/security-posture-assessments/accounts) · [Microsoft Entra recommendations](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/overview-recommendations) · [Critical asset management](https://learn.microsoft.com/en-us/security-exposure-management/critical-asset-management) · [Exposure Management attack paths](https://learn.microsoft.com/en-us/security-exposure-management/work-attack-paths-overview) · [Exposure Management security initiatives](https://learn.microsoft.com/en-us/security-exposure-management/initiatives) · [Secure Score history, metrics and trends](https://learn.microsoft.com/en-us/defender-xdr/microsoft-secure-score-history-metrics-trends) · [Azure Update Manager overview](https://learn.microsoft.com/en-us/azure/update-manager/overview) · [Windows Server Update Services (WSUS)](https://learn.microsoft.com/en-us/windows-server/administration/windows-server-update-services/get-started/windows-server-update-services-wsus)
· [ASD: ISM Guidelines for system management (December 2026)](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management) · [Azure Update Manager FAQ](https://learn.microsoft.com/en-us/azure/update-manager/update-manager-faq) · [Windows Server Management enabled by Azure Arc](https://learn.microsoft.com/en-us/azure/azure-arc/servers/windows-server-management-overview) · [Azure Arc security overview (Tier 0 assets)](https://learn.microsoft.com/en-us/azure/azure-arc/servers/security-overview) · [Hotpatch for Windows Server](https://learn.microsoft.com/en-us/windows-server/get-started/hotpatch) · [Introduction to software updates (Configuration Manager)](https://learn.microsoft.com/en-us/intune/configmgr/sum/understand/software-updates-introduction) · [Manually deploy software updates (Configuration Manager)](https://learn.microsoft.com/en-us/intune/configmgr/sum/deploy-use/manually-deploy-software-updates) · [Features removed or no longer developed in Windows Server](https://learn.microsoft.com/en-us/windows-server/get-started/removed-deprecated-features-windows-server) · [Take response actions on a device](https://learn.microsoft.com/en-us/defender-endpoint/respond-machine-alerts) · [Windows Server 2016 lifecycle](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2016)
· [Defender for Identity classic security alerts](https://learn.microsoft.com/en-us/defender-for-identity/alerts-mdi-classic) · [Microsoft Secure Score](https://learn.microsoft.com/en-us/defender-xdr/microsoft-secure-score)
:::
