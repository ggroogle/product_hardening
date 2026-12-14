---
title: Windows Server
vendor: microsoft
practice: hybrid-cloud
order: 10
---


Member servers, physical or virtual, on premises or in Azure. For domain controllers and other Tier 0 servers, also apply the [Identity](microsoft-active-directory.html) page.

::: warning
**Windows Server 2012 and 2012 R2 are out of support.** ESUs ended 13 Oct 2026 (that month's update was the last). Windows Server 2016 support ends 12 Jan 2027.
:::

## Discover

::: checklist
- **Inventory every server with OS version and connection status (Azure Arc, Azure Resource Graph).** Arc-enable every non-Azure server; `resources | where type == 'microsoft.hybridcompute/machines' | project name, properties.osSku, properties.osVersion, properties.status`. Automated asset discovery at least fortnightly (E8 ML1). See [End-of-life hardware and software review](discover-end-of-life.html).
- **Find servers that aren't onboarded (Defender for Endpoint device discovery).** **Assets > Devices**, **Onboarding status** = **Can be onboarded**; keep **System > Settings > Device discovery** on **Standard discovery**. See [Attack surface and asset discovery](discover-attack-surface.html).
- **Flag internet-facing and end-of-support servers (Defender for Servers, Defender Vulnerability Management).** **Assets > Devices**: **internet facing** tag (Windows only). Recommendations > **Tags**: **EOS versions**, **Upcoming EOS versions** (up to six months ahead).
:::

## Prioritise

::: checklist
- **Get Microsoft Security Update Guide notifications; triage each release against the inventory the same day.** msrc.microsoft.com/update-guide > **Sign in** > **Profile** > **Email notifications** (Microsoft account only). Second Tuesday each month, plus out-of-band releases; check **Exploited** and **Publicly disclosed**.
- **Triage every new CISA KEV entry for Windows Server the same day.** Subscribe to KEV catalogue updates and ASD alerts (cyber.gov.au/sign-up-for-alerts); record a decision and owner. Latest: [Current threats](current-threats-microsoft.html#hybrid-cloud). See [Rapid Exposure Assessment](prioritise-rapid-exposure.html).
- **Rank server vulnerabilities by exploitability and exposure (Defender Vulnerability Management, Defender for Servers).** **Weaknesses** > **Threats**: **Exploit is available**, **Exploit is verified**; **Zero day** tag. Internet-facing first; mark Tier 0 servers in **Exposure management > Critical assets**. See [Vulnerability scanning and pen testing](prioritise-vuln-scanning.html).
:::

## Patch

::: checklist
- **Replace or upgrade every Windows Server 2012 and 2012 R2 server.** No security fixes. Windows Server 2025 upgrades a non-clustered 2012 R2 server in place directly. (E8: patch operating systems)
- **Upgrade Windows Server 2016 before 12 Jan 2027, or bridge with ESUs.** Critical and Important updates for up to three years, into Jan 2030. Through Azure Arc: Connected Machine agent 1.62+ and Software Assurance (or SPLA or subscription licences); billing starts 13 Jan 2027.
- **Track end-of-support dates.** 2019: 9 Jan 2029. 2022: mainstream ended 13 Oct 2026, security updates to 14 Oct 2031. 2025: 14 Nov 2034. Dates are US Pacific time.
- **Patch within Essential Eight timeframes.** Internet-facing: 48 hours if critical or exploited, otherwise two weeks. Others: one month (48 hours for critical at ML3). Scan internet-facing daily, others fortnightly. Latest updates: [Current threats](current-threats-microsoft.html#hybrid-cloud). (E8: patch operating systems)
- **Schedule and report patching for every server (Azure Update Manager through Azure Arc).** Non-Azure servers must be Arc-enabled. Periodic assessment every 24 hours. Free for Azure VMs, and for Arc servers with ESUs, Defender for Servers Plan 2 or attested Software Assurance; otherwise per server per month.
- **Cut restarts on Windows Server 2025 (Hotpatch through Azure Arc).** No extra cost for Arc-connected Standard and Datacenter with VBS enabled. Still restart for the quarterly baseline and non-security, .NET and driver updates.
- **Patch in rings: test, pilot, production (Azure Update Manager dynamic scopes).** One maintenance configuration per ring, scoped by tag, resource group or OS; Azure VMs need **Patch orchestration** = **Customer Managed Schedules**. See [Patch and config automation](patch-automation.html).
- **Pre-approve an emergency change for critical or exploited fixes.** Internet-facing servers: 48 hours (E8 ML2). **Update Manager > Machines > One-time update > Install now** (up to 235 minutes). See [Server, IIS and .NET patching](patch-server-iis-net.html). (E8: patch operating systems)
- **Snapshot before each window; keep a rollback path (Azure Update Manager pre-events).** Pre-event through Event Grid (webhook or Azure Functions) creates disk snapshots; cancel the run if it fails.
:::

## Harden

### Admin access

::: checklist
- **Rotate and back up every local admin password (Windows LAPS).** Built into 2025; 2019 and 2022 from the April 2023 update. Turn on password encryption in AD: legacy Microsoft LAPS emulation mode stores passwords in clear text. (E8: restrict administrative privileges)
- **Keep RDP off the internet; allow it only from jump servers.** User rights assignments and Windows Firewall rules by Group Policy. Azure VMs: Azure Bastion or just-in-time access ([Azure subscriptions](microsoft-azure.html)). (E8: restrict administrative privileges)
- **Use Remote Credential Guard for admin RDP.** `Remote host allows delegation of nonexportable credentials` on servers; `Restrict delegation of credentials to remote servers` on admin workstations. Needs Kerberos; not through RD Gateway or Connection Broker. Helpdesk sessions: Restricted Admin mode.
- **Run Windows Admin Center on a hardened gateway only admins can reach.** Not a security boundary itself. Limit the gateway users and gateway administrators groups; use Microsoft Entra authentication (Conditional Access, MFA) or smartcard groups. Each release is supported only until 30 days after the next.
- **Delegate limited roles instead of local admin (Windows Admin Center role-based access control).** Configures a Just Enough Administration endpoint per server: Administrators, Readers, Hyper-V Administrators. None grant RDP or PowerShell.
- **Manage Arc-enabled servers without inbound ports (Windows Admin Center in Azure).** Included with Windows Server Management enabled by Azure Arc, Windows Server 2016+. No VPN or public IP.
- **Lock down the Azure Arc agent on Tier 0 servers.** Dedicated subscription; treat its Owners as local admins. `azcmagent config set incomingconnections.enabled false`; `guestconfiguration.enabled false` if machine configuration is unused; `extensions.allowlist` set to only the extensions you need.
:::

### Configuration

::: checklist
- **Apply the Microsoft security baseline and application control; correct drift.** 2025: role-aware baseline with OSConfig (PowerShell, Windows Admin Center or Azure Policy machine configuration), drift control on; OSConfig can also apply Microsoft's default App Control for Business policy (audit mode first). Earlier versions: Security Compliance Toolkit baselines. App control on internet-facing servers at ML2, all servers at ML3. (E8: application control)
- **Install Server Core wherever the role allows.** Manage with PowerShell, Windows Admin Center or RSAT.
- **Keep SMBv1 off.** Not installed on 2019 to 2025; not included in Windows Server 2028 (preview). Check `Get-WindowsOptionalFeature -Online -FeatureName SMB1Protocol`; remove `Disable-WindowsOptionalFeature -Online -FeatureName SMB1Protocol`.
- **Require SMB signing in both directions.** `Set-SmbServerConfiguration -RequireSecuritySignature $true`; `Set-SmbClientConfiguration -RequireSecuritySignature $true`. Set both explicitly whatever the default: 2025 requires outbound signing by default; earlier versions only for SYSVOL, NETLOGON and domain controller clients. Fix or replace devices that can't sign; don't turn signing off.
- **Use the Windows Server 2025 SMB client controls.** Require encryption (off by default): `Set-SmbClientConfiguration -RequireEncryption $true`. Block outbound NTLM: `Set-SmbClientConfiguration -BlockNTLM $true`. Minimum dialect SMB 3.1.1: `Set-SmbClientConfiguration -Smb2DialectMin SMB311`. Auth rate limiter (2-second delay per failed attempt) is on by default.
- **Keep Credential Guard running on member servers.** On by default in 2025 for domain-joined non-DCs that meet hardware requirements. Not on domain controllers (not recommended) or Exchange Server (not supported). ML3 also needs memory integrity, LSA protection and Remote Credential Guard. (E8: restrict administrative privileges)
- **Retire legacy protocols before upgrading.** 2025 disables TLS 1.0 and 1.1 by default and removes NTLMv1; RC4 for Kerberos is deprecated. Move apps to TLS 1.2+ and Negotiate (Kerberos).
- **Audit every server against the Azure compute security baseline (Azure Machine Configuration).** Assign `Windows machines should meet requirements of the Azure compute security baseline` at management group scope; Arc-enabled servers are included; Azure VMs first need `Deploy prerequisites to enable Guest Configuration policies on virtual machines`. Review **Policy > Compliance**; fix drift. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
:::

## Validate

::: checklist
- **EDR on every server (Microsoft Defender for Servers).** Plan 1: Defender for Endpoint EDR. Plan 2 adds agentless vulnerability and malware scanning, file integrity monitoring, OS update and baseline assessment. On-premises: onboard through Azure Arc.
- **Centralise and protect server event logs (Microsoft Sentinel).** Log privileged access and changes to privileged accounts and groups; protect logs from change and deletion; analyse internet-facing server logs promptly. (E8: restrict administrative privileges)
- **Find SMBv1 clients before removing it.** `Set-SmbServerConfiguration -AuditSmb1Access $true`, then event ID 3000 in `Microsoft-Windows-SMBServer/Audit`.
- **Watch for configuration drift and unexpected change.** OSConfig drift control, Azure Machine Configuration, Change Tracking and Inventory: settings, services and files.
- **Revalidate privileged access yearly.** Disable after 12 months unless revalidated, and after 45 days inactive. Review local Administrators and Remote Desktop Users at the same time. (E8: restrict administrative privileges)
- **Prove every server installed the window's updates (Azure Update Manager).** Azure Resource Graph `patchinstallationresources` (30 days): `status` = `Failed` or `pendingPatchCount` > 0 needs action; `patchassessmentresources`: no Critical or Security updates left. See [Vulnerability management as a service](validate-vmaas.html).
- **Close a vulnerability only when the rescan clears it (Defender Vulnerability Management).** The server no longer appears under the weakness's exposed devices.
:::

::: sources
**Sources:** [Windows Server 2016 - Microsoft Lifecycle](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2016) · [Plan Your Windows Server Upgrade Path](https://learn.microsoft.com/en-us/windows-server/get-started/install-upgrade-migrate) · [Prepare to deliver Extended Security Updates for Windows Server through Azure Arc](https://learn.microsoft.com/en-us/azure/azure-arc/servers/prepare-extended-security-updates) · [Hotpatch for Windows Server](https://learn.microsoft.com/en-us/windows-server/get-started/hotpatch) · [Azure Update Manager FAQ](https://learn.microsoft.com/en-us/azure/update-manager/update-manager-faq) · [Windows Server Management enabled by Azure Arc](https://learn.microsoft.com/en-us/azure/azure-arc/servers/windows-server-management-overview) · [Windows LAPS Overview: Manage Admin Passwords](https://learn.microsoft.com/en-us/windows-server/identity/laps/laps-overview) · [Remote Credential Guard](https://learn.microsoft.com/en-us/windows/security/identity-protection/remote-credential-guard) · [User access options with Windows Admin Center](https://learn.microsoft.com/en-us/windows-server/manage/windows-admin-center/plan/user-access-options) · [OSConfig Overview for Windows Server](https://learn.microsoft.com/en-us/windows-server/security/osconfig/osconfig-overview) · [Configure App Control policies in Windows Server](https://learn.microsoft.com/en-us/windows-server/security/osconfig/osconfig-how-to-configure-app-control-for-business) · [SMB security hardening in Windows Server and Windows Client](https://learn.microsoft.com/en-us/windows-server/storage/file-server/smb-security-hardening) · [Control SMB signing behavior](https://learn.microsoft.com/en-us/windows-server/storage/file-server/smb-signing) · [Features Removed or No Longer Developed in Windows Server](https://learn.microsoft.com/en-us/windows-server/get-started/removed-deprecated-features-windows-server) · [Credential Guard](https://learn.microsoft.com/en-us/windows/security/identity-protection/credential-guard/) · [Overview of Defender for Servers](https://learn.microsoft.com/en-us/azure/defender-for-cloud/defender-for-servers-overview) · [Security overview - Azure Arc](https://learn.microsoft.com/en-us/azure/azure-arc/servers/security-overview) · [Essential Eight maturity model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) (ASD)
· [Azure Resource Graph sample queries for Azure Arc-enabled servers](https://learn.microsoft.com/en-us/azure/azure-arc/servers/resource-graph-samples) · [Microsoft Defender for Endpoint device discovery overview](https://learn.microsoft.com/en-us/defender-endpoint/device-discovery) · [Investigate devices: internet-facing devices](https://learn.microsoft.com/en-us/defender-endpoint/investigate-machines) · [End-of-support software and software versions (Defender Vulnerability Management)](https://learn.microsoft.com/en-us/defender-vulnerability-management/tvm-end-of-support-software) · [Technical security notifications (MSRC)](https://www.microsoft.com/en-us/msrc/technical-security-notifications) · [Security Update Guide FAQs (MSRC)](https://www.microsoft.com/en-us/msrc/faqs-security-update-guide) · [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) · [Sign up for alerts (ASD)](https://www.cyber.gov.au/sign-up-for-alerts) · [Vulnerabilities in my organization (Defender Vulnerability Management)](https://learn.microsoft.com/en-us/defender-vulnerability-management/tvm-weaknesses) · [Mitigate zero-day vulnerabilities](https://learn.microsoft.com/en-us/defender-vulnerability-management/tvm-zero-day-vulnerabilities) · [Critical asset management (Microsoft Security Exposure Management)](https://learn.microsoft.com/en-us/security-exposure-management/critical-asset-management) · [Overview of dynamic scoping (Azure Update Manager)](https://learn.microsoft.com/en-us/azure/update-manager/dynamic-scope-overview) · [Deploy updates now (Azure Update Manager)](https://learn.microsoft.com/en-us/azure/update-manager/deploy-updates) · [Pre and post events in Azure Update Manager](https://learn.microsoft.com/en-us/azure/update-manager/pre-post-scripts-overview) · [Azure Policy built-in policy definitions](https://learn.microsoft.com/en-us/azure/governance/policy/samples/built-in-policies) · [Machine configuration prerequisites](https://learn.microsoft.com/en-us/azure/governance/machine-configuration/overview/02-setup-prerequisites) · [Query resources with Azure Resource Graph in Azure Update Manager](https://learn.microsoft.com/en-us/azure/update-manager/query-logs)
:::
