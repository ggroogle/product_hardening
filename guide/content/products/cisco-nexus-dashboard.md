---
title: Nexus Dashboard and ACI
vendor: cisco
practice: hybrid-cloud
order: 8
---

The Nexus Dashboard cluster, plus the ACI fabrics and APIC controllers it manages. Treat Nexus Dashboard and APIC as tier 0 systems.

## Discover

::: checklist
- **Keep a live inventory of every fabric, switch and release.** Manage > Inventory; Manage > Fabric Software: Current version column (NX-OS) and the ACI tab.
- **Track end-of-life and end-of-sale per switch.** Analyze > Advisories. See [End-of-life hardware and software review](discover-end-of-life.html).
- **Confirm Nexus Dashboard or APIC management isn't reachable from the internet.** External scan of your public ranges. See [Attack surface and asset discovery](discover-attack-surface.html).
:::

## Prioritise

::: checklist
- **Keep advisory metadata current.** Register Nexus Dashboard with Intersight; air-gapped: upload the metadata file. Check the version under Admin > System Settings > General.
- **Review advisories matched to your fabrics and the cluster.** Analyze > Advisories; Admin > System Status > Advisories tab.
- **Subscribe to Nexus Dashboard, APIC and NX-OS advisories.** Cisco My Notifications, the advisory RSS feed, or the [openVuln API](https://developer.cisco.com/docs/psirt/) against your inventory. Scheduled ACI and NX-OS advisory bundles: fourth Wednesday of February and August.
- **Match exploited flaws and CISA KEV entries against the inventory the same day.** Record owner and decision; fixed releases: [Current threats](current-threats-cisco.html#hybrid-cloud). See [Rapid Exposure Assessment](prioritise-rapid-exposure.html).
:::

## Patch

::: checklist
- **Shield first, then patch (Cisco Live Protect).** Eligible N9000 switches (NX-OS 10.6(1)F+, Essentials licence from 10.6(2)F) in NX-OS fabrics deployed in managed mode only; ACI-mode support isn't documented; needs telemetry, and Intersight connectivity or an air-gapped advisory metadata upload; Manage > Device Security > Security advisories: Devices > Actions > Enable Live Protect, then Advisories > an advisory with shield status Available > Actions to deploy; Monitor then Protect (enforce) mode; no reboot; it buys time to patch in the planned window, not instead of patching; Nexus Dashboard clears the advisory and removes the shield once the fixed release is installed. Check with Cisco for current device support.
- **Patch from a central platform: keep Nexus Dashboard current from Admin > System Software, then patch the fabrics from it.** Add Image (local upload, HTTP, or SFTP/SCP); run Cisco's pre-upgrade validation script; back up first (the upgrade won't proceed if the last backup failed). Then Manage > Fabric Software for NX-OS and ACI fabrics. See [Patch and config automation](patch-automation.html).
- **Patch exploited flaws in hours, not weeks.** Add the fixed Nexus Dashboard image and run the validation before the change (the upgrade takes 60 minutes or more, GUI unavailable); stage and validate fabric images ahead, ISSU where supported; the Live Protect shield above as the interim mitigation on managed-mode NX-OS fabrics; a pre-approved emergency change. [Essential Eight timeframes](framework.html#e8). Check with Cisco for current device support. ISM: mitigate within 1 hour and remediate within 24 hours if exploitation against you is detected or suspected; 4 and 24 hours if a working exploit exists for an internet-facing asset; 24 and 48 hours for other assets ([ISM-2183 to ISM-2186](framework.html#e8)).
- **Upgrade Nexus Dashboard to the fixed release in the latest hardening advisory.** Some older trains get no fix and need a migration to a newer train; check early. Fixed releases: [Current threats](current-threats-cisco.html#hybrid-cloud).
- **Keep APIC and fabric switch software in step.** NX-OS hardening advisories can cover ACI-mode switches; upgrade to the fixed ACI release in the latest advisory.
- **Back up the cluster and APIC off-box; validate the backups.** Scheduled Nexus Dashboard encrypted remote backups and APIC configuration backups, or [Backup Assure](add-ons-cisco.html#backup-assure) (third-party).
- **Yearly: test a cluster restore.**
- **Upgrade NX-OS fabrics in groups.** Manage > Fabric Software > Update groups: Auto-generate groups (Even odd keeps vPC peers apart), Prepare > Stage and validate, Serial or Parallel. See [Network firmware and appliance updates](patch-network-firmware.html).
- **ACI fabrics: upgrade to the recommended version, then run post-upgrade analysis.** Manage > Fabric Software > ACI tab; Upgrade assist.
:::

## Harden

### Admin access

::: checklist
- **Central sign-in with MFA (Cisco Duo, Cisco ISE).** OIDC IdP (Okta or Microsoft Entra ID) with Duo, TACACS+ (ISE), RADIUS or LDAP over SSL; map roles by AV pair. Duo is the only supported MFA client, via the OIDC IdP. APIC: Duo MFA from 5.0(1), plus TACACS+, LDAP, RADIUS, SAML and OAuth 2.0.
- **A security domain and narrow role per team.** Scoped to the fabrics and objects they run.
- **Full admin for a named few only.**
- **Hold fabric credentials in a vault integration.** External credential store such as CyberArk, not the cluster.
- **One vaulted break-glass local admin.** Only when the identity provider is unreachable.
:::

### Cluster

::: checklist
- **Management interfaces on an isolated out-of-band network.** Nexus Dashboard and APIC, never the internet. The Nexus Dashboard data interface still has to reach the fabrics.
- **Replace the self-signed certificate with a CA-signed one.**
- **Enable peer certificate checks for every fabric.** `Verify Peer Certificate` at fabric onboarding.
- **Minimum TLS 1.2 (1.3 where clients allow); trim weak ciphers.** Minimum TLS version (default TLSv1.2, option TLSv1.3) is set separately from the SSL cipher list. Trim weak TLS and SSH ciphers, MACs and key exchanges.
- **Short idle and session timeouts.** Web session timeout defaults to 20 minutes; shorten if policy requires.
:::

### Drift and posture

::: checklist
- **Watch for drift from a central platform: deploy Nexus Dashboard advisories, anomalies and compliance (DCN Essentials; configuration-based security advisories and best-practice anomalies need Advantage; compliance rules and delta analysis need Premier).** Analyze > Advisories: security advisories, field notices and EoL/EoS; anomaly detection; ACI communication and configuration compliance rules; delta analysis compares a fabric at two points in time. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **NX-OS fabrics: fix every Out-of-Sync switch (Configuration Compliance).** Checks every 24 hours by default; Resync on demand. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **ACI: snapshot before and after each change; compare with the approved snapshot.** APIC: Admin > Config Rollbacks, Compare with previous snapshot.
- **Re-baseline after each Nexus Dashboard, APIC or NX-OS release.** Check the release notes and the ACI hardening guide for new or changed defaults; update snapshots, compliance rules and the baseline.
- **Give every baseline exception an owner and an expiry date.** Record the reason and compensating control; fix or re-approve at expiry. Includes acknowledged anomalies and advisories.
:::

## Validate

::: checklist
- **Audit and event logs to your SIEM (Splunk); APIC TACACS+ accounting to Cisco ISE.**
- **Alert on admin logins and policy changes.** Especially contracts, VRFs and admin roles.
- **Treat shield hits as attack signals (Cisco Live Protect).** Manage > Device Security > Security advisories: Overview, Hits by status and Top security advisories by hits; Devices, Total hit count; investigate the source. Check with Cisco for current device support.
- **Re-validate the security posture on a schedule (Nexus Dashboard).** Review anomalies, advisories and compliance per fabric, and run delta analysis after each change window; check daily to catch config drift early; track the trend.
- **Keep ACI VRFs in enforced mode (default); alert on any change.** An unenforced VRF lets every endpoint reach every other.
- **Quarterly: review users, roles and security domains.**
- **After each patch window, confirm every switch reports the fixed release.** Manage > Fabric Software > Devices, Current version; History tab for failed updates.
- **Review post-update reports for new anomalies.** Update groups tab, Analysis column (telemetry-enabled fabrics). See [Exposure validation](validate-exposure-tenable.html).
:::

::: sources
**Sources:** [Configuring Users, Roles, and Security, Release 4.3.1](https://www.cisco.com/c/en/us/td/docs/dcn/nd/4x/articles-431/configuring-users-and-security.html) · [Managing Certificates in your Nexus Dashboard, Release 4.3.1](https://www.cisco.com/c/en/us/td/docs/dcn/nd/4x/articles-431/managing-certificates.html) · [Cisco ACI Hardening](https://www.cisco.com/c/en/us/td/docs/dcn/whitepapers/cisco-aci-hardening.html) · [Nexus Dashboard 4.3.1: Device security advisories](https://www.cisco.com/c/en/us/td/docs/dcn/nd/4x/articles-431/device-security-advisories.html) · [NX-OS 10.6(x) Security Configuration: Secure NX-OS with Live Protect](https://www.cisco.com/c/en/us/td/docs/dcn/nx-os/nexus9000/106x/configuration/security/cisco-nexus-9000-series-nx-os-security-configuration-guide-release-106x/m-secure-nx-os-with-live-protect.html) · [Live Protect for NX-OS solution overview](https://www.cisco.com/c/en/us/products/collateral/ios-nx-os-software/nx-os-software/solution-overview-nx-os-live-protect.html) · [Cisco Trust Center: Live Protect](https://www.cisco.com/site/us/en/about/trust-center/live-protect.html)
· [Nexus Dashboard 4.3.1: Advisories](https://www.cisco.com/c/en/us/td/docs/dcn/nd/4x/articles-431/identifying-advisories.html) · [Nexus Dashboard 4.3.1: Fabric Software](https://www.cisco.com/c/en/us/td/docs/dcn/nd/4x/articles-431/managing-your-fabric-software.html) · [Nexus Dashboard 4.3.1: Configuration Compliance](https://www.cisco.com/c/en/us/td/docs/dcn/nd/4x/articles-431/configuration-compliance.html) · [Cisco APIC Basic Configuration Guide, Release 6.0(x): Management](https://www.cisco.com/c/en/us/td/docs/dcn/aci/apic/6x/basic-configuration/cisco-apic-basic-configuration-guide-60x/management-60x.html) · [Cisco Security Vulnerability Policy](https://sec.cloudapps.cisco.com/security/center/resources/security_vulnerability_policy.html) · [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) · [ASD: Essential Eight Maturity Model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) · [Nexus Dashboard 4.3.x: Upgrading a Nexus Dashboard 4.x Cluster](https://www.cisco.com/c/en/us/td/docs/dcn/nd/4x/deployment/43x/cisco-nexus-dashboard-deployment-guide-43x/m-upgrading-411-nd-cluster-to-this-release.html) · [ASD ISM (December 2026): Guidelines for System Management](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management) · [Cisco Data Center Networking Software Subscriptions](https://cisco.com/c/en/us/products/collateral/software/guide-c07-743994.html) · [Cisco Nexus Dashboard Data Sheet](https://www.cisco.com/c/en/us/products/collateral/data-center-analytics/nexus-dashboard/datasheet-c78-744371.html)
:::
