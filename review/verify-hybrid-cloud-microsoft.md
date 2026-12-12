# Verification: hybrid-cloud-microsoft.md (Microsoft servers and Azure)

Checked 2026-12-12 against live Microsoft Learn, Tech Community and cyber.gov.au pages. File edited in place: `guide/content/hybrid-cloud-microsoft.md`. Headings, anchors, front matter and internal links were not changed.

## Changes

1. **Essential Eight patch timeframe (Windows Server > Patch and lifecycle)**
   - Old: "...patch other servers within one month."
   - New: "...patch other servers within one month (within 48 hours for critical flaws at Maturity Level Three)."
   - Reason: one month is the Maturity Level Two requirement. At Maturity Level Three, workstations and non-internet-facing servers must also be patched within 48 hours when a flaw is critical or a working exploit exists. Without this, ML3 readers get an incomplete rule.
   - Evidence: https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model (Appendix C, Patch operating systems)

2. **Windows Server Management enabled by Azure Arc licence cell (Licensing table)**
   - Old: "...or Windows Server pay-as-you-go through Azure Arc (you attest per server)"
   - New: "...or Windows Server pay-as-you-go through Azure Arc (Software Assurance and subscription customers attest per server)"
   - Reason: Microsoft enrols pay-as-you-go servers automatically. Only Software Assurance and subscription-licence customers have to attest.
   - Evidence: https://learn.microsoft.com/en-us/azure/azure-arc/servers/windows-server-management-overview ("Customers enrolled in Windows Server pay-as-you-go enabled by Azure Arc are enrolled in these benefits"; "customers need to explicitly attest ... or enroll in Windows Server pay-as-you-go")

3. **Resource locks (Azure > Harden the configuration)**
   - Old: "A `CanNotDelete` lock can only be removed by Owner or User Access Administrator."
   - New: "Only roles with lock permissions, such as Owner and User Access Administrator, can remove a `CanNotDelete` lock, so keep those roles in PIM."
   - Reason: the old wording overstated it. Any role with `Microsoft.Authorization/locks/*` can delete locks, including some specialised built-in roles and custom roles.
   - Evidence: https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/lock-resources ("Who can create or delete locks")

4. **Added omission: application control on servers (Windows Server > Harden the configuration, appended to the baseline bullet to keep the group at 7 bullets)**
   - Added: "OSConfig can also apply Microsoft's default App Control for Business policy on Windows Server 2025; run it in audit mode first. The Essential Eight requires application control on internet-facing servers at Maturity Level Two and on all servers at Level Three. (Essential Eight: application control)"
   - Reason: the chapter had no Essential Eight application control mapping, although application control on servers is a core E8 control at ML2 and ML3 that a server hardening reviewer would expect.
   - Evidence: https://learn.microsoft.com/en-us/windows-server/security/osconfig/osconfig-how-to-configure-app-control-for-business ; E8 maturity model (ML2: "Application control is implemented on internet-facing servers"; ML3: "...on non-internet-facing servers")

5. **Sources lines: added supporting links for claims that had no cited source**
   - Windows Server: Plan Your Windows Server Upgrade Path (direct 2012 R2 → 2025 in-place upgrade), Windows Server Management enabled by Azure Arc (included services, WAC in Azure for 2016+), User access options with Windows Admin Center (no security boundary, gateway roles, smartcard groups, RBAC roles), Configure App Control policies in Windows Server, Control SMB signing behavior (Windows Server 2025 requires outbound signing only), Features Removed or No Longer Developed in Windows Server (TLS 1.0/1.1, NTLMv1, RC4, SMBv1 removal in 2028 preview), Overview of Defender for Servers (Plan 1/Plan 2 features).
   - SQL Server: Server-Level Roles (securityadmin = sysadmin, CONTROL SERVER, `##MS_` roles).
   - Azure: Overview of security and cyber recovery in Azure Backup (security levels, MUA, cross-subscription restore).
   - I fetched each new link and confirmed its title.

## Claims confirmed (no change needed)

**Lifecycle and licensing**
- Windows Server 2016 extended support ends 12 Jan 2027 (1/13/2027 06:59 PT); ESU Years 1–3 run to Jan 2030; Arc ESU billing starts 13 Jan 2027; agent 1.62+; SA, SPLA or Server Subscription; Critical and Important updates. Sources: lifecycle/products/windows-server-2016, azure-arc/servers/prepare-extended-security-updates
- Windows Server 2012/2012 R2 ESU ended 13 Oct 2026, and that month's update was the final one. Source: prepare-extended-security-updates
- WS2019 ends 9 Jan 2029; WS2022 mainstream ended 13 Oct 2026, extended to 14 Oct 2031; WS2025 to 14 Nov 2034; dates published in PT. Source: lifecycle product pages
- WS2025 can upgrade in place from 2012 R2 (non-clustered, up to four versions). Source: windows-server/get-started/install-upgrade-migrate
- Hotpatch through Arc for WS2025 Standard/Datacenter is no extra cost (announced 19 May 2026; billing stopped 15 May 2026); VBS required; quarterly baselines; .NET, non-security and driver updates still need restarts. Sources: windows-server/get-started/hotpatch, Tech Community AzureArcBlog post 4521251
- Azure Update Manager: Arc required off-Azure; 24-hour periodic assessment; free for Azure VMs; free for Arc servers with Arc ESUs, Defender for Servers P2, SA/subscription attestation or PAYG; otherwise billed per server per month. Source: update-manager-faq
- SQL Server 2016 extended support ended 14 Jul 2026; ESU to July 2029. SQL 2014 ESU Year 3 ends 12 Jul 2027. SQL 2017 ends 12 Oct 2027; CU31 was its last CU. SQL 2019 mainstream ended 28 Feb 2025, extended to 8 Jan 2030. SQL 2022 to 11 Jan 2033; SQL 2025 to 6 Jan 2036. ESUs ship only for MSRC Critical. Sources: lifecycle product pages, troubleshoot/sql/releases/servicing-models-sql-server
- Defender for SQL Servers on Machines is part of Defender for Databases; covers SQL 2012+ on Azure VMs and Arc; needs `*.<region>.arcdataservices.com`. Source: defender-for-sql-usage
- Foundational CSPM is free (MCSB, secure score); regulatory compliance and attack path analysis are paid (Defender CSPM, or Defender for Servers plans for regulatory compliance). Standards "Australian Government ISM Protected" and "APRA CPS 234 2019" exist; there is no Essential Eight standard. Sources: concept-cloud-security-posture-management, concept-regulatory-compliance-standards, defender-for-servers-overview
- Defender for Servers P1 = MDE EDR; P2 adds agentless vulnerability and malware scanning, FIM, JIT, OS updates/baseline assessment. Source: defender-for-servers-overview
- Bastion SKUs: Developer free (dev/test); Basic, Standard and Premium billed hourly; Premium adds session recording and private-only deployment; TLS on 443; no public IP on VMs. Source: bastion-overview

**Windows Server settings**
- Windows LAPS is in WS2025 and in 2019/2022 from the April 2023 update; legacy emulation mode stores passwords in clear text. Source: laps-overview
- Remote Credential Guard policy names ("Remote host allows delegation of nonexportable credentials", "Restrict delegation of credentials to remote servers"); Kerberos only; no RD Gateway or Connection Broker; Restricted Admin mode for helpdesk. Source: remote-credential-guard
- WAC does not enforce a security boundary; gateway users and administrators; Entra auth for CA/MFA; smartcard groups; RBAC through JEA with Administrators, Readers and Hyper-V Administrators roles (no RDP/PowerShell in limited access); upgrade within 30 days to stay supported; WAC in Azure for 2016+ with no inbound ports, VPN or public IP. Sources: WAC user-access-options, WAC support policy, manage-arc-hybrid-machines
- The Arc Tier 0 lock-down commands (`incomingconnections.enabled false`, `guestconfiguration.enabled false`, `extensions.allowlist`), the dedicated subscription, and treating its owners as local admins all match the source exactly. Source: azure-arc/servers/security-overview
- OSConfig provides role-aware baselines and drift control via PowerShell, WAC and Azure Policy machine configuration. Source: osconfig-overview
- SMBv1 isn't installed on WS2019–2025 and is not included in WS2028 preview; the `Get-/Disable-WindowsOptionalFeature -FeatureName SMB1Protocol` cmdlets are correct; `-AuditSmb1Access $true` logs event 3000 in Microsoft-Windows-SMBServer/Audit. Source: detect-enable-and-disable-smbv1-v2-v3
- WS2025 requires outbound SMB signing only; earlier versions required it for SYSVOL/NETLOGON and DC clients; `Set-SmbServerConfiguration`/`Set-SmbClientConfiguration -RequireSecuritySignature $true` are correct. The client encryption mandate is off by default; NTLM blocking and dialect control exist; the rate limiter (2-second delay) is on by default. Sources: smb-security-hardening, smb-signing
- Credential Guard is on by default in WS2025 for domain-joined non-DC servers that meet requirements; not recommended on DCs; not supported on Exchange; VMs need gen 2 and a host IOMMU; it doesn't protect against the host. E8 ML3 requires memory integrity, LSA protection, Credential Guard and Remote Credential Guard. Sources: credential-guard, E8 maturity model
- WS2025 disables TLS 1.0/1.1 by default, removes NTLMv1 and deprecates RC4 in Kerberos. Source: removed-deprecated-features-windows-server

**Hyper-V**
- Every host and VM recommendation (Server Core/minimal install, firmware/drivers, no workstation use, Credential Guard for local admin, VBS code integrity, dedicated management adapter, private network for VM files, dedicated live migration network plus IPsec, SMB 3 encryption, BitLocker, baseline, Hyper-V Administrators group, no host rights for VM admins, no unknown VHDs, nesting/DDA off, gen 2 + Secure Boot, integration services through Windows Update, VBS in guests) matches the source. Source: plan-hyper-v-security-in-windows-server
- Secure Boot is on by default; templates "Microsoft Windows" and "Microsoft UEFI Certificate Authority"; moving a vTPM VM needs a key protector update. Source: generation-2-virtual-machine-security-features
- Guarded Fabric/Shielded VMs no longer developed since WS2022; Shielded VMs removed in the WS2028 preview with Trusted VMs as the alternative; WS2028 guests require gen 2. Source: removed-deprecated-features-windows-server
- Virtual DCs belong on separate hosts managed with the DCs, with storage kept away from storage admins. Source: securing-domain-controllers-against-attack. ASD classes backup servers as Tier 0 and says to encrypt DC backups and limit them to Backup Administrators. Source: ASD "Detecting and mitigating Active Directory compromises"
- E8 backups: restore to a common point in time; privileged accounts other than backup admins can't modify or delete backups (ML2). Source: E8 maturity model

**SQL Server**
- Windows authentication is the default and "much more secure"; setup disables `sa` in Windows auth mode; never use a blank or weak `sa` password; Enforce password policy. Source: choose-an-authentication-mode
- securityadmin should be treated as sysadmin; CONTROL SERVER is effectively sysadmin; `##MS_LoginManager##` and `##MS_ServerStateReader##` exist from 2022. Source: server-level-roles
- gMSA, DBA separation of duties, MFA for RDP-capable accounts, AD groups in roles, Always Encrypted randomized, server-level audit, no SSMS or tools on the server, backups secured from the common admin account, Extended Protection = Required with Force Encryption = Yes, Force Strict Encryption on 2022+. Source: sql-server-security-best-practices
- TDS 8.0 on 2022+, TLS 1.3, `Encrypt=Strict`, certificate validation, 2025 extensions to Agent, AGs, linked servers, replication and log shipping (with breaking changes). Source: tds-8
- TDE covers data and log files, backups and tempdb but not FILESTREAM; back up the cert and key immediately; `DATABASE_OBJECT_CHANGE_GROUP`. Source: transparent-data-encryption
- `xp_cmdshell` is disabled on new installs; enable it only for the task. `clr strict security` defaults to 1 from 2017; sign assemblies rather than using TRUSTWORTHY. Sources: xp-cmdshell, clr-strict-security

**Azure**
- ALZ hierarchy (intermediate root, Platform with Identity, Management, Connectivity and Security; Landing zones with Corp and Online; Sandboxes; Decommissioned); 3–4 levels; default management group; RBAC authorisation for MG operations; minimal root policy; PIM for platform teams. Source: CAF resource-org-management-groups
- Mandatory MFA: Phase 1 (portal, Entra and Intune admin centres); Phase 2 from 1 Oct 2025 (CLI, PowerShell, IaC, REST create/update/delete); postponement to 1 Jul 2026; both aka.ms links; workload identities excluded; CLI 2.76 / PowerShell 14.3; passkey or CBA for break-glass accounts. Source: concept-mandatory-multifactor-authentication
- No more than 3 subscription owners; assign to groups; narrow scope; job-function over privileged roles; no wildcards. Source: RBAC best-practices
- JIT is a Defender for Servers P2 feature; deny rules in NSG and Azure Firewall; time-limited access for the requester IP; not supported with Firewall Manager. Source: just-in-time-access-overview
- Key Vault: RBAC over legacy access policies (no PIM support); purge protection; private endpoints/public access off; managed identities; one vault per app/region/environment. Source: secure-key-vault
- Immutable vault states including irreversible "Enabled and locked". Soft delete always on in public regions, 14 days default, up to 180. Excellent = irreversible immutability or soft delete plus MUA. Cross-subscription restore exists. Sources: backup-azure-immutable-vault-concept, secure-by-default, backup security-overview
- Locks are control plane only; a CanNotDelete lock on the Azure Backup restore-point resource group breaks backups. Source: lock-resources
- Activity log: 90-day retention; doesn't record requests rejected at authentication/authorisation; subscription-level diagnostic settings are needed because MG settings miss events; free ingestion; retention up to 12 years; resource logs not collected by default. Source: activity-log

## Not changed but worth noting
- I couldn't fetch the cyber.gov.au pages with WebFetch (HTTP 403). I retrieved them with curl, confirmed the titles, and checked the claims against the page text.
- The SMB hardening page says "all outbound and inbound" SMB connections require signing by default, but the more specific "Control SMB signing behavior" page says Windows Server 2025 requires outbound signing only. The chapter's wording (outbound only) matches the more specific page.
