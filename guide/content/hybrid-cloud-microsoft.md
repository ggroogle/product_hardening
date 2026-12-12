---
title: Microsoft servers and Azure
short: Microsoft servers and Azure
order: 21
eyebrow: Hybrid Cloud · Microsoft
description: How to harden Windows Server, Hyper-V hosts, SQL Server and Azure subscriptions, with lifecycle dates and Essential Eight mappings for Australian organisations.
---

Your servers, hypervisors and databases hold the data an attacker wants, and the Azure subscriptions around them can create, change or delete that infrastructure in minutes. An attacker who controls a Hyper-V host that runs your domain controllers, or an Azure Owner role, controls everything inside it.

Start with lifecycle: several Microsoft server products have just left support or will soon. Then lock down administration, harden the configuration, and make sure you would see an attack. Where a control maps to the Essential Eight, it is noted in brackets. Domain controllers, AD CS, AD FS and Microsoft Entra ID are covered on the [Identity](cybersecurity-microsoft-identity.html#active-directory) page.

Start with the at-a-glance table, then work through the checklist for each product you run. Specific security updates and exploited vulnerabilities change often, so they are listed on the [Current threats](current-threats-microsoft.html#hybrid-cloud) page rather than here.

## At a glance {#at-a-glance}

| Environment | Start with |
|---|---|
| [Windows Server](#windows-server) | Replace Windows Server 2012 and 2012 R2 now; upgrade 2016 before 12 January 2027<br>Patch within Essential Eight timeframes and report on it (Azure Update Manager through Azure Arc)<br>Rotate local administrator passwords with Windows LAPS<br>Keep RDP and Windows Admin Center off the internet; administer through jump servers<br>Apply the Microsoft security baseline, keep SMBv1 off and require SMB signing |
| [Hyper-V](#hyper-v) | Treat hosts that run domain controllers as Tier 0<br>Isolate host management, live migration and storage traffic<br>Run generation 2 VMs with Secure Boot and a virtual TPM<br>Don't start new Shielded VM or Host Guardian Service deployments<br>Keep host and VM backups where Hyper-V admins can't delete them, and test restores |
| [SQL Server](#sql-server) | Move off SQL Server 2016 and earlier; plan 2017 before 12 October 2027<br>Install the latest cumulative update or security update<br>Use Windows authentication and keep `sa` disabled<br>Encrypt connections (strict encryption on 2022 and later) and data at rest (TDE)<br>Keep `xp_cmdshell` off and turn on SQL Server Audit |
| [Azure subscriptions](#azure) | Organise subscriptions under landing zone management groups with Azure Policy<br>Require phishing-resistant MFA and make Azure roles eligible through PIM<br>No public RDP or SSH: use Azure Bastion or just-in-time access<br>Use private endpoints, and lock down Key Vault with RBAC and purge protection<br>Send Activity logs to a central workspace; lock backup vault immutability |

## Licensing and add-ons {#add-ons}

Many of the controls below are free or included with licences you may already hold. These are the ones that need a specific licence, plan or attestation.

| Capability | Licence | What it does here |
|---|---|---|
| Windows Server Management enabled by Azure Arc | Windows Server licences with active Software Assurance, subscription licences, or Windows Server pay-as-you-go through Azure Arc (Software Assurance and subscription customers attest per server) | Gives Arc-enabled servers Azure Update Manager, Change Tracking and Inventory, Azure Machine Configuration and Windows Admin Center in Azure at no extra cost. |
| Hotpatch enabled by Azure Arc | No extra cost since May 2026 for Arc-connected Windows Server 2025 Standard and Datacenter | Installs most monthly security updates without a restart. |
| Extended Security Updates enabled by Azure Arc | Paid; needs Software Assurance, SPLA or subscription licences | Keeps Windows Server 2016 on Critical and Important security updates after 12 January 2027. |
| [Microsoft Defender for Servers Plan 1 and Plan 2](add-ons-microsoft.html#defender-plans) | Defender for Cloud paid plan | Plan 1: Defender for Endpoint EDR. Plan 2 adds agentless vulnerability and malware scanning, file integrity monitoring, just-in-time VM access, and free Azure Update Manager for Arc servers. |
| [Microsoft Defender for SQL Servers on Machines](add-ons-microsoft.html#defender-plans) | Part of the Defender for Databases paid plan | Vulnerability assessment and threat detection for SQL Server on Azure VMs and Arc-enabled SQL Server. |
| [Foundational CSPM and Defender CSPM](add-ons-microsoft.html#secure-score) | Foundational CSPM is free; Defender CSPM is paid | Secure score and Microsoft cloud security benchmark recommendations (free); attack path analysis and regulatory compliance assessments such as the Australian Government ISM (paid). |
| [Microsoft Entra Privileged Identity Management](add-ons-microsoft.html#entra-id-p1-p2) | Microsoft Entra ID P2 or Microsoft Entra ID Governance | Makes Azure roles eligible and time-bound, with MFA and approval to activate. |
| [Microsoft Entra Conditional Access](add-ons-microsoft.html#entra-id-p1-p2) | Microsoft Entra ID P1 | Requires phishing-resistant MFA for Azure management. |
| Azure Bastion | Developer SKU free (dev and test only); Basic, Standard and Premium billed hourly | RDP and SSH to VMs without public IP addresses. Premium adds session recording and private-only deployment. |
| [Microsoft Sentinel](add-ons-microsoft.html#sentinel) | Paid Azure service | Collects and correlates Windows, SQL Server and Azure logs. |

## Windows Server {#windows-server}

This checklist covers Windows Server member servers, physical or virtual, on premises or in Azure. Apply it to domain controllers and other Tier 0 servers too, then add the stricter controls on the [Identity](cybersecurity-microsoft-identity.html#active-directory) page.

::: sources
**Sources:** [Windows Server 2016 - Microsoft Lifecycle](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2016) · [Plan Your Windows Server Upgrade Path](https://learn.microsoft.com/en-us/windows-server/get-started/install-upgrade-migrate) · [Prepare to deliver Extended Security Updates for Windows Server through Azure Arc](https://learn.microsoft.com/en-us/azure/azure-arc/servers/prepare-extended-security-updates) · [Hotpatch for Windows Server](https://learn.microsoft.com/en-us/windows-server/get-started/hotpatch) · [Azure Update Manager FAQ](https://learn.microsoft.com/en-us/azure/update-manager/update-manager-faq) · [Windows Server Management enabled by Azure Arc](https://learn.microsoft.com/en-us/azure/azure-arc/servers/windows-server-management-overview) · [Windows LAPS Overview: Manage Admin Passwords](https://learn.microsoft.com/en-us/windows-server/identity/laps/laps-overview) · [Remote Credential Guard](https://learn.microsoft.com/en-us/windows/security/identity-protection/remote-credential-guard) · [User access options with Windows Admin Center](https://learn.microsoft.com/en-us/windows-server/manage/windows-admin-center/plan/user-access-options) · [OSConfig Overview for Windows Server](https://learn.microsoft.com/en-us/windows-server/security/osconfig/osconfig-overview) · [Configure App Control policies in Windows Server](https://learn.microsoft.com/en-us/windows-server/security/osconfig/osconfig-how-to-configure-app-control-for-business) · [SMB security hardening in Windows Server and Windows Client](https://learn.microsoft.com/en-us/windows-server/storage/file-server/smb-security-hardening) · [Control SMB signing behavior](https://learn.microsoft.com/en-us/windows-server/storage/file-server/smb-signing) · [Features Removed or No Longer Developed in Windows Server](https://learn.microsoft.com/en-us/windows-server/get-started/removed-deprecated-features-windows-server) · [Credential Guard](https://learn.microsoft.com/en-us/windows/security/identity-protection/credential-guard/) · [Overview of Defender for Servers](https://learn.microsoft.com/en-us/azure/defender-for-cloud/defender-for-servers-overview) · [Security overview - Azure Arc](https://learn.microsoft.com/en-us/azure/azure-arc/servers/security-overview) · [Essential Eight maturity model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) (ASD)
:::

::: warning
**Windows Server 2012 and 2012 R2 are out of support.** Extended Security Updates ended on 13 October 2026, and that month's update was the last. Windows Server 2016 reaches end of support on 12 January 2027.
:::

### Patch and lifecycle

::: checklist
- **Replace or upgrade every Windows Server 2012 and 2012 R2 server.** These servers no longer get security fixes. Windows Server 2025 can upgrade a non-clustered server in place directly from 2012 R2. (Essential Eight: patch operating systems)
- **Upgrade Windows Server 2016 before 12 January 2027, or bridge with ESUs.** ESUs give Critical and Important security updates for up to three years, into January 2030. Through Azure Arc you need Connected Machine agent 1.62 or later and Software Assurance (or SPLA or subscription licences); billing starts 13 January 2027.
- **Track the remaining end-of-support dates.** Windows Server 2019 support ends 9 January 2029. Windows Server 2022 left mainstream support on 13 October 2026 and gets security updates until 14 October 2031. Windows Server 2025 is supported until 14 November 2034. Microsoft publishes these dates in US Pacific time.
- **Patch within Essential Eight timeframes.** Patch internet-facing servers within 48 hours when the vendor rates a flaw critical or a working exploit exists, otherwise within two weeks; patch other servers within one month (within 48 hours for critical flaws at Maturity Level Three). Scan internet-facing servers daily and the rest fortnightly. See [Current threats](current-threats-microsoft.html#hybrid-cloud) for the latest security updates. (Essential Eight: patch operating systems)
- **Schedule and report patching for every server (Azure Update Manager through Azure Arc).** Servers outside Azure must be Arc-enabled. Periodic assessment checks each server every 24 hours. It's free for Azure VMs, and for Arc servers with ESUs, Defender for Servers Plan 2 or attested Software Assurance; otherwise it's charged per server per month.
- **Cut restarts on Windows Server 2025 (Hotpatch through Azure Arc).** Hotpatch is available at no extra cost for Arc-connected Standard and Datacenter servers with virtualisation-based security (VBS) enabled. You still restart for the quarterly baseline and for non-security, .NET and driver updates.
:::

### Lock down administration

::: checklist
- **Rotate and back up every local administrator password (Windows LAPS).** Windows LAPS is built into Windows Server 2025, and into 2019 and 2022 from the April 2023 update. Turn on password encryption in AD; legacy Microsoft LAPS emulation mode stores passwords in clear text. (Essential Eight: restrict administrative privileges)
- **Keep RDP off the internet and allow it only from jump servers.** Restrict who can sign in with user rights assignments and Windows Firewall rules applied by Group Policy. For Azure VMs, use Azure Bastion or just-in-time access (see [Azure subscriptions](#azure)). (Essential Eight: restrict administrative privileges)
- **Stop admin credentials being left on servers you RDP into (Remote Credential Guard).** Enable `Remote host allows delegation of nonexportable credentials` on servers, and `Restrict delegation of credentials to remote servers` on admin workstations. Remote Credential Guard needs Kerberos and doesn't work through RD Gateway or Connection Broker; for helpdesk sessions use Restricted Admin mode.
- **Run Windows Admin Center on a hardened gateway that only admins can reach.** Windows Admin Center doesn't enforce a security boundary itself. Limit the gateway users and gateway administrators groups, and use Microsoft Entra authentication (for Conditional Access and MFA) or smartcard groups. Each release is supported only until 30 days after the next, so update promptly.
- **Delegate limited roles instead of local admin (Windows Admin Center role-based access control).** It configures a Just Enough Administration endpoint on each server, with Administrators, Readers and Hyper-V Administrators roles that don't grant RDP or PowerShell.
- **Manage Arc-enabled servers without inbound ports (Windows Admin Center in Azure).** It's included with Windows Server Management enabled by Azure Arc for Windows Server 2016 and later, and needs no VPN or public IP address.
- **Lock down the Azure Arc agent on Tier 0 servers.** Put them in a dedicated subscription and treat its Owners as local admins. Run `azcmagent config set incomingconnections.enabled false`, disable machine configuration if unused (`guestconfiguration.enabled false`), and set `extensions.allowlist` to only the extensions you need.
:::

### Harden the configuration

::: checklist
- **Apply the Microsoft security baseline and correct drift.** On Windows Server 2025, apply the role-aware baseline with OSConfig (PowerShell, Windows Admin Center or Azure Policy machine configuration) and turn on drift control. For earlier versions, use the baselines in the Security Compliance Toolkit. OSConfig can also apply Microsoft's default App Control for Business policy on Windows Server 2025; run it in audit mode first. The Essential Eight requires application control on internet-facing servers at Maturity Level Two and on all servers at Level Three. (Essential Eight: application control)
- **Install Server Core wherever the role allows.** It has no desktop, a smaller code base and a smaller attack surface. Manage it remotely with PowerShell, Windows Admin Center or RSAT.
- **Keep SMBv1 off.** Windows Server 2019 to 2025 don't install it. Check with `Get-WindowsOptionalFeature -Online -FeatureName SMB1Protocol` and remove it with `Disable-WindowsOptionalFeature -Online -FeatureName SMB1Protocol`. Windows Server 2028 (preview) no longer includes it.
- **Require SMB signing in both directions.** Windows Server 2025 requires signing on outbound connections by default; earlier versions only require it for SYSVOL and NETLOGON and for domain controller clients. Run `Set-SmbServerConfiguration -RequireSecuritySignature $true` and `Set-SmbClientConfiguration -RequireSecuritySignature $true`. Fix or replace devices that can't sign rather than turning signing off.
- **Use the Windows Server 2025 SMB controls.** The SMB client can require encryption for all outbound connections (off by default), block outbound NTLM, and enforce a minimum dialect such as SMB 3.1.1. The authentication rate limiter, a 2-second delay after each failed attempt, is on by default.
- **Keep Credential Guard running on member servers.** Windows Server 2025 turns it on by default for domain-joined servers that aren't domain controllers and meet the hardware requirements. Don't enable it on domain controllers (not recommended) or Exchange Server (not supported). Maturity Level Three also requires memory integrity, LSA protection and Remote Credential Guard. (Essential Eight: restrict administrative privileges)
- **Retire legacy protocols before you upgrade.** Windows Server 2025 disables TLS 1.0 and 1.1 by default and removes NTLMv1; RC4 for Kerberos is deprecated. Move applications to TLS 1.2 or later and to Negotiate (Kerberos) authentication.
:::

### Monitor and detect

::: checklist
- **Protect every server with EDR (Microsoft Defender for Servers).** Plan 1 provides Defender for Endpoint EDR. Plan 2 adds agentless vulnerability and malware scanning, file integrity monitoring, and OS update and baseline assessment. Onboard on-premises servers through Azure Arc.
- **Centralise and protect server event logs (Microsoft Sentinel).** Log privileged access and changes to privileged accounts and groups, protect the logs from change and deletion, and analyse logs from internet-facing servers promptly. (Essential Eight: restrict administrative privileges)
- **Find SMBv1 clients before you remove it.** Run `Set-SmbServerConfiguration -AuditSmb1Access $true`, then look for event ID 3000 in the `Microsoft-Windows-SMBServer/Audit` log.
- **Watch for configuration drift and unexpected change.** Use OSConfig drift control, Azure Machine Configuration and Change Tracking and Inventory to catch settings, services and files that change outside your process.
- **Revalidate privileged access every year.** Disable privileged access after 12 months unless revalidated, and after 45 days of inactivity. Review local Administrators and Remote Desktop Users groups at the same time. (Essential Eight: restrict administrative privileges)
:::

## Hyper-V {#hyper-v}

This checklist covers Hyper-V hosts on Windows Server, standalone or clustered, and the virtual machines they run. A host can read, copy or change every VM on it, so secure the host at least as strictly as the most sensitive VM.

::: sources
**Sources:** [Plan for Hyper-V security in Windows Server](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/plan/plan-hyper-v-security-in-windows-server) · [Hyper-V Generation 2 Virtual Machine Security Features](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/generation-2-virtual-machine-security-features) · [Securing Domain Controllers Against Attack](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/security-best-practices/securing-domain-controllers-against-attack) · [Features Removed or No Longer Developed in Windows Server](https://learn.microsoft.com/en-us/windows-server/get-started/removed-deprecated-features-windows-server) · [Credential Guard](https://learn.microsoft.com/en-us/windows/security/identity-protection/credential-guard/) · [Detecting and mitigating Active Directory compromises](https://www.cyber.gov.au/business-government/detecting-responding-to-threats/detecting-and-mitigating-active-directory-compromises) (ASD) · [Essential Eight maturity model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) (ASD)
:::

::: note
**Guarded Fabric and Shielded VMs are no longer in active development.** Microsoft lists them as no longer developed from Windows Server 2022, and lists Shielded VMs as removed in the Windows Server 2028 preview, with Trusted VMs as the alternative. Don't start new Shielded VM or Host Guardian Service deployments; plan existing ones around that roadmap.
:::

### Patch and lifecycle

::: checklist
- **Patch host OS, firmware and drivers on the same schedule as other servers.** Follow your vendor's firmware and driver guidance, and the Essential Eight timeframes in the [Windows Server](#windows-server) checklist. (Essential Eight: patch operating systems)
- **Run hosts on a supported Windows Server release.** A host on Windows Server 2012 R2 or 2016 puts every VM on it at risk; see the end-of-support dates in the [Windows Server](#windows-server) checklist.
- **Patch guests before production and keep integration services current.** Install the latest security updates before a VM goes into production; integration services for supported Windows guests update through Windows Update.
- **Back up hosts and VMs where Hyper-V admins can't delete the copies.** Only backup administrators should be able to change or delete backups. Encrypt backups of domain controllers and limit access to backup administrators. (Essential Eight: regular backups)
- **Test restoring VMs to a common point in time.** Make restores part of your disaster recovery exercises, including for domain controller VMs. (Essential Eight: regular backups)
:::

### Lock down administration

::: checklist
- **Treat hosts that run domain controllers as Tier 0.** Run virtual domain controllers on separate hosts, managed by the domain controller admins rather than the general virtualisation team. Keep their storage away from storage admins. ASD also classes backup servers as Tier 0.
- **Put host management on its own network and adapter.** Use a separate network with a dedicated adapter for host management, and a private network for VM configuration and virtual disk files.
- **Isolate live migration and storage traffic.** Use a dedicated network for live migration and consider IPsec on it. Use SMB 3 encryption and a private network for VM storage on SMB shares.
- **Limit who administers the host.** Add host admins to the Hyper-V Administrators group, and don't give VM administrators any rights on the host OS. (Essential Eight: restrict administrative privileges)
- **Manage hosts remotely, never as a workstation.** Don't browse or install unnecessary software on a host. If you must sign in locally, use Credential Guard; Windows Server 2025 turns it on by default for domain-joined hosts that meet the requirements.
:::

### Harden the configuration

::: checklist
- **Install hosts as Server Core.** A Hyper-V host doesn't need a desktop; manage it with PowerShell, Hyper-V Manager or Windows Admin Center from an admin workstation.
- **Apply the Windows Server security baseline to every host.** Turn on virtualisation-based protection of code integrity, and use BitLocker on host volumes that hold VM files.
- **Build generation 2 VMs with Secure Boot.** Secure Boot is on by default. Use the `Microsoft Windows` template for Windows guests and `Microsoft UEFI Certificate Authority` for Linux. Windows Server 2028 (preview) guests require generation 2.
- **Add a virtual TPM and use BitLocker inside the guest.** A vTPM lets the guest encrypt its own disks. Moving a vTPM-enabled VM to another host needs its key protector updated, so plan this for clusters and DR.
- **Turn on virtualisation-based security in Windows guests.** Credential Guard in a VM needs generation 2 and an IOMMU on the host. It protects secrets inside the VM, not from the host.
- **Turn off what you don't use.** Don't enable nested virtualisation or Discrete Device Assignment in production unless a workload needs it, and don't mount virtual disks from unknown sources on a host.
:::

### Monitor and detect

::: checklist
- **Protect hosts and guests with EDR (Microsoft Defender for Servers).** Onboard on-premises hosts through Azure Arc; on Tier 0 hosts, apply the Arc agent lock-down in the [Windows Server](#windows-server) checklist.
- **Send host security logs to your SIEM (Microsoft Sentinel).** Log privileged access to hosts and changes to Hyper-V Administrators and local Administrators. (Essential Eight: restrict administrative privileges)
- **Alert on failed and missed backup jobs.** A silent backup failure is often found only during an incident.
- **Review host administrators every quarter.** Remove leavers and anyone who no longer needs host access.
:::

## SQL Server {#sql-server}

This checklist covers SQL Server on Windows, on premises, on Azure VMs, or connected through Azure Arc. Harden the Windows Server underneath it with the [Windows Server](#windows-server) checklist first.

::: sources
**Sources:** [SQL Server 2016 - Microsoft Lifecycle](https://learn.microsoft.com/en-us/lifecycle/products/sql-server-2016) · [Servicing Models for SQL Server](https://learn.microsoft.com/en-us/troubleshoot/sql/releases/servicing-models-sql-server) · [SQL Server Security Best Practices](https://learn.microsoft.com/en-us/sql/relational-databases/security/sql-server-security-best-practices) · [Choose an Authentication Mode](https://learn.microsoft.com/en-us/sql/relational-databases/security/choose-an-authentication-mode) · [Server-Level Roles](https://learn.microsoft.com/en-us/sql/relational-databases/security/authentication-access/server-level-roles) · [TDS 8.0](https://learn.microsoft.com/en-us/sql/relational-databases/security/networking/tds-8) · [Transparent Data Encryption (TDE)](https://learn.microsoft.com/en-us/sql/relational-databases/security/encryption/transparent-data-encryption) · [Server Configuration: xp_cmdshell](https://learn.microsoft.com/en-us/sql/database-engine/configure-windows/xp-cmdshell-server-configuration-option) · [Server Configuration: clr strict security](https://learn.microsoft.com/en-us/sql/database-engine/configure-windows/clr-strict-security) · [Enable Microsoft Defender for SQL Servers on Machines](https://learn.microsoft.com/en-us/azure/defender-for-cloud/defender-for-sql-usage)
:::

::: warning
**SQL Server 2016 is out of support.** Extended support ended on 14 July 2026; security updates now need an ESU subscription. SQL Server 2017 reaches end of support on 12 October 2027.
:::

### Patch and lifecycle

::: checklist
- **Move off SQL Server 2016 and earlier, or cover them with ESUs.** SQL Server 2016 ESUs run to July 2029, and the final SQL Server 2014 ESU year ends 12 July 2027. ESUs are released only when a vulnerability is rated Critical.
- **Plan SQL Server 2017 upgrades before 12 October 2027.** CU31 was the last cumulative update for 2017; it now gets only security updates and on-demand fixes.
- **Track the remaining end-of-support dates.** SQL Server 2019 left mainstream support on 28 February 2025 and is supported until 8 January 2030. SQL Server 2022 is supported until 11 January 2033, and SQL Server 2025 until 6 January 2036.
- **Install the latest cumulative update, or the latest security update for your baseline.** Microsoft recommends the latest CU; security updates ship as GDRs through Microsoft Update. Apply them within one month of release. See [Current threats](current-threats-microsoft.html#hybrid-cloud). (Essential Eight: patch applications)
- **Back up databases and TDE certificates, separately from everyday admin accounts.** Secure backups so a common administrator account can't delete them, and keep the TDE certificate and private key with them. Test restores. (Essential Eight: regular backups)
:::

### Lock down administration

::: checklist
- **Use Windows authentication wherever possible.** It's the default and much more secure than SQL Server authentication. Use mixed mode only for applications that need it, with `Enforce password policy` on every SQL login.
- **Keep the `sa` login disabled.** Setup disables it in Windows Authentication mode. Don't enable it unless an application requires it, and never give it a blank or weak password; a uniquely named sysadmin login is safer.
- **Grant access through AD groups and least-privilege roles.** Map AD groups to SQL Server roles with the minimum permissions. Treat `securityadmin` and `CONTROL SERVER` as equivalent to `sysadmin`. On 2022 and later, use the `##MS_` roles such as `##MS_LoginManager##` and `##MS_ServerStateReader##`. (Essential Eight: restrict administrative privileges)
- **Run SQL Server services as group managed service accounts.** Windows manages and rotates the password automatically, without restarting services.
- **Separate DBA duties and require MFA for server sign-in.** Limit DBAs' ability to sign in to the OS, change error and audit logs, and install software. Require MFA for any account that can RDP to the server.
:::

### Harden the configuration

::: checklist
- **Encrypt every connection (Force Strict Encryption on SQL Server 2022 and later).** On earlier versions set `Force Encryption` to Yes and `Extended Protection` to Required in SQL Server Configuration Manager. Strict encryption uses TDS 8.0, supports TLS 1.3, and needs current drivers with `Encrypt=Strict` and a validated server certificate.
- **Test strict encryption for SQL Server 2025 features before you enforce it.** SQL Server 2025 extends TDS 8.0 to SQL Server Agent, availability groups, linked servers, replication and log shipping, with some breaking changes.
- **Encrypt data at rest (Transparent Data Encryption).** TDE covers data and log files, backups and `tempdb`, but not FILESTREAM data. Back up the certificate and private key immediately; without them you can't restore.
- **Protect the most sensitive columns (Always Encrypted).** Data is decrypted only in the client, so DBAs and attackers on the server see ciphertext. Prefer randomised encryption where queries allow.
- **Keep `xp_cmdshell` disabled.** It's off on new installations. If a legacy application needs it, enable it only for the task, then turn it off.
- **Keep `clr strict security` on.** It's `1` by default from SQL Server 2017. Sign CLR assemblies with a certificate or asymmetric key instead of setting a database to `TRUSTWORTHY ON`.
- **Install only the features and tools you need.** Don't install SSMS or admin utilities on the server, or Windows roles and features that SQL Server doesn't use.
:::

### Monitor and detect

::: checklist
- **Audit at the server level (SQL Server Audit).** A server audit applies to every database. Audit tables and columns with sensitive data; TDE changes are recorded under `DATABASE_OBJECT_CHANGE_GROUP`.
- **Scan for misconfigurations and threats (Microsoft Defender for SQL Servers on Machines).** It covers SQL Server 2012 and later on Azure VMs and, through Azure Arc, on premises. Allow outbound HTTPS to `*.<region>.arcdataservices.com`.
- **Know where sensitive data lives (SQL Data Discovery and Classification).** Label sensitive columns so you know what to encrypt and audit.
- **Send SQL audit and Windows security logs to your SIEM (Microsoft Sentinel).** Alert on new sysadmin members, `sa` sign-ins and audit changes. (Essential Eight: restrict administrative privileges)
- **Review sysadmin and other privileged logins every quarter.** Remove logins that are no longer needed.
:::

## Azure subscriptions {#azure}

This checklist covers your Azure management group and subscription structure, administrative access to Azure, and the shared services your servers rely on: networking, Key Vault, Azure Backup and logging. Microsoft Entra ID settings and Conditional Access are on the [Identity](cybersecurity-microsoft-identity.html#entra-id) page.

::: sources
**Sources:** [Management groups - Cloud Adoption Framework](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ready/landing-zone/design-area/resource-org-management-groups) · [Plan for mandatory Microsoft Entra multifactor authentication (MFA)](https://learn.microsoft.com/en-us/entra/identity/authentication/concept-mandatory-multifactor-authentication) · [Best practices for Azure RBAC](https://learn.microsoft.com/en-us/azure/role-based-access-control/best-practices) · [Regulatory compliance in Defender for Cloud](https://learn.microsoft.com/en-us/azure/defender-for-cloud/concept-regulatory-compliance-standards) · [What is Azure Bastion?](https://learn.microsoft.com/en-us/azure/bastion/bastion-overview) · [Understand Just-in-time Virtual Machine Access](https://learn.microsoft.com/en-us/azure/defender-for-cloud/just-in-time-access-overview) · [Secure your Azure Key Vault](https://learn.microsoft.com/en-us/azure/key-vault/general/secure-key-vault) · [Concept of Immutable Vault for Azure Backup](https://learn.microsoft.com/en-us/azure/backup/backup-azure-immutable-vault-concept) · [Overview of security and cyber recovery in Azure Backup](https://learn.microsoft.com/en-us/azure/backup/security-overview) · [Lock your Azure resources to protect your infrastructure](https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/lock-resources) · [Activity Log in Azure Monitor](https://learn.microsoft.com/en-us/azure/azure-monitor/fundamentals/activity-log)
:::

### Govern and keep current

::: checklist
- **Organise subscriptions under an Azure landing zone management group hierarchy.** Use an intermediate root with Platform (Identity, Management, Connectivity, Security), Landing zones (Corp, Online), Sandboxes and Decommissioned groups. Keep it to three or four levels.
- **Stop new subscriptions landing under the tenant root.** Set a default management group, such as Sandboxes, and turn on Azure RBAC authorisation for management group operations; by default any user can create management groups.
- **Enforce guardrails with Azure Policy at management group scope.** Assign policies and initiatives where all subscriptions below need the same security settings, and keep assignments at the root to a minimum.
- **Turn on Defender for Cloud everywhere and work the recommendations (Foundational CSPM, free).** The Microsoft cloud security benchmark is assigned by default and drives your secure score.
- **Track ISM alignment (Defender CSPM or another paid Defender plan).** Assign the `Australian Government ISM Protected` standard, and `APRA CPS 234 2019` if you are APRA-regulated. There is no Essential Eight standard, so map those controls yourself.
- **Patch Azure VMs on a schedule (Azure Update Manager).** It's free for Azure VMs. Use maintenance schedules and the same Essential Eight timeframes as on premises; Azure Edition images also support Hotpatch. (Essential Eight: patch operating systems)
:::

### Lock down administration

::: checklist
- **Confirm mandatory MFA is enforced for Azure management.** Enforcement covers the Azure portal, Entra and Intune admin centres, and, from 1 October 2025, create, update and delete operations through Azure CLI, PowerShell, IaC tools and the REST API. Tenants could postpone Phase 2 only until 1 July 2026; check the banners at `aka.ms/managemfaforazure` and `aka.ms/postponePhase2MFA`.
- **Require phishing-resistant MFA for Azure admins (Microsoft Entra Conditional Access, Entra ID P1).** Mandatory MFA accepts any method; the Essential Eight requires phishing-resistant MFA for privileged users at Maturity Level Two. Give break-glass accounts a passkey (FIDO2) or certificate-based authentication. (Essential Eight: multi-factor authentication)
- **Make Azure roles eligible, not permanent (Microsoft Entra PIM, Entra ID P2 or Entra ID Governance).** Require MFA and approval to activate Owner, Contributor and User Access Administrator. Give platform teams management group access only through PIM. (Essential Eight: restrict administrative privileges)
- **Keep to three or fewer subscription Owners.** Assign roles to groups, not users, at the narrowest scope. Prefer job-function roles over privileged administrator roles, and avoid wildcards in custom roles.
- **Move automation off user accounts to managed identities or service principals.** Mandatory MFA doesn't apply to workload identities, but it does break user accounts used as service accounts. Use Azure CLI 2.76 and Azure PowerShell 14.3 or later.
:::

### Harden the configuration

::: checklist
- **Never expose RDP or SSH to the internet (Azure Bastion).** VMs need no public IP; sessions run over TLS on port 443. Premium adds session recording and a private-only deployment. The free Developer SKU is for development and testing only.
- **Open management ports only on request (just-in-time VM access, Defender for Servers Plan 2).** It adds deny rules to network security groups and Azure Firewall, then opens the port for the requester's IP for a set time. It doesn't support firewalls managed by Azure Firewall Manager.
- **Reach PaaS services through private endpoints and turn off public network access.** A private endpoint doesn't block public access by itself, so also restrict access on each resource. Configure private DNS so names resolve to the private address.
- **Lock down Key Vault (Azure RBAC, purge protection).** Use the Azure RBAC permission model rather than legacy access policies, which don't support PIM. Turn on purge protection, disable public network access, use managed identities, and use one vault per application and environment.
- **Make backups immutable and protect critical operations (Azure Backup).** Soft delete is always on in public regions, 14 days by default and extendable to 180. Set the vault to immutable `Enabled and locked`, which is irreversible. Add multi-user authorisation with a Resource Guard owned by someone else. (Essential Eight: regular backups)
- **Put Delete locks on critical shared resources.** Only roles with lock permissions, such as Owner and User Access Administrator, can remove a `CanNotDelete` lock, so keep those roles in PIM. Locks cover management operations only, not data. Don't lock the resource group Azure Backup creates for restore points; backups fail.
- **Test restores, including to a separate subscription.** Use cross-subscription restore to rehearse recovery away from production. (Essential Eight: regular backups)
:::

### Monitor and detect

::: checklist
- **Send every subscription's Activity log to a central Log Analytics workspace.** Azure keeps it for only 90 days. Create a diagnostic setting on each subscription, as management group settings miss some events. Ingestion is free, and retention can extend to 12 years.
- **Turn on resource logs for key services.** Resource logs such as Key Vault access aren't collected by default. Add diagnostic settings for Key Vault, Azure Backup and other platform services.
- **Watch sign-ins as well as changes.** The Activity log doesn't record requests rejected at authentication or authorisation, so review Microsoft Entra sign-in logs for failed and non-MFA sign-ins.
- **Enable Defender for Cloud workload plans and act on alerts.** Turn on Defender for Servers, Defender for SQL Servers on Machines and Defender for Key Vault, and send alerts to [Microsoft Sentinel](add-ons-microsoft.html#sentinel).
- **Alert on role assignments, lock removals and policy changes.** These are the changes an attacker makes first to widen access or remove guardrails. (Essential Eight: restrict administrative privileges)
- **Check backup security levels.** A vault rates Excellent only with irreversible immutability or soft delete and multi-user authorisation; fix any rated Fair or Poor.
- **Revalidate Azure role assignments every year (Microsoft Entra access reviews, Entra ID P2 or Entra ID Governance).** Remove access unused for 45 days. (Essential Eight: restrict administrative privileges)
:::
