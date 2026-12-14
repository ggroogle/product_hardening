---
title: SQL Server
vendor: microsoft
practice: hybrid-cloud
order: 12
---


SQL Server on Windows: on premises, on Azure VMs, or connected through Azure Arc. Harden the OS first with [Windows Server](microsoft-windows-server.html).

::: warning
**SQL Server 2016 is out of support.** Extended support ended 14 Jul 2026; security updates need ESU. SQL Server 2017 ends 12 Oct 2027.
:::

## Discover

::: checklist
- **Inventory every SQL Server instance with version (SQL Server enabled by Azure Arc).** Arc installs the Azure extension for SQL Server automatically on Arc-enabled servers with SQL Server; `resources | where type == 'microsoft.azurearcdata/sqlserverinstances' | project name, properties.version`. See [End-of-life hardware and software review](discover-end-of-life.html).
- **Record each instance's update level.** `SELECT SERVERPROPERTY('ProductVersion'), SERVERPROPERTY('ProductUpdateLevel');` (`CUn` = cumulative update).
:::

## Prioritise

::: checklist
- **Mark database servers as critical assets (Microsoft Security Exposure Management).** Predefined **Database Server** classification (Medium); raise servers holding sensitive data. See [Vulnerability scanning and pen testing](prioritise-vuln-scanning.html).
- **Triage each SQL Server security update against your instances the same day.** Security Update Guide notifications; choose the GDR or CU package for each instance's servicing path. Exploited: [Current threats](current-threats-microsoft.html#sql-server). See [Rapid Exposure Assessment](prioritise-rapid-exposure.html).
- **Work SQL vulnerability assessment findings by severity (Defender for SQL Servers on Machines).** Defender for Cloud **Recommendations**, filter **Scanner** = **SQL Vulnerability Assessment**.
:::

## Patch

::: checklist
- **Move off SQL Server 2016 and earlier, or cover them with ESUs.** 2016 ESUs run to Jul 2029; the final 2014 ESU year ends 12 Jul 2027. ESUs ship only for vulnerabilities rated Critical.
- **Upgrade SQL Server 2017 before 12 Oct 2027.** CU31 was the last CU; now security updates and on-demand fixes only.
- **Track end-of-support dates.** 2019: mainstream ended 28 Feb 2025, supported to 8 Jan 2030. 2022: 11 Jan 2033. 2025: 6 Jan 2036.
- **Install the latest CU, or the latest security update for your baseline, within one month.** Microsoft recommends the latest CU; security updates ship as GDRs through Microsoft Update. See [Current threats](current-threats-microsoft.html#hybrid-cloud). (E8: patch applications)
- **Back up databases and TDE certificates out of reach of everyday admin accounts.** A common admin account can't delete them; keep the TDE certificate and private key with them; test restores. (E8: regular backups)
- **Patch SQL Server on Azure VMs with Azure Update Manager, including CUs.** **Updates** > **Settings** > **Enable Microsoft updates**; include the **Updates** classification in the schedule for CUs. Automated Patching retires 17 Sep 2027. See [Patch and config automation](patch-automation.html).
- **Don't rely on Arc automatic updates for CUs.** **SQL Server Configuration > Update** installs only Important and Critical updates (Software Assurance or pay-as-you-go); install CUs yourself, or turn on Microsoft Update (Group Policy **Configure Automatic Updates** > `Install updates for other Microsoft products`) and deploy them with Azure Update Manager.
- **Patch availability groups replica by replica.** Remove automatic failover; remote secondaries, then local secondaries; fail over to an upgraded synchronous secondary; then the old primary. Cluster-Aware Updating isn't supported for availability groups.
:::

## Harden

### Admin access

::: checklist
- **Use Windows authentication wherever possible.** The default. Mixed mode only for apps that need it, with `Enforce password policy` (`CHECK_POLICY = ON`) on every SQL login.
- **Keep the `sa` login disabled.** `ALTER LOGIN sa DISABLE;` (setup disables it in Windows Authentication mode). Enable only if an app requires it, never with a blank or weak password; a uniquely named sysadmin login is safer.
- **Grant access through AD groups and least-privilege roles.** Map AD groups to minimum-permission roles. Treat `securityadmin` and `CONTROL SERVER` as `sysadmin`. 2022+: `##MS_` roles such as `##MS_LoginManager##` and `##MS_ServerStateReader##`. (E8: restrict administrative privileges)
- **Run SQL Server services as group managed service accounts.** Windows rotates the password automatically, without restarting services.
- **Separate DBA duties; require MFA for server sign-in.** Limit DBAs' OS sign-in, changes to error and audit logs, and software installs. MFA on any account that can RDP to the server.
:::

### Configuration

::: checklist
- **Encrypt every connection (Force Strict Encryption, SQL Server 2022+).** TDS 8.0, supports TLS 1.3; clients need current drivers, `Encrypt=Strict` and a validated server certificate. Earlier versions: `Force Encryption` = Yes and `Extended Protection` = Required in SQL Server Configuration Manager.
- **Test strict encryption with SQL Server 2025 features before enforcing.** 2025 extends TDS 8.0 to SQL Server Agent, availability groups, linked servers, replication and log shipping, with some breaking changes.
- **Encrypt data at rest (Transparent Data Encryption).** Covers data and log files, backups and `tempdb`; not FILESTREAM. Back up the certificate and private key immediately: without them you can't restore.
- **Protect the most sensitive columns (Always Encrypted).** Decrypted only in the client; DBAs and attackers on the server see ciphertext. Prefer randomised encryption where queries allow.
- **Keep `xp_cmdshell` disabled.** Off on new installs. If a legacy app needs it, enable only for the task, then `EXEC sp_configure 'xp_cmdshell', 0; RECONFIGURE;` (advanced option: needs `show advanced options` = 1).
- **Keep `clr strict security` on.** `1` by default from 2017. Sign CLR assemblies with a certificate or asymmetric key instead of setting a database `TRUSTWORTHY ON`.
- **Install only the features and tools you need.** No SSMS or admin utilities on the server; no Windows roles and features SQL Server doesn't use.
- **Set an approved vulnerability assessment baseline; treat new findings as drift (Defender for SQL Servers on Machines).** **Add all results as baseline** after review; findings outside it reappear. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
:::

## Validate

::: checklist
- **Audit at the server level (SQL Server Audit).** A server audit covers every database. Audit tables and columns with sensitive data; TDE changes log under `DATABASE_OBJECT_CHANGE_GROUP`.
- **Scan for misconfigurations and threats (Microsoft Defender for SQL Servers on Machines).** SQL Server 2012+ on Azure VMs and, through Azure Arc, on premises. Allow outbound HTTPS to `*.<region>.arcdataservices.com`.
- **Label sensitive columns (SQL Data Discovery and Classification).** Drives what to encrypt and audit.
- **Send SQL audit and Windows security logs to your SIEM (Microsoft Sentinel).** Alert on new sysadmin members, `sa` sign-ins and audit changes. (E8: restrict administrative privileges)
- **Quarterly: review sysadmin and other privileged logins.** Remove those no longer needed.
- **Confirm every instance reports the fixed build after the window.** `SERVERPROPERTY('ProductVersion')` or Arc inventory `properties.version` against the release you deployed. See [Vulnerability management as a service](validate-vmaas.html).
- **Restore backups to a test server on a schedule; then run `DBCC CHECKDB`.** Every backup type you rely on; include a TDE database restored with only the backed-up certificate. See [Backup, restore and DR testing](validate-backup-dr.html). (E8: regular backups)
:::

::: sources
**Sources:** [SQL Server 2016 - Microsoft Lifecycle](https://learn.microsoft.com/en-us/lifecycle/products/sql-server-2016) · [Servicing Models for SQL Server](https://learn.microsoft.com/en-us/troubleshoot/sql/releases/servicing-models-sql-server) · [SQL Server Security Best Practices](https://learn.microsoft.com/en-us/sql/relational-databases/security/sql-server-security-best-practices) · [Choose an Authentication Mode](https://learn.microsoft.com/en-us/sql/relational-databases/security/choose-an-authentication-mode) · [Server-Level Roles](https://learn.microsoft.com/en-us/sql/relational-databases/security/authentication-access/server-level-roles) · [TDS 8.0](https://learn.microsoft.com/en-us/sql/relational-databases/security/networking/tds-8) · [Transparent Data Encryption (TDE)](https://learn.microsoft.com/en-us/sql/relational-databases/security/encryption/transparent-data-encryption) · [Server Configuration: xp_cmdshell](https://learn.microsoft.com/en-us/sql/database-engine/configure-windows/xp-cmdshell-server-configuration-option) · [Server Configuration: clr strict security](https://learn.microsoft.com/en-us/sql/database-engine/configure-windows/clr-strict-security) · [Enable Microsoft Defender for SQL Servers on Machines](https://learn.microsoft.com/en-us/azure/defender-for-cloud/defender-for-sql-usage)
· [Deployment options for SQL Server enabled by Azure Arc](https://learn.microsoft.com/en-us/sql/sql-server/azure-arc/deployment-options) · [View SQL Server inventory (Azure Arc)](https://learn.microsoft.com/en-us/sql/sql-server/azure-arc/view-inventory) · [SERVERPROPERTY (Transact-SQL)](https://learn.microsoft.com/en-us/sql/t-sql/functions/serverproperty-transact-sql) · [Critical asset management (Microsoft Security Exposure Management)](https://learn.microsoft.com/en-us/security-exposure-management/critical-asset-management) · [Predefined classifications (Microsoft Security Exposure Management)](https://learn.microsoft.com/en-us/security-exposure-management/predefined-classification-rules-and-levels) · [Technical security notifications (MSRC)](https://www.microsoft.com/en-us/msrc/technical-security-notifications) · [Find vulnerabilities with SQL vulnerability assessment](https://learn.microsoft.com/en-us/azure/defender-for-cloud/sql-azure-vulnerability-assessment-find) · [Azure Update Manager for SQL Server on Azure VMs](https://learn.microsoft.com/en-us/azure/azure-sql/virtual-machines/azure-update-manager-sql-vm) · [Automated Patching for SQL Server on Azure VMs](https://learn.microsoft.com/en-us/azure/azure-sql/virtual-machines/windows/automated-patching) · [Configure automatic updates for SQL Server enabled by Azure Arc](https://learn.microsoft.com/en-us/sql/sql-server/azure-arc/update) · [Upgrade availability group replica instances](https://learn.microsoft.com/en-us/sql/database-engine/availability-groups/windows/upgrading-always-on-availability-group-replica-instances) · [Vulnerability assessment for SQL servers on machines](https://learn.microsoft.com/en-us/azure/defender-for-cloud/defender-for-sql-on-machines-vulnerability-assessment) · [Back up and restore of SQL Server databases](https://learn.microsoft.com/en-us/sql/relational-databases/backup-restore/back-up-and-restore-of-sql-server-databases) · [Configure Windows Update settings for Azure Update Manager](https://learn.microsoft.com/en-us/azure/update-manager/configure-wu-agent)
:::
