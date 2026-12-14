---
title: Panorama and Strata Cloud Manager
vendor: paloalto
practice: security
order: 30
---

Panorama (M-Series or virtual), its Log Collectors, and Strata Cloud Manager (cloud management for NGFWs and Prisma Access). Both push policy to every firewall: treat them as Tier 0. Panorama runs PAN-OS, so the [firewall](paloalto-ngfw.html) patching, management access and authentication controls apply too.

## Discover

::: checklist
- **Inventory Panorama, Log Collectors and every managed firewall.** `Panorama > Managed Devices > Summary` (Device State, Software Version, Apps and Threat, HA Status, Last Master Key Push); Log Collectors: `show system info` on each one's CLI. Reconcile against Customer Support Portal `Products > Assets > All Assets`; firewalls missing from Panorama are blind spots. ([End-of-life hardware and software review](discover-end-of-life.html))
- **Send Panorama and firewall telemetry to Strata Cloud Manager (AIOps for NGFW Free or Premium).** NGFW List shows Panorama and its firewalls with software version, serial number and licence expiry.
- **Check whether Palo Alto's scans found Panorama's management interface on the internet.** Customer Support Portal `Products > Assets > All Assets > Remediation Required`: devices tagged PAN-SA-2024-0015, with last-seen time.
:::

## Prioritise

::: checklist
- **Subscribe to advisories for Panorama, PAN-OS and Strata Cloud Manager.** [RSS feed](https://security.paloaltonetworks.com/rss.xml) into your ticketing tool, or email via Customer Support Portal preferences.
- **Match each new advisory and CISA KEV entry against Panorama and the managed estate the same day.** Record a decision and owner. Panorama is Tier 0: an exploitable Panorama flaw goes first. ([Rapid Exposure Assessment](prioritise-rapid-exposure.html); [Current threats](current-threats-paloalto.html#cybersecurity))
- **Rank the whole estate in one view (Strata Cloud Manager Essentials or Pro, or AIOps for NGFW Premium).** `Insights > PAN-OS CVEs` covers every firewall and Panorama onboarded to the tenant; Generate Upgrade Recommendations for the impacted set.
:::

## Patch

::: checklist
- **Patch from a central platform: update Panorama from its own console and track it in Strata Cloud Manager (Panorama support licence; Strata Cloud Manager Essentials or Pro).** The support licence enables Panorama software and dynamic content updates: `Panorama > Dynamic Updates` (schedule Download And Install on both HA peers; schedules don't sync), then `Panorama > Software`. HA: upgrade the passive peer, suspend the active one (`Panorama > High Availability` > Operational Commands > Suspend local Panorama), upgrade it, then confirm both run the same release and Applications database. `Insights > PAN-OS CVEs` covers Panorama onboarded to the tenant. See [Network firmware and appliance updates](patch-network-firmware.html).
- **Patch exploited flaws in hours, not weeks.** Panorama gets the same fixes on the same clock as the firewalls. Within the hour: the advisory's workaround. Then the fixed hotfix (-h) release, passive peer first so the active one keeps managing (PAN-OS 12.1.4+: software patches, revertible), under a pre-approved emergency change. ISM: mitigate within 1 hour and remediate within 24 hours if exploitation against you is detected or suspected; 4 and 24 hours if a working exploit exists for an internet-facing asset; 24 and 48 hours for other assets ([ISM-2183 to ISM-2186](framework.html#e8)). [Current threats](current-threats-paloalto.html#cybersecurity).
- **Replace M-500; plan for M-200 and M-600.** M-500 EoL 28 Feb 2025. M-200 and M-600 stop at PAN-OS 11.2, supported on them until hardware EoL 15 Feb 2029. Replacements: M-300, M-700.
- **Daily config export off Panorama.** `Panorama > Scheduled Config Export`: Panorama's running config plus every managed firewall's. SCP, not FTP. Configure on both HA peers; scheduled exports don't sync. (E8: regular backups)
- **Record and rotate master keys across the estate.** Panorama can deploy new master keys to managed firewalls. Commit pending changes first; disable Config Sync on firewall HA pairs before deploying.
- **Upgrade Panorama first, then Log Collectors, then firewalls in stages by device group.** Panorama must be on the target release (or later) before the devices it manages. Keep Panorama, Log Collectors and firewalls on the same content release ([firewall checklist](paloalto-ngfw.html)). ([Patch and config automation](patch-automation.html))
- **Stagger content updates by device group.** `Panorama > Device Deployment > Dynamic Updates > Schedules`: Download and Install to selected firewalls. Security-first: a 6 to 12 hour installation threshold, staggered by device group or location.
- **Revert a bad content update from Panorama.** `Panorama > Device Deployment > Dynamic Updates`: revert to the previous version on selected firewalls, filtered by device group, with HA peers grouped.
:::

## Harden

### Admin access

::: checklist
- **Management network only, never the internet.** `Panorama > Setup > Interfaces > Management`: Permitted IP Addresses = bastion host. Keep managed firewalls on the management network.
- **Central admin auth with MFA (SAML or RADIUS).** Authentication Settings in `Panorama > Setup > Management`. One vaulted local superuser for break-glass. (E8: multi-factor authentication)
- **Least privilege with Admin Role profiles and access domains.** `Panorama > Admin Roles` and `Panorama > Access Domain`: each team gets only its device groups, templates and firewalls. Device Group and Template admins over Superuser. (E8: restrict administrative privileges)
- **Federate Strata Cloud Manager sign-in to your IdP.** SAML federation in `Common Services > Identity & Access > Identity Federations`; IdP MFA and joiner-leaver apply. (E8: multi-factor authentication)
- **Least-privilege Strata Cloud Manager roles for users and service accounts.** Superuser and Multitenant Superuser for a few named admins; predefined or custom roles for everyone else.
:::

### Configuration

::: checklist
- **Push hardened management settings from use-case templates.** e.g. an admin and role-based access template: same authentication, logging and management settings on every firewall.
- **Override local config when onboarding firewalls.** Push with Merge with Device Candidate Config, Include Device and Network Templates, Force Template Values.
- **Custom certificates between Panorama, Log Collectors and firewalls.** `Panorama > Setup > Management > Secure Communications Settings`: Customize Secure Server Communication with your SSL/TLS service profile and certificate profile. Then Allow Custom Certificate Only once every device uses them.
- **Install a device certificate on every managed firewall.** Needed for Palo Alto cloud services; Panorama can install it on all managed firewalls missing one.
:::

### Drift and posture

::: checklist
- **Watch for drift from a central platform: deploy Strata Cloud Manager Zero Trust Posture Center (Strata Cloud Manager Essentials or Pro; CloudConnector plugin 3.0.0+ on Panorama).** `Insights > Posture > Zero Trust Posture Center`: best practice checks on Panorama and managed firewall config, re-run on every Panorama commit; failed checks raise incidents with remediation steps and the failing config path. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Check every firewall matches Panorama.** `Panorama > Managed Devices > Summary`: Shared Policy and Template synchronised, Last Commit State succeeded. Investigate local changes and failed pushes. ([Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html))
- **Track the Essential Eight framework in Compliance Center (Strata Cloud Manager Pro).** `Insights > Posture > Compliance Center`; CloudConnector plugin 3.0.0+ on Panorama sends config on each commit.
- **Block non-compliant Panorama commits (Strata Cloud Manager Pro security checks; CloudConnector plugin).** Checks set to Block stop the commit to Panorama; admins can still save to the candidate config.
- **Give every posture exception an owner and an expiry date.** Security check exceptions take a name, a reason and an optional ticket number; Compliance Center counts total and expiring exceptions. Remove any without a current owner at each review.
:::

## Validate

::: checklist
- **Panorama and Log Collector logs to your SIEM.** Panorama's own logs from `Panorama > Log Settings`; firewall logs from each Collector Group's Collector Log Forwarding. (E8: restrict administrative privileges)
- **Audit admin activity across Panorama, firewalls and Log Collectors.** Tracking of Administrator Activity: every page visited and command run, to syslog.
- **Alert on commits and pushes with no matching change.** One push changes many firewalls.
- **Review Strata Cloud Manager audit logs.** Audit Logs in System Settings.
- **Re-validate the security posture on a schedule (Strata Cloud Manager Zero Trust Posture Center).** Re-check best practice scores and failed checks for Panorama and the firewalls in each device group, plus Config Cleanup's unused objects and zero-hit rules (Strata Cloud Manager Pro); set and record a target; track the pass rate against the industry average.
- **Quarterly: review Panorama roles, access domains and Strata Cloud Manager users.** Remove leavers, role changers and unused service accounts.
- **After each patch window, prove every device runs the fix.** `Panorama > Managed Devices > Summary`: Software Version and Apps and Threat on every firewall and HA peer. Panorama and Log Collectors too (`show system info`). ([Vulnerability management as a service](validate-vmaas.html))
- **Confirm no device is still listed as exposed.** `Insights > PAN-OS CVEs`: no impacted devices for the advisory; Customer Support Portal Remediation Required list empty.
:::

::: sources
**Sources:** [Panorama Administrator's Guide](https://docs.paloaltonetworks.com/panorama/administration) (last revised April 2026) · [Best Practices for Managing Firewalls with Panorama](https://docs.paloaltonetworks.com/best-practices/10-1/best-practices-for-managing-firewalls-with-panorama) · [Administrative Access Best Practices](https://docs.paloaltonetworks.com/best-practices/10-1/administrative-access-best-practices) · [Strata Cloud Manager Getting Started](https://docs.paloaltonetworks.com/strata-cloud-manager/getting-started) · [Common Services: Identity & Access](https://docs.paloaltonetworks.com/common-services/identity-and-access-access-management) · [Hardware End-of-Life Dates](https://www.paloaltonetworks.com/services/support/end-of-life-announcements/hardware-end-of-life-dates) · [Palo Alto Networks Security Advisories](https://security.paloaltonetworks.com/) · [Security advisories RSS feed](https://security.paloaltonetworks.com/rss.xml) · [Palo Alto advisory CVE-2024-0012 (Remediation Required list)](https://security.paloaltonetworks.com/CVE-2024-0012) · [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) · [Managed Firewall Information](https://docs.paloaltonetworks.com/ngfw/help/12-1/panorama-web-interface/panorama-managed-devices-summary/managed-firewall-information) · [Insights: NGFW List](https://docs.paloaltonetworks.com/strata-cloud-manager/navigation/insights-scm/ngfw-devices) · [Insights: PAN-OS CVEs](https://docs.paloaltonetworks.com/strata-cloud-manager/navigation/insights-scm/pan-os-cve) · [Install Updates for Panorama in an HA Configuration](https://docs.paloaltonetworks.com/pan-os/11-1/pan-os-upgrade/upgrade-panorama/install-content-and-software-updates-for-panorama/install-updates-for-panorama-with-ha-configuration) · [Upgrade Firewalls When Panorama Is Internet-Connected](https://docs.paloaltonetworks.com/pan-os/11-1/pan-os-upgrade/upgrade-pan-os/upgrade-the-firewall-pan-os-from-panorama/upgrade-firewalls-when-panorama-is-internet-connected) · [Deploy an Update to Log Collectors](https://docs.paloaltonetworks.com/pan-os/11-1/pan-os-upgrade/upgrade-panorama/deploy-updates-to-firewalls-log-collectors-and-wildfire-appliances-using-panorama/deploy-an-update-to-log-collectors-when-panorama-is-internet-connected) · [Schedule Dynamic Content Updates (Panorama)](https://docs.paloaltonetworks.com/ngfw/help/12-1/panorama-web-interface/panorama-device-deployment/schedule-dynamic-content-updates) · [Best Practices for Content Updates: Security-First](https://docs.paloaltonetworks.com/pan-os/11-1/pan-os-upgrade/software-and-content-updates/best-practices-for-app-and-threat-content-updates/best-practices-security-first) · [Revert Content (Panorama)](https://docs.paloaltonetworks.com/ngfw/help/12-1/panorama-web-interface/panorama-device-deployment/panorama-dynamic-updates-revert-content) · [Insights: Compliance Center](https://docs.paloaltonetworks.com/strata-cloud-manager/navigation/insights-scm/compliance-center) · [ASD: ISM (December 2026), Guidelines for system management](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management) · [Register Panorama and Install Licenses](https://docs.paloaltonetworks.com/panorama/getting-started/set-up-panorama/register-panorama-and-install-licenses) · [Upgrade Panorama with an Internet Connection](https://docs.paloaltonetworks.com/pan-os/11-1/pan-os-upgrade/upgrade-panorama/install-content-and-software-updates-for-panorama/install-updates-for-panorama-with-internet-connection) · [Install a PAN-OS Software Patch](https://docs.paloaltonetworks.com/pan-os/11-1/pan-os-upgrade/upgrade-panorama/deploy-updates-to-firewalls-log-collectors-and-wildfire-appliances-using-panorama/install-a-pan-os-software-patch-panorama-managed-devices) · [Insights: Zero Trust Posture Center](https://docs.paloaltonetworks.com/strata-cloud-manager/navigation/insights-scm/zero-trust-posture-center) · [Built-In Best Practices in Strata Cloud Manager](https://docs.paloaltonetworks.com/strata-cloud-manager/getting-started/overview/built-in-best-practices) · [Security Posture Settings](https://docs.paloaltonetworks.com/strata-cloud-manager/navigation/configuration-scm/security-posture/security-posture-settings) · [Custom Posture Check Management (exceptions)](https://docs.paloaltonetworks.com/strata-cloud-manager/aiops/manage-incidents/incident-settings-framework/custom-posture-check) · [Strata Cloud Manager Licenses](https://docs.paloaltonetworks.com/strata-cloud-manager/activation-and-onboarding/strata-cloud-manager-licenses-and-support) · [Config Cleanup](https://docs.paloaltonetworks.com/strata-cloud-manager/navigation/configuration-scm/security-posture/config-cleanup)
:::
