---
title: Panorama and Strata Cloud Manager
vendor: paloalto
practice: security
order: 30
---

Panorama (M-Series or virtual), its Log Collectors, and Strata Cloud Manager (cloud management for NGFWs and Prisma Access). Both push policy to every firewall: treat them as Tier 0. Panorama runs PAN-OS, so the [firewall](paloalto-ngfw.html) patching, management access and authentication controls apply too.

## Patch

::: checklist
- **Patch Panorama as fast as the firewalls.** The exploited 2026 management interface and SAML flaws affect Panorama too. Fixed releases: [Current threats](current-threats-paloalto.html#cybersecurity). (E8: patch operating systems)
- **Replace M-500; plan for M-200 and M-600.** M-500 EoL 28 Feb 2025. M-200 and M-600 stop at PAN-OS 11.2, supported on them until hardware EoL 15 Feb 2029. Replacements: M-300, M-700.
- **Daily config export off Panorama.** `Panorama > Scheduled Config Export`: Panorama's running config plus every managed firewall's. SCP, not FTP. Configure on both HA peers; scheduled exports don't sync. (E8: regular backups)
- **Record and rotate master keys across the estate.** Panorama can deploy new master keys to managed firewalls. Commit pending changes first; disable Config Sync on firewall HA pairs before deploying.
:::

## Admin access

::: checklist
- **Management network only, never the internet.** `Panorama > Setup > Interfaces > Management`: Permitted IP Addresses = bastion host. Keep managed firewalls on the management network.
- **Central admin auth with MFA (SAML or RADIUS).** Authentication Settings in `Panorama > Setup > Management`. One vaulted local superuser for break-glass. (E8: multi-factor authentication)
- **Least privilege with Admin Role profiles and access domains.** `Panorama > Admin Roles` and `Panorama > Access Domain`: each team gets only its device groups, templates and firewalls. Device Group and Template admins over Superuser. (E8: restrict administrative privileges)
- **Federate Strata Cloud Manager sign-in to your IdP.** SAML federation in `Common Services > Identity & Access > Identity Federations`; IdP MFA and joiner-leaver apply. (E8: multi-factor authentication)
- **Least-privilege Strata Cloud Manager roles for users and service accounts.** Superuser and Multitenant Superuser for a few named admins; predefined or custom roles for everyone else.
:::

## Hardening

::: checklist
- **Push hardened management settings from use-case templates.** e.g. an admin and role-based access template: same authentication, logging and management settings on every firewall.
- **Override local config when onboarding firewalls.** Push with Merge with Device Candidate Config, Include Device and Network Templates, Force Template Values.
- **Custom certificates between Panorama, Log Collectors and firewalls.** `Panorama > Setup > Management > Secure Communications Settings`: Customize Secure Server Communication with your SSL/TLS service profile and certificate profile. Then Allow Custom Certificate Only once every device uses them.
- **Install a device certificate on every managed firewall.** Needed for Palo Alto cloud services; Panorama can install it on all managed firewalls missing one.
:::

## Monitoring

::: checklist
- **Panorama and Log Collector logs to your SIEM.** Panorama's own logs from `Panorama > Log Settings`; firewall logs from each Collector Group's Collector Log Forwarding. (E8: restrict administrative privileges)
- **Audit admin activity across Panorama, firewalls and Log Collectors.** Tracking of Administrator Activity: every page visited and command run, to syslog.
- **Alert on commits and pushes with no matching change.** One push changes many firewalls.
- **Review Strata Cloud Manager audit logs and best practice scores.** Audit Logs in System Settings; best practice scores and failed checks.
- **Quarterly: review Panorama roles, access domains and Strata Cloud Manager users.** Remove leavers, role changers and unused service accounts.
:::

::: sources
**Sources:** [Panorama Administrator's Guide](https://docs.paloaltonetworks.com/panorama/administration) (last revised April 2026) · [Best Practices for Managing Firewalls with Panorama](https://docs.paloaltonetworks.com/best-practices/10-1/best-practices-for-managing-firewalls-with-panorama) · [Administrative Access Best Practices](https://docs.paloaltonetworks.com/best-practices/10-1/administrative-access-best-practices) · [Strata Cloud Manager Getting Started](https://docs.paloaltonetworks.com/strata-cloud-manager/getting-started) · [Common Services: Identity & Access](https://docs.paloaltonetworks.com/common-services/identity-and-access-access-management) · [Hardware End-of-Life Dates](https://www.paloaltonetworks.com/services/support/end-of-life-announcements/hardware-end-of-life-dates) · [Palo Alto Networks Security Advisories](https://security.paloaltonetworks.com/)
:::
