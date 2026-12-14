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
- **Patch Panorama as fast as the firewalls.** The exploited 2026 management interface and SAML flaws affect Panorama too. Fixed releases: [Current threats](current-threats-paloalto.html#cybersecurity). (E8: patch operating systems)
- **Replace M-500; plan for M-200 and M-600.** M-500 EoL 28 Feb 2025. M-200 and M-600 stop at PAN-OS 11.2, supported on them until hardware EoL 15 Feb 2029. Replacements: M-300, M-700.
- **Daily config export off Panorama.** `Panorama > Scheduled Config Export`: Panorama's running config plus every managed firewall's. SCP, not FTP. Configure on both HA peers; scheduled exports don't sync. (E8: regular backups)
- **Record and rotate master keys across the estate.** Panorama can deploy new master keys to managed firewalls. Commit pending changes first; disable Config Sync on firewall HA pairs before deploying.
- **Upgrade Panorama first, then Log Collectors, then firewalls.** Panorama HA: upgrade the passive peer, suspend the primary to fail over (`Panorama > High Availability` > Operational Commands > Suspend local Panorama), then upgrade it. Firewalls in stages by device group ([firewall checklist](paloalto-ngfw.html)). ([Patch and config automation](patch-automation.html))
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

### Drift checks

::: checklist
- **Check every firewall matches Panorama.** `Panorama > Managed Devices > Summary`: Shared Policy and Template synchronised, Last Commit State succeeded. Investigate local changes and failed pushes. ([Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html))
- **Track the Essential Eight framework in Compliance Center (Strata Cloud Manager Pro).** `Insights > Posture > Compliance Center`; CloudConnector plugin 3.0.0+ on Panorama sends config on each commit.
:::

## Validate

::: checklist
- **Panorama and Log Collector logs to your SIEM.** Panorama's own logs from `Panorama > Log Settings`; firewall logs from each Collector Group's Collector Log Forwarding. (E8: restrict administrative privileges)
- **Audit admin activity across Panorama, firewalls and Log Collectors.** Tracking of Administrator Activity: every page visited and command run, to syslog.
- **Alert on commits and pushes with no matching change.** One push changes many firewalls.
- **Review Strata Cloud Manager audit logs and best practice scores.** Audit Logs in System Settings; best practice scores and failed checks.
- **Quarterly: review Panorama roles, access domains and Strata Cloud Manager users.** Remove leavers, role changers and unused service accounts.
- **After each patch window, prove every device runs the fix.** `Panorama > Managed Devices > Summary`: Software Version and Apps and Threat on every firewall and HA peer. Panorama and Log Collectors too (`show system info`). ([Vulnerability management as a service](validate-vmaas.html))
- **Confirm no device is still listed as exposed.** `Insights > PAN-OS CVEs`: no impacted devices for the advisory; Customer Support Portal Remediation Required list empty.
:::

::: sources
**Sources:** [Panorama Administrator's Guide](https://docs.paloaltonetworks.com/panorama/administration) (last revised April 2026) · [Best Practices for Managing Firewalls with Panorama](https://docs.paloaltonetworks.com/best-practices/10-1/best-practices-for-managing-firewalls-with-panorama) · [Administrative Access Best Practices](https://docs.paloaltonetworks.com/best-practices/10-1/administrative-access-best-practices) · [Strata Cloud Manager Getting Started](https://docs.paloaltonetworks.com/strata-cloud-manager/getting-started) · [Common Services: Identity & Access](https://docs.paloaltonetworks.com/common-services/identity-and-access-access-management) · [Hardware End-of-Life Dates](https://www.paloaltonetworks.com/services/support/end-of-life-announcements/hardware-end-of-life-dates) · [Palo Alto Networks Security Advisories](https://security.paloaltonetworks.com/) · [Security advisories RSS feed](https://security.paloaltonetworks.com/rss.xml) · [Palo Alto advisory CVE-2024-0012 (Remediation Required list)](https://security.paloaltonetworks.com/CVE-2024-0012) · [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) · [Managed Firewall Information](https://docs.paloaltonetworks.com/ngfw/help/12-1/panorama-web-interface/panorama-managed-devices-summary/managed-firewall-information) · [Insights: NGFW List](https://docs.paloaltonetworks.com/strata-cloud-manager/navigation/insights-scm/ngfw-devices) · [Insights: PAN-OS CVEs](https://docs.paloaltonetworks.com/strata-cloud-manager/navigation/insights-scm/pan-os-cve) · [Install Updates for Panorama in an HA Configuration](https://docs.paloaltonetworks.com/pan-os/11-1/pan-os-upgrade/upgrade-panorama/install-content-and-software-updates-for-panorama/install-updates-for-panorama-with-ha-configuration) · [Upgrade Firewalls When Panorama Is Internet-Connected](https://docs.paloaltonetworks.com/pan-os/11-1/pan-os-upgrade/upgrade-pan-os/upgrade-the-firewall-pan-os-from-panorama/upgrade-firewalls-when-panorama-is-internet-connected) · [Deploy an Update to Log Collectors](https://docs.paloaltonetworks.com/pan-os/11-1/pan-os-upgrade/upgrade-panorama/deploy-updates-to-firewalls-log-collectors-and-wildfire-appliances-using-panorama/deploy-an-update-to-log-collectors-when-panorama-is-internet-connected) · [Schedule Dynamic Content Updates (Panorama)](https://docs.paloaltonetworks.com/ngfw/help/12-1/panorama-web-interface/panorama-device-deployment/schedule-dynamic-content-updates) · [Best Practices for Content Updates: Security-First](https://docs.paloaltonetworks.com/pan-os/11-1/pan-os-upgrade/software-and-content-updates/best-practices-for-app-and-threat-content-updates/best-practices-security-first) · [Revert Content (Panorama)](https://docs.paloaltonetworks.com/ngfw/help/12-1/panorama-web-interface/panorama-device-deployment/panorama-dynamic-updates-revert-content) · [Insights: Compliance Center](https://docs.paloaltonetworks.com/strata-cloud-manager/navigation/insights-scm/compliance-center)
:::
