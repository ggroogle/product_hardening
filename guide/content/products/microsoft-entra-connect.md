---
title: Microsoft Entra Connect and Cloud Sync
vendor: microsoft
practice: security
order: 21
---

Microsoft Entra Connect Sync and Cloud Sync, which sync AD users, groups and password hashes to Entra ID. Microsoft and ASD: treat the sync server as Tier 0, alongside domain controllers.

::: warning
**Entra Connect Sync stops working on 7 April 2027 unless every server runs 2.6.84.0+ with application-based authentication.** All 1.x versions are already unsupported and no longer sync.
:::

## Discover

::: checklist
- **Find every sync server, including forgotten and staging ones.** Express-install AD DS Connector accounts start `MSOL_`: `Get-ADUser -Filter 'SamAccountName -like "MSOL_*"' -Properties Description, LastLogonDate`; Connect Health > **Sync services**. See [Attack surface and asset discovery](discover-attack-surface.html).
- **Record each server's mode and version.** `Get-ADSyncScheduler` (`StagingModeEnabled`); compare the installed version with the version release history.
- **Confirm every Cloud Sync agent is active.** **Entra Connect** > **Cloud Sync** > **Agents**.
- **Find sync servers without a Defender for Identity sensor (Defender for Identity).** Secure Score recommended action **Unmonitored Microsoft Entra Connect servers**.
:::

## Prioritise

::: checklist
- **Act on the Entra Connect posture recommendations first (Defender for Identity).** Secure Score, or **Entra ID** > **Overview** > **Recommendations**: **Rotate password for Microsoft Entra Connect AD DS Connector account**, **Remove unsafe permissions on sensitive Microsoft Entra Connect accounts**, **Change password for Microsoft Entra seamless SSO account**. Needs a sensor on each sync server. See [Essential Eight gap analysis](prioritise-e8-gap.html).
- **Triage each new Entra Connect release for security fixes the same day.** Version release history; [Current threats](current-threats-microsoft.html#cybersecurity). See [Rapid Exposure Assessment](prioritise-rapid-exposure.html).
:::

## Patch

::: checklist
- **Upgrade every Entra Connect Sync server to 2.6.84.0 or later before 7 April 2027.** Then run the wizard: **Configure application-based authentication to Microsoft Entra ID**. Upgrading alone doesn't switch existing servers.
- **Keep upgrading after the deadline; turn on auto upgrade.** Each 2.x version retires 12 months after a newer one is released. Auto upgrade needs 2.3.20.0+ and an Express-settings (LocalDB) install: `Set-ADSyncAutoUpgrade -AutoUpgradeState Enabled`; check with `Get-ADSyncAutoUpgrade`. Upgrade staging servers too.
- **Download Entra Connect Sync only from the Microsoft Entra admin center.** Current installers are only there.
- **Run Entra Connect on Windows Server 2025 or 2022, full GUI, .NET Framework 4.7.2, TLS 1.2.** Server Core isn't supported.
- **Move to Entra Cloud Sync where it supports your scenarios.** Microsoft recommends it where eligible; new sync features land there. Guided migration tool: eligible environments only (one forest, up to 2,000 in-scope objects, no custom sync rules).
- **Upgrade the staging server first, then switch it to active (swing migration).** Microsoft's recommended method for substantial changes. See [Patch and config automation](patch-automation.html).
- **Leave Cloud Sync agent automatic upgrade on.** Built-in Agent Updater; confirm agents stay active after each release.
:::

## Harden

### Admin access

::: checklist
- **Harden the sync server as Tier 0.** Administer only from privileged access workstations or jump servers, over only the ports administration needs.
- **Admin access for domain administrators or another tightly controlled group only.** Dedicated privileged accounts that never browse the web or read email.
- **Windows LAPS for the server's local administrator password.** Long, unique, unpredictable, managed. (E8: restrict administrative privileges)
- **Never sync privileged accounts to Entra ID.** Separate cloud-only accounts for Entra ID administration.
- **Use the directory synchronisation account only for sync.** Security defaults and mandatory MFA don't apply to it.
:::

### Configuration

::: checklist
- **Block soft matching.** `BlockSoftMatchEnabled` via `Update-MgDirectoryOnPremiseSynchronization`. Turn it off only while matching existing cloud accounts or completing a hybrid join, then back on.
- **Block hard-match takeover of cloud-managed objects.** `BlockCloudObjectTakeoverThroughHardMatchEnabled`. Without it, an attacker in AD can take over a cloud account and overwrite its password hash.
- **Deny NTLM on the sync server.** *Network security: Restrict NTLM* policies.
- **Run only Entra Connect on the sync server.** No other applications or services.
- **Roll over the seamless SSO Kerberos decryption key at least every 30 days.** Manual, on the `AZUREADSSO` computer account: `Update-AzureADSSOForest -OnPremCredentials $creds` (AzureADSSO module), once per forest.
- **Check the sync hardening flags haven't changed.** `(Get-MgDirectoryOnPremiseSynchronization).Features | Select BlockSoftMatchEnabled, BlockCloudObjectTakeoverThroughHardMatchEnabled`: both still true. See [Identity: MFA and admin access review](harden-identity.html).
:::

## Validate

::: checklist
- **Defender for Identity sensors on active and staging servers (Defender for Identity).** Both, not just the active server.
- **Monitor sync with Entra Connect Health (Entra ID P1).** Act on alerts fast: stopped sync also stops disabled accounts and password changes reaching Entra ID.
- **Centrally log the Entra Connect server events in ASD's Appendix B.** 611, 650, 651, 656, 657 and 1102.
- **Alert on tenant domain and federation changes.** Audit events *Set federation settings on domain* and *Set domain authentication*. Remove stale or unrecognised domains.
- **Confirm each Entra Connect recommendation closes.** Status **Completed** is set automatically when every impacted resource is fixed; data refreshes every 24 hours. See [Vulnerability management as a service](validate-vmaas.html).
- **Test the sync alert path in a maintenance window.** Stop the sync service on the active server; confirm Connect Health raises **Microsoft Entra Connect Sync Service isn't running** and the on-call team gets it. See [MDR and managed SOC](validate-mdr.html).
:::

::: sources
**Sources:** [Hardening updates for Microsoft Entra Connect Sync](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/harden-update-ad-fs-pingfederate) · [Microsoft Entra Connect: Version release history](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/reference-connect-version-history) · [Microsoft Entra Connect: Prerequisites and hardware](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-install-prerequisites) · [Microsoft Entra Connect Sync service features](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-syncservice-features) · [What is Microsoft Entra Cloud Sync?](https://learn.microsoft.com/en-us/entra/identity/hybrid/cloud-sync/what-is-cloud-sync) · [ASD: Detecting and mitigating Active Directory compromises](https://www.cyber.gov.au/business-government/detecting-responding-to-threats/detecting-and-mitigating-active-directory-compromises) (Microsoft Entra Connect compromise)
· [Microsoft Entra Connect: Accounts and permissions](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/reference-connect-accounts-permissions) · [Get-ADUser](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-aduser) · [Monitor Microsoft Entra Connect Sync with Connect Health](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-health-sync) · [Microsoft Entra Connect: Staging server](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-sync-staging-server) · [Install the Microsoft Entra provisioning agent](https://learn.microsoft.com/en-us/entra/identity/hybrid/cloud-sync/how-to-install) · [Identity infrastructure security assessments](https://learn.microsoft.com/en-us/defender-for-identity/security-posture-assessments/identity-infrastructure) · [Microsoft Entra recommendations](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/overview-recommendations) · [How to use Microsoft Entra recommendations](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/howto-use-recommendations) · [Hybrid security posture assessments](https://learn.microsoft.com/en-us/defender-for-identity/security-posture-assessments/hybrid-security) · [Microsoft Entra Connect: Upgrade from a previous version](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-upgrade-previous-version) · [Microsoft Entra Cloud Sync agent automatic upgrade](https://learn.microsoft.com/en-us/entra/identity/hybrid/cloud-sync/how-to-automatic-upgrade) · [Get-MgDirectoryOnPremiseSynchronization](https://learn.microsoft.com/en-us/powershell/module/microsoft.graph.identity.directorymanagement/get-mgdirectoryonpremisesynchronization) · [Microsoft Entra Connect Health alert catalog](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-health-alert-catalog) · [onPremisesDirectorySynchronizationFeature resource type](https://learn.microsoft.com/en-us/graph/api/resources/onpremisesdirectorysynchronizationfeature)
:::
