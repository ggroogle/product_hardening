---
title: Backup, restore and DR testing
pillar: validate
order: 1
practices: hybrid-cloud
vendors:
service: Backup, restore and DR testing
---

Backups an attacker can't delete and you have proven you can restore: servers, Microsoft 365, Entra ID and network devices, tested in DR exercises.

## Own it

::: checklist
- **Name a backup owner and a DR owner.** System owners set each system's business criticality and resilience objectives (ISM-1633); the CISO contributes to business continuity and DR plans (ISM-0734).
- **Document backup and restore procedures.** Backup processes and procedures (ISM-1547); restoration processes and procedures (ISM-1548).
- **Set retention, RPO and RTO for each system from its business criticality.** Back up data, applications and settings, retained to business continuity requirements; set and record a target per system. (E8: regular backups)
- **Run backup infrastructure apart from production, with its own admin sign-in.** Backup servers, repositories and management consoles segregated from production, with separate authentication for admin access (ISM-2152).
:::

## Cadence and triggers

::: checklist
- **Back up as often as each system's RPO needs; synchronise to a common point in time.** The Essential Eight sets no frequency: set and record a target. (E8: regular backups)
- **Test restores to a common point in time in every DR exercise.** No set frequency in the Essential Eight or ISM: set and record a target. (E8: regular backups)
- **Check network device firmware and running configs against a known-good baseline at least monthly.** Also after patching and on anomalous behaviour (ISM-2161). Keep the approved config backup as the baseline.
- **Add backup cover whenever a system joins the register of systems.** The CISO keeps and verifies the register (ISM-1966).
:::

## Do it

::: checklist
- **Make backups immutable for their whole retention period.** Technically enforced immutability (ISM-2151). ML3: even backup admins can't modify or delete backups during retention. Azure Backup: [Azure subscriptions](microsoft-azure.html#harden). (E8: regular backups)
- **Stop every other account reading, changing or deleting backups.** ML1: unprivileged accounts can't access other users' backups or modify or delete any. ML2: the same for privileged accounts other than backup admins. ML3: no account other than backup admins can access even its own backups. (E8: regular backups)
- **Keep offline, encrypted copies of critical data and golden images of critical systems.** CISA #StopRansomware Guide.
- **Back up Exchange Online, SharePoint and OneDrive (Microsoft 365 Backup, pay-as-you-go).** Recovery window 3 months to 10 years (Exchange up to 2 years); append-only storage, but not fully immutable: offboarding deletes backups; data stays inside the Microsoft 365 boundary. Billed to an Azure subscription.
- **Turn on multi-admin email notifications (Microsoft 365 Backup).** Backup Notification List, up to 20 recipients: alerts on disabling backup, pausing policies, removing protection units and offboarding. Offboarding deletes backups; they stay recoverable for 90 days.
- **Run Microsoft 365 Backup with the Microsoft 365 Backup Administrator role, not Global Administrator.** Covers OneDrive, SharePoint and Exchange in the tool; Microsoft recommends least-privilege roles. (E8: restrict administrative privileges)
- **Check Entra ID objects are backed up (Microsoft Entra Backup and Recovery).** Standard plan included with Entra ID P1 or P2: automatic daily backups, kept up to seven days; no admin can turn off, modify or delete them.
- **Back up network device and management-platform configs off the box.** Native method on each product page, or a validated backup tool ([Backup Assure](add-ons-cisco.html#backup-assure), third-party) for Catalyst Center, ISE, APIC, Nexus Dashboard, Management Center, Unified CM, Unity Connection and UCCX, with validation and alerts. (E8: regular backups)
- **Write data portability into SaaS and cloud contracts.** Data stored portably enough for backups, migration and decommissioning without loss (ISM-1574).
:::

## Prove it

::: checklist
- **Record every restore test.** Systems, restore point, time to restore against RTO, failures found and fixed. (E8: regular backups)
- **Try to delete a backup with a production admin account; it must fail.** Proves segregation and immutability (ISM-2151, ISM-2152). (E8: regular backups)
- **Report backup coverage against the register of systems.** Each system: backup policy, last successful backup, last restore test (ISM-1966).
:::

## Product checklists

- [Azure subscriptions](microsoft-azure.html#harden) — Immutable vaults, multi-user authorisation, cross-subscription restore tests
- [Hyper-V](microsoft-hyper-v.html#patch) — VM backups and common-point-in-time restores
- [On-premises Active Directory Domain Services](microsoft-active-directory.html#patch) — Encrypted DC backups and forest recovery plan
- [SQL Server](microsoft-sql-server.html#patch) — Database and TDE certificate backups
- [Unified Communications Manager](cisco-unified-cm.html#patch) — DRS backups for Unified CM, Unity Connection, UCCX
- [Catalyst Center](cisco-catalyst-center.html#patch) — Encrypted backups stored off the appliance
- [Firewalls (Secure Firewall, ASA and Management Center)](cisco-firewall.html#patch) — Management Center backups and restore tests
- [Standalone Catalyst switches](cisco-catalyst-standalone.html#patch) — Automatic config archive
- [Panorama and Strata Cloud Manager](paloalto-panorama.html#patch) — Daily scheduled config export for every firewall

::: sources
**Sources:** [ASD: Essential Eight Maturity Model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) · [ASD ISM: Guidelines for system management (December 2026)](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management) · [ASD ISM: Guidelines for networking (December 2026)](https://www.cyber.gov.au/ism/2026-12/guidelines-for-networking) · [ASD ISM: Guidelines for procurement and outsourcing (December 2026)](https://www.cyber.gov.au/ism/2026-12/guidelines-for-procurement-and-outsourcing) · [ASD ISM: Guidelines for cyber security roles (December 2026)](https://www.cyber.gov.au/ism/2026-12/guidelines-for-cyber-security-roles) · [CISA: #StopRansomware Guide](https://www.cisa.gov/stopransomware/ransomware-guide) · [Overview of Microsoft 365 Backup](https://learn.microsoft.com/en-us/microsoft-365/backup/backup-overview) · [Set up Microsoft 365 Backup](https://learn.microsoft.com/en-us/microsoft-365/backup/backup-setup) · [Microsoft Entra Backup and Recovery overview](https://learn.microsoft.com/en-us/entra/backup/overview) · [Backup Assure](https://backupassure.io/)
:::
