---
title: Prisma SD-WAN
vendor: paloalto
practice: networking
order: 9
---

Prisma SD-WAN (formerly CloudGenix) in Strata Cloud Manager: branch and data centre ION devices, the controller tenant and the Prisma Access connection. Palo Alto Networks updates the controller, with advance notice; you upgrade the IONs.

::: warning
**ION releases 5.6 and 6.1 are past end of life (30 Jun 2026); ION 7000 hardware reaches end of life 1 Feb 2027.** No more fixes. Replace the ION 7000 rather than upgrade it.
:::

## Discover

::: checklist
- **Keep a live inventory of every ION: type, serial, software version, state, HA role.** Strata Cloud Manager ION Devices list (Device Info, Software, State, Redundancy) and `Configuration > Prisma SD-WAN > ION Devices > Claimed`. Track release and hardware end-of-life dates against it ([End-of-life hardware and software review](discover-end-of-life.html)).
- **Record every internet-facing ION port.** Public WAN addresses per site into your external scan scope ([Attack surface and asset discovery](discover-attack-surface.html)).
:::

## Prioritise

::: checklist
- **Subscribe to Prisma SD-WAN ION and Prisma SD-WAN advisories.** [RSS feed](https://security.paloaltonetworks.com/rss.xml) into your ticketing tool, or email via Customer Support Portal preferences.
- **Match each new advisory and CISA KEV entry against ION releases the same day.** Affected releases and conditions (e.g. IPv6 enabled); record a decision and owner. ([Rapid Exposure Assessment](prioritise-rapid-exposure.html); [Current threats](current-threats-paloalto.html#networking))
:::

## Patch

::: checklist
- **Patch from a central platform: deploy ION software upgrades from Strata Cloud Manager (Prisma SD-WAN).** Palo Alto Networks upgrades the controller; ION upgrades are yours and never automatic: `Configuration > Prisma SD-WAN > ION Devices > Claimed` > Bulk Software Upgrades (up to 50 devices per batch), or scheduled download and upgrade jobs per device with retry, abort and roll back to an older version. Pick releases from the ION Software Release Guidelines on Live Community. (E8: patch operating systems) See [Network firmware and appliance updates](patch-network-firmware.html).
- **Patch exploited flaws in hours, not weeks.** Download the fixed ION release ahead (a download-only job, then schedule the upgrade); upgrade in batches of up to 50, internet-facing sites first; HA branches backup ION first; apply the advisory's workaround meanwhile; run it under a pre-approved emergency change. Palo Alto Networks applies urgent controller fixes itself, aiming for 48 hours' notice: subscribe to the Palo Alto Networks SASE status page. ISM: mitigate within 1 hour and remediate within 24 hours if exploitation against you is detected or suspected; 4 and 24 hours if a working exploit exists for an internet-facing asset; 24 and 48 hours for other assets ([ISM-2183 to ISM-2186](framework.html#e8)). ION fixed releases: [Current threats](current-threats-paloalto.html#networking).
- **Move every ION off end-of-life releases.** 5.6 and 6.1 ended 30 Jun 2026; 6.4 ends 28 Feb 2027, 6.3 on 31 Aug 2027, 6.5 on 15 Feb 2028. The Devices page has flagged end-of-life software since Feb 2026.
- **Replace ION 7000 devices before 1 Feb 2027.** Hardware EoL. Last supported releases: 6.1 (already EoL) and 6.3.
- **Plan replacement of ION 1000, 2000, 3000 and 9000.** ION 1000, 2000 and 3000 max release 6.5. EoL: ION 1000 and 2000 on 1 Feb 2029; ION 3000 and 9000 on 1 Aug 2029.
- **Upgrade IONs in scheduled batches, pilot sites first.** Bulk Software Upgrades > Configure Schedule: download ahead, upgrade in the window. ([Network firmware and appliance updates](patch-network-firmware.html))
- **Upgrade branch HA pairs backup first.** Upgrade the backup ION, raise its priority above the active one (40-point gap, preemption on), upgrade the other, then restore the original roles.
:::

## Harden

### Admin access

::: checklist
- **Admin SSO with MFA (Common Services).** Same SAML federation and MFA as Prisma Access. (E8: multi-factor authentication)
- **Superuser and Multitenant Superuser for a named few.** Only where full access is required. Others: Network Administrator, Security Administrator or View-only User. (E8: restrict administrative privileges)
- **ION CLI logins via TACACS+ (Prisma SD-WAN AAA profile).** `Configuration > Prisma SD-WAN > Profiles and Templates > AAA`, up to four servers, attached to each device. TACACS+ returns the super, readonly or monitor role.
- **Device session access only where needed (Device Toolkit).** Enable Device Session Access per device. Enable Outbound SSH: keep default No. Set Inactive Interval, Retry Login Count, Account Disabled Interval.
- **Limit offline recovery with one-time passwords (Device Access One-Time Password).** Generated from the web UI by a Super user. Max attempts and expiry: `Configuration > Prisma SD-WAN > System > Device Offline Access`.
- **Physically secure every ION in locked rooms or racks.** The default console login for unclaimed devices is in public documentation.
:::

### Configuration

::: checklist
- **Claim only the IONs you expect.** Match the serial in `Configuration > Prisma SD-WAN > ION Devices > Unclaimed`. Claiming authenticates the device and loads your customer-specific certificates.
- **Zone-based firewall at every site.** Default rule denies inter-zone traffic; unsolicited inbound to a public WAN port is always dropped. Typical zones: guest, corporate LAN, internet underlay, corporate WAN.
- **Restrict management services on every interface (device management policies).** Internet ports block Ping, SNMP and SSH by default; LAN and private WAN ports allow them. Limit to management networks.
- **AES-256-GCM on Secure Fabric tunnels.** Needs 6.5.1+ on both IONs. New sites enable all four ciphers and the controller picks the strongest common one. Existing sites: Branch Site Details > Configure Ciphers, enable GCM.
- **Connect sites to Prisma Access with SASE Easy Onboarding.** IPsec from ION circuits to Prisma Access, no CloudBlade. Prisma SD-WAN and Prisma Access must share a tenant service group.
- **Vault the integration service account (Panorama-managed Prisma Access).** SASE Easy Onboarding on Panorama needs Superuser for All Apps and Services: protect its client secret.
- **Limit flows per source (Site Protection Profiles).** Exceeding the threshold raises `FLOW_LIMIT_PER_SOURCE_EXCEEDED`.
:::

### Drift and posture

::: checklist
- **Watch for drift from a central platform: deploy Strata Cloud Manager Incidents (Prisma SD-WAN).** Configuration incidents flag an ION whose interface config was changed locally through the Device Toolkit and no longer matches the controller (release 6.3.1+), plus incomplete security policy rules and policy rule conflicts; notification profiles send them by email, ServiceNow or webhook as they occur. Prisma SD-WAN Support turns on Strata Cloud Manager Incidents for the tenant. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Snapshot each site's config and compare it with your baseline.** `Configuration > Prisma SD-WAN > Branch Sites` (or Data Centers) > site > Download Site Snapshot (YAML); keep in version control and diff at each review. ([Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html))
- **Build every new site from a validated site template (Prisma SD-WAN).** `Configuration > Prisma SD-WAN > Profiles and Templates > Site Templates`: use an existing, tested site as the template. Day-one deployment only; no FIPS mode or CloudBlades; ION 5.6.x+.
:::

## Validate

::: checklist
- **ION logs to your SIEM over TLS syslog.** Default is UDP: choose TLS (port 6514). TLS 1.2 only; self-signed certificates fail; an FQDN must match the certificate SAN. 5.6.1+: use a syslog profile.
- **Export flow records (syslog flow logging or IPFIX).** Flow logging on the syslog server, or an IPFIX profile on branch IONs.
- **Review the audit log for config changes and failed logins.** Records who changed what, and every portal login. Entries expire after two years: export to CSV or your SIEM.
- **Alert on TACACS+ accounting failures.** The ION raises a critical alert when no server in the profile accepts accounting records.
- **Monthly: check the Devices page for end-of-life software.** Links to release guidance.
- **Quarterly: review admins, roles and TACACS+ users.** (E8: restrict administrative privileges)
- **Re-validate the security posture on a schedule (Strata Cloud Manager Incidents).** Confirm no open Configuration incidents (Device, Network and Security Best Practice & Compliance) and a change record for every audit-log change since the last check; set and record a target; track the number of sites with open incidents.
- **After each upgrade window, prove every ION runs the target release.** Device Software Upgrade screen (`ION Devices > Claimed` > Device Options): Current version; none left in Download Complete or Other. Spot-check with `dump software status` on the ION CLI. ([Vulnerability management as a service](validate-vmaas.html))
:::

::: sources
**Sources:** [Prisma SD-WAN Releases and Upgrades](https://docs.paloaltonetworks.com/prisma-sd-wan/administration/get-started-with-prisma-sd-wan/prisma-sd-wan-releases-and-upgrades) · [Features Introduced in February 2026](https://docs.paloaltonetworks.com/content/techdocs/en_US/prisma-sd-wan/release-notes/new-features/prisma-sd-wan-release-information/prisma-sd-wan-features-introduced-in-2026/features-introduced-in-february-2026.html) · [End-of-Life Summary](https://www.paloaltonetworks.com/services/support/end-of-life-announcements/end-of-life-summary) · [Hardware End-of-Life Dates](https://www.paloaltonetworks.com/services/support/end-of-life-announcements/hardware-end-of-life-dates) · [Prisma SD-WAN Administrator Authorization and Authentication](https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-administrator-authorization-and-authentication) · [System Roles](https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-administrator-authorization-and-authentication/role-based-access-control/system-roles) · [TACACS+ Authentication](https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-administrator-authorization-and-authentication/tacacs-authentication) · [Add TACACS+ Profile](https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-administrator-authorization-and-authentication/tacacs-authentication/add-tacacs-profile) · [Audit Logs](https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-administrator-authorization-and-authentication/audit-logs) · [Configure the ION Device at a Branch Site](https://docs.paloaltonetworks.com/content/techdocs/en_US/prisma-sd-wan/administration/prisma-sd-wan-sites-and-devices/configure-the-ion-at-a-branch-site.html) · [Configure Device Access One-Time Password](https://docs.paloaltonetworks.com/content/techdocs/en_US/prisma-sd-wan/administration/prisma-sd-wan-sites-and-devices/set-up-devices/configure-device-access-otp.html) · [Claim the ION Device](https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-sites-and-devices/set-up-devices/claim-the-ion) · [Prisma SD-WAN ZBFW](https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-stacked-security-policies/prisma-sd-wan-security-policies/prisma-sd-wan-zbfw) · [Device Management Policies](https://docs.paloaltonetworks.com/content/techdocs/en_US/prisma-sd-wan/administration/prisma-sd-wan-stacked-policies/configure-device-management-policies.html) · [Configure Ciphers](https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-sites-and-devices/set-up-sites/configure-ciphers) · [Prisma SD-WAN SASE Easy Onboarding](https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-native-integrations) · [Configure a Site Protection Profile](https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-sites-and-devices/set-up-sites/configure-a-site-protection-profile) · [Configure Syslog Server Support](https://docs.paloaltonetworks.com/content/techdocs/en_US/prisma-sd-wan/administration/prisma-sd-wan-sites-and-devices/use-external-services-for-monitoring/syslog-server-support-in-prisma-sd-wan/configure-syslog-server-support.html) · [Configure IPFIX Profiles and Templates](https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-sites-and-devices/use-external-services-for-monitoring/configure-ipfix-profiles) · [Essential Eight maturity model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) (ASD) · [Insights: ION Devices](https://docs.paloaltonetworks.com/strata-cloud-manager/navigation/insights-scm/monitor-prisma-sd-wan-ion-devices) · [Palo Alto Networks Security Advisories](https://security.paloaltonetworks.com/) · [Security advisories RSS feed](https://security.paloaltonetworks.com/rss.xml) · [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) · [Bulk Device Software Upgrade](https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-sites-and-devices/upgrade-ion-device-software/bulk-device-software-upgrade) · [Upgrade ION Devices in HA Configuration](https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-branch-high-availability/upgrade-ion-devices-in-ha-configuration) · [Download a Site Snapshot](https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-sites-and-devices/set-up-sites/sase-bulk-site-configuration-template/download-a-site-snapshot) · [View Status of Device Software Upgrade](https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-sites-and-devices/upgrade-ion-device-software/view-status-of-device-software-upgrade) · [ASD: ISM (December 2026), Guidelines for system management](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management) · [Prisma SD-WAN Incident Event Codes: Configuration](https://docs.paloaltonetworks.com/prisma-sd-wan/incidents-and-alerts/incident-and-alert-event-codes/event-category-configuration) · [Prisma SD-WAN Incidents in Strata Cloud Manager](https://docs.paloaltonetworks.com/prisma-sd-wan/incidents-and-alerts/incidents-and-alerts/migrate-to-unified-incidents) · [Strata Cloud Manager Incidents: Notifications (Prisma SD-WAN)](https://docs.paloaltonetworks.com/prisma-sd-wan/incidents-and-alerts/incidents-and-alerts/migrate-to-unified-incidents/uif-key-differences/uif-notifications) · [Site Configuration Template](https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-sites-and-devices/set-up-sites/sase-bulk-site-configuration-template) · [Create a Site Template](https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-sites-and-devices/set-up-sites/sase-bulk-site-configuration-template/create-a-site-template)
:::
