---
title: Next-generation firewalls (PAN-OS on PA-Series and VM-Series)
vendor: paloalto
practice: security
order: 29
---

PA-Series and VM-Series firewalls on PAN-OS, at the edge or internal, managed locally or from Panorama or Strata Cloud Manager. Running GlobalProtect? Also use the [GlobalProtect](paloalto-globalprotect.html) checklist.

::: warning
**PAN-OS is under active attack.** 2024: GlobalProtect command injection and chained management interface flaws, both used by ransomware (CISA). 2026 CISA KEV additions: User-ID Authentication Portal unauthenticated root (May), GlobalProtect auth bypass used by ransomware (May), management interface code injection (October), SAML signature validation affecting GlobalProtect, management and Panorama logins (December). Fixed releases: [Current threats](current-threats-paloalto.html#cybersecurity).
:::

## Discover

::: checklist
- **Keep a live inventory of every firewall: model, serial, PAN-OS and content version, HA state.** `Panorama > Managed Devices > Summary` (Software Version, Apps and Threat, HA Status, Device State). Reconcile against Customer Support Portal `Products > Assets > All Assets` to find firewalls Panorama doesn't manage. ([End-of-life hardware and software review](discover-end-of-life.html))
- **Add a cloud view of the estate (AIOps for NGFW Free or Premium).** Strata Cloud Manager NGFW List: firewalls and Panorama by model, software version, serial number and licence expiry.
- **Check whether Palo Alto's scans found your management interface on the internet.** Customer Support Portal `Products > Assets > All Assets > Remediation Required`: devices tagged PAN-SA-2024-0015, with last-seen time. Not a complete list.
- **Record every internet-facing service on each firewall.** Untrusted-zone interfaces with an Interface Mgmt profile, GlobalProtect portal or gateway, Authentication Portal or Response Pages; scan them from outside ([Attack surface and asset discovery](discover-attack-surface.html)).
:::

## Prioritise

::: checklist
- **Subscribe to Palo Alto security advisories.** [RSS feed](https://security.paloaltonetworks.com/rss.xml) into your ticketing tool, or email via Customer Support Portal preferences. Products: PAN-OS, Panorama, GlobalProtect App, User-ID Agent.
- **Match each new advisory and CISA KEV entry against the inventory the same day.** Affected versions plus the advisory's Required Configuration; record a decision and owner. Exploited and internet-facing = emergency change. ([Rapid Exposure Assessment](prioritise-rapid-exposure.html); [Current threats](current-threats-paloalto.html#cybersecurity))
- **See which firewalls each PAN-OS advisory affects (Strata Cloud Manager Essentials or Pro, or AIOps for NGFW Premium).** `Insights > PAN-OS CVEs`: impacted devices by version and enabled features; select them, Generate Upgrade Recommendations. Per firewall: PAN-OS Known Vulnerability incident in `Incidents > Incidents`.
:::

## Patch

::: checklist
- **Patch exploited flaws on internet-facing firewalls within 48 hours; other flaws on them within two weeks.** Fixed release from the latest advisory, starting with every PAN-OS flaw on CISA KEV: [Current threats](current-threats-paloalto.html#cybersecurity). (E8: patch operating systems)
- **Run the preferred release for your version.** [Support PAN-OS Software Release Guidance](https://live.paloaltonetworks.com/t5/Customer-Resources/Support-PAN-OS-Software-Release-Guidance/ta-p/258304). Check advisories and release notes before upgrading.
- **Upgrade before your PAN-OS version reaches end of life.** 11.0, 10.1 and earlier: past EoL. 10.2 extended support ends 31 Mar 2027; 11.1 and 11.2 on 31 Aug 2027. 12.1 supported to 28 Aug 2029; 12.2 to 30 Jul 2030. (E8: patch operating systems)
- **Replace firewalls that can't run a current release.** PA-220/PA-220R stop at 10.2; PA-800 and PA-3200 at 11.1; PA-5200 at 11.2. Hardware EoL: PA-220 31 Jan 2028, PA-220R 31 Jan 2030, PA-3200 and PA-5200 31 Aug 2028, PA-800 31 Aug 2029.
- **Schedule content updates and subscribe to advisories.** `Device > Dynamic Updates`: schedule Applications and Threats and other content; check they succeed. Subscribe to advisory and software update emails on the Customer Support Portal.
- **Back up configs off the firewall.** `Device > Setup > Operations > Export named configuration snapshot`, or Panorama's scheduled export ([Panorama](paloalto-panorama.html)). (E8: regular backups)
- **Upgrade in stages: Panorama and Log Collectors, then a pilot device group, then the rest.** `Panorama > Device Deployment > Software`: Validate for the upgrade path, Deploy, Install to selected firewalls. Cloud-managed: Software Update Grouping Rules and Schedules under `Configuration > NGFW and Prisma Access Setup > Software Update`. ([Network firmware and appliance updates](patch-network-firmware.html))
- **Upgrade HA pairs one peer at a time.** HA Upgrade Orchestration (Panorama Install dialog, PAN-OS 12.1.2+; Strata Cloud Manager schedule, feature flag enabled by Support) upgrades the passive or active-secondary peer first. Manual: clear Preemptive, suspend and upgrade the active (primary) peer, unsuspend it, then upgrade the other.
- **Pre-approve an emergency change for exploited flaws on internet-facing firewalls (E8: 48 hours).** Named approver, pilot firewall and window agreed in advance. PAN-OS 12.1.4+: software patches from `Panorama > Device Deployment > Software` with Include Patch; revertible.
- **Plan rollback before every upgrade.** `Panorama > Setup > Operations > Export Panorama and devices config bundle`; downgrade within a feature release keeps the config; revert content from `Panorama > Device Deployment > Dynamic Updates`.
:::

## Harden

### Management access

::: checklist
- **Keep the management interface off the internet (PAN-OS permitted IP addresses).** `Device > Setup > Interfaces > Management`: HTTPS and SSH only; Permitted IP Addresses = bastion host and management subnets.
- **No management on internet-facing or untrusted interfaces (Interface Mgmt profiles).** `Network > Network Profiles > Interface Mgmt`: no HTTP, HTTPS, SSH or Telnet there, including interfaces hosting a GlobalProtect portal or gateway. Turn off Response Pages in untrusted zones; don't expose the User-ID Authentication Portal, and disable it if unused. Check the exposed-device list in the Customer Support Portal ([advisory](https://security.paloaltonetworks.com/CVE-2024-0012)).
- **Reach management only through a bastion host, via a data port.** Inbound management traffic then gets Security policy, decryption and a Vulnerability Protection profile.
- **Central admin auth with MFA (SAML or RADIUS).** Admin auth supports SAML, RADIUS, TACACS+, LDAP and Kerberos, but web UI MFA works only via SAML or RADIUS; SAML can't sign in to the CLI, so use RADIUS with MFA or SSH keys there. (E8: multi-factor authentication)
- **Replace `admin` with one vaulted local superuser.** Create a local account (Dynamic, Superuser), sign in with it, delete `admin`. Break-glass only; the only local account.
- **Named admins with least privilege (Admin Role profiles).** `Device > Admin Roles`: read-only dynamic roles or custom profiles, not Superuser. Review custom profiles after upgrades; they don't gain new features automatically. (E8: restrict administrative privileges)
- **Set lockout, session, password and API key limits.** `Device > Setup > Management > Authentication Settings`: Idle Timeout, Failed Attempts, Lockout Time, API Key Lifetime. Enable Minimum Password Complexity. Revoke all API keys if one is compromised.
- **Enterprise CA certificate and TLS 1.2+ for management (SSL/TLS service profile).** SHA-256 or stronger. Min Version TLSv1.2 in the profile; select it in `Device > Setup > Management > General Settings`.
:::

### Configuration

::: checklist
- **Block known malicious IPs both ways (built-in external dynamic lists, Advanced Threat Prevention).** Deny rules for `Palo Alto Networks - Known malicious IP addresses` at the top of the rulebase, logging on.
- **Best-practice security profiles on every allow rule (Advanced Threat Prevention, Advanced WildFire, Advanced URL Filtering, Advanced DNS Security).** Antivirus, Anti-Spyware, Vulnerability Protection, URL Filtering, File Blocking, WildFire Analysis, in a profile group named `default` so new rules get them.
- **Allow by application and user, never by port (App-ID).** Service `application-default`, not `any`; convert port-based rules with Policy Optimizer. Log at Session End on `interzone-default`.
- **Zone Protection on every zone; DoS Protection on critical servers.** Classified DoS Protection profiles for internet-facing servers. Dedicated DDoS protection in front for volumetric attacks.
- **Decrypt traffic (decryption policy).** Everything except sensitive categories such as financial-services, health-and-medicine and government. Undecrypted traffic can't be scanned.
- **Block credential submission to risky sites (credential phishing prevention, Advanced URL Filtering).** Block User Credential Submission for phishing, malware and other known-bad categories on every internet-access rule; credential detection via User-ID.
- **Replace and rotate the master key.** `Device > Master Key and Diagnostics`: Lifetime 2 years or less, Time for Reminder; change it at the reminder; store it access-controlled. Expired key = reboot to maintenance mode and factory reset. PAN-OS 12.2.2+: commits fail after a grace period (default 60 days) once the default key is detected.
- **Encrypt HA1 between HA peers, especially when not directly connected.** Export HA keys (`Device > Certificate Management > Certificates > Export HA key`), then Encryption Enabled in `Device > High Availability > HA Communications > Control Link (HA1)`.
:::

### Drift checks

::: checklist
- **Track the Essential Eight framework in Compliance Center (Strata Cloud Manager Pro).** `Insights > Posture > Compliance Center`. Panorama-managed firewalls need the CloudConnector plugin 3.0.0+. Failed checks raise incidents with remediation steps. ([Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html))
:::

## Validate

::: checklist
- **Logs to your SIEM over TLS (Log Forwarding profiles).** `Objects > Log Forwarding`: profile named `default` so new rules and zones use it. `Device > Log Settings`: System, Configuration, User-ID, GlobalProtect, HIP Match. Syslog over SSL uses TLS 1.2. (E8: restrict administrative privileges)
- **Alert on admin logins, failed logins and config changes.** Repeated or unusual-hour logins, unusual source addresses, new accounts, password and role changes, unscheduled commits. Check the Dashboard admin login indicators.
- **Audit admin activity and every change.** Tracking of Administrator Activity sends web UI and CLI audit logs to syslog (not stored on the firewall). Require commit descriptions; compare in `Device > Config Audit`.
- **Investigate unexpected reboots and maintenance mode.** Repeated exploitation of the 2026 SAML flaw causes them.
- **Run the Best Practice Assessment regularly (Strata Cloud Manager).** Rulebase, security profiles and authentication settings, with failing checks.
- **Quarterly: review admin accounts, roles and management access rules.** Remove leavers from management groups, Permitted IP lists and Security rules.
- **After each patch window, prove every firewall runs the fix.** Fixed release or patch on every firewall and HA peer in `Panorama > Managed Devices > Summary` (Software Version); no impacted devices in `Insights > PAN-OS CVEs`; rescan internet-facing addresses ([Exposure validation](validate-exposure-tenable.html)).
- **Where you rely on Threat IDs, prove they're active.** Apps and Threat content at or above the advisory's version; signature action block in `Objects > Security Profiles > Vulnerability Protection > Exceptions` (Show all signatures); profile on the rule carrying the traffic; hits in `Monitor > Logs > Threat`. PAN-OS 12.2.2+ with GlobalProtect: PAN-OS Shield enabled (off by default).
:::

::: sources
**Sources:** [PAN-OS Administrator's Guide](https://docs.paloaltonetworks.com/ngfw/administration) (last revised September 2026) · [Administrative Access Best Practices](https://docs.paloaltonetworks.com/best-practices/10-1/administrative-access-best-practices) · [Internet Gateway Best Practice Security Policy](https://docs.paloaltonetworks.com/best-practices/internet-gateway-best-practices) · [DoS and Zone Protection Best Practices](https://docs.paloaltonetworks.com/best-practices/dos-and-zone-protection-best-practices) · [Configure the Master Key](https://docs.paloaltonetworks.com/ngfw/administration/certificate-management/master-key-encryption/configure-master-key/configure-the-master-key-panorama-and-pan-os) · [Administrative Authentication](https://docs.paloaltonetworks.com/ngfw/administration/firewall-administration/manage-firewall-administrators/administrative-authentication) · [End-of-Life Summary](https://www.paloaltonetworks.com/services/support/end-of-life-announcements/end-of-life-summary) · [Hardware End-of-Life Dates](https://www.paloaltonetworks.com/services/support/end-of-life-announcements/hardware-end-of-life-dates) · [Support PAN-OS Software Release Guidance](https://live.paloaltonetworks.com/t5/Customer-Resources/Support-PAN-OS-Software-Release-Guidance/ta-p/258304) · [Palo Alto Networks Security Advisories](https://security.paloaltonetworks.com/) · [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) · [ASD: Essential Eight maturity model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) · [Security advisories RSS feed](https://security.paloaltonetworks.com/rss.xml) · [Palo Alto advisory CVE-2024-0012 (Remediation Required list)](https://security.paloaltonetworks.com/CVE-2024-0012) · [Insights: NGFW List](https://docs.paloaltonetworks.com/strata-cloud-manager/navigation/insights-scm/ngfw-devices) · [Insights: PAN-OS CVEs](https://docs.paloaltonetworks.com/strata-cloud-manager/navigation/insights-scm/pan-os-cve) · [Assess Vulnerabilities](https://docs.paloaltonetworks.com/strata-cloud-manager/aiops/security-posture/assess-vulnerabilities) · [Upgrade Firewalls When Panorama Is Internet-Connected](https://docs.paloaltonetworks.com/pan-os/11-1/pan-os-upgrade/upgrade-pan-os/upgrade-the-firewall-pan-os-from-panorama/upgrade-firewalls-when-panorama-is-internet-connected) · [Upgrade an HA Firewall Pair](https://docs.paloaltonetworks.com/pan-os/11-1/pan-os-upgrade/upgrade-pan-os/upgrade-the-firewall-pan-os/upgrade-an-ha-firewall-pair) · [Manage Software and Content Updates (Panorama)](https://docs.paloaltonetworks.com/ngfw/help/12-1/panorama-web-interface/panorama-device-deployment/manage-software-and-content-updates) · [Upgrade Cloud-Managed NGFWs](https://docs.paloaltonetworks.com/ngfw/getting-started/manage-your-ngfws/upgrade-cloud-managed-ngfws) · [HA Upgrade Orchestration](https://docs.paloaltonetworks.com/ngfw/getting-started/manage-your-ngfws/upgrade-cloud-managed-ngfws/ha-upgrade-orchestration) · [Install a PAN-OS Software Patch](https://docs.paloaltonetworks.com/pan-os/11-1/pan-os-upgrade/upgrade-panorama/deploy-updates-to-firewalls-log-collectors-and-wildfire-appliances-using-panorama/install-a-pan-os-software-patch-panorama-managed-devices) · [Downgrade to a Previous Maintenance Release](https://docs.paloaltonetworks.com/pan-os/11-1/pan-os-upgrade/upgrade-pan-os/downgrade-pan-os/downgrade-a-firewall-to-a-previous-maintenance-release) · [Revert Content (Panorama)](https://docs.paloaltonetworks.com/ngfw/help/12-1/panorama-web-interface/panorama-device-deployment/panorama-dynamic-updates-revert-content) · [Insights: Compliance Center](https://docs.paloaltonetworks.com/strata-cloud-manager/navigation/insights-scm/compliance-center) · [Managed Firewall Information](https://docs.paloaltonetworks.com/ngfw/help/12-1/panorama-web-interface/panorama-managed-devices-summary/managed-firewall-information) · [Create Threat Exceptions](https://docs.paloaltonetworks.com/advanced-threat-prevention/administration/configure-threat-prevention/create-threat-exceptions) · [PAN-OS Shield](https://docs.paloaltonetworks.com/ngfw/administration/security-settings/panos-shield)
:::
