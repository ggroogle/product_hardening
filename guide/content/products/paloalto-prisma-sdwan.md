---
title: Prisma SD-WAN
vendor: paloalto
practice: networking
order: 6
---

Prisma SD-WAN (formerly CloudGenix) in Strata Cloud Manager: branch and data centre ION devices, the controller tenant and the Prisma Access connection. Palo Alto Networks updates the controller, with advance notice; you upgrade the IONs.

::: warning
**ION releases 5.6 and 6.1 are past end of life (30 Jun 2026); ION 7000 hardware reaches end of life 1 Feb 2027.** No more fixes. Replace the ION 7000 rather than upgrade it.
:::

## Patch

::: checklist
- **Upgrade ION software yourself.** Never automatic. Follow the ION Software Release Guidelines on Live Community. (E8: patch operating systems)
- **Move every ION off end-of-life releases.** 5.6 and 6.1 ended 30 Jun 2026; 6.4 ends 28 Feb 2027, 6.3 on 31 Aug 2027, 6.5 on 15 Feb 2028. The Devices page has flagged end-of-life software since Feb 2026.
- **Replace ION 7000 devices before 1 Feb 2027.** Hardware EoL. Last supported releases: 6.1 (already EoL) and 6.3.
- **Plan replacement of ION 1000, 2000, 3000 and 9000.** ION 1000, 2000 and 3000 max release 6.5. EoL: ION 1000 and 2000 on 1 Feb 2029; ION 3000 and 9000 on 1 Aug 2029.
- **Apply urgent fixes quickly.** Urgent controller upgrades can carry zero-day fixes, with an aim of 48 hours' notice, sometimes less. Subscribe to the Palo Alto Networks SASE status page. ION fixed releases: [Current threats](current-threats-paloalto.html#networking).
:::

## Admin access

::: checklist
- **Admin SSO with MFA (Common Services).** Same SAML federation and MFA as Prisma Access. (E8: multi-factor authentication)
- **Superuser and Multitenant Superuser for a named few.** Only where full access is required. Others: Network Administrator, Security Administrator or View-only User. (E8: restrict administrative privileges)
- **ION CLI logins via TACACS+ (Prisma SD-WAN AAA profile).** `Configuration > Prisma SD-WAN > Profiles and Templates > AAA`, up to four servers, attached to each device. TACACS+ returns the super, readonly or monitor role.
- **Device session access only where needed (Device Toolkit).** Enable Device Session Access per device. Enable Outbound SSH: keep default No. Set Inactive Interval, Retry Login Count, Account Disabled Interval.
- **Limit offline recovery with one-time passwords (Device Access One-Time Password).** Generated from the web UI by a Super user. Max attempts and expiry: `Configuration > Prisma SD-WAN > System > Device Offline Access`.
- **Physically secure every ION in locked rooms or racks.** The default console login for unclaimed devices is in public documentation.
:::

## Hardening

::: checklist
- **Claim only the IONs you expect.** Match the serial in `Configuration > Prisma SD-WAN > ION Devices > Unclaimed`. Claiming authenticates the device and loads your customer-specific certificates.
- **Zone-based firewall at every site.** Default rule denies inter-zone traffic; unsolicited inbound to a public WAN port is always dropped. Typical zones: guest, corporate LAN, internet underlay, corporate WAN.
- **Restrict management services on every interface (device management policies).** Internet ports block Ping, SNMP and SSH by default; LAN and private WAN ports allow them. Limit to management networks.
- **AES-256-GCM on Secure Fabric tunnels.** Needs 6.5.1+ on both IONs. New sites enable all four ciphers and the controller picks the strongest common one. Existing sites: Branch Site Details > Configure Ciphers, enable GCM.
- **Connect sites to Prisma Access with SASE Easy Onboarding.** IPsec from ION circuits to Prisma Access, no CloudBlade. Prisma SD-WAN and Prisma Access must share a tenant service group.
- **Vault the integration service account (Panorama-managed Prisma Access).** SASE Easy Onboarding on Panorama needs Superuser for All Apps and Services: protect its client secret.
- **Limit flows per source (Site Protection Profiles).** Exceeding the threshold raises `FLOW_LIMIT_PER_SOURCE_EXCEEDED`.
:::

## Monitoring

::: checklist
- **ION logs to your SIEM over TLS syslog.** Default is UDP: choose TLS (port 6514). TLS 1.2 only; self-signed certificates fail; an FQDN must match the certificate SAN. 5.6.1+: use a syslog profile.
- **Export flow records (syslog flow logging or IPFIX).** Flow logging on the syslog server, or an IPFIX profile on branch IONs.
- **Review the audit log for config changes and failed logins.** Records who changed what, and every portal login. Entries expire after two years: export to CSV or your SIEM.
- **Alert on TACACS+ accounting failures.** The ION raises a critical alert when no server in the profile accepts accounting records.
- **Monthly: check the Devices page for end-of-life software.** Links to release guidance.
- **Quarterly: review admins, roles and TACACS+ users.** (E8: restrict administrative privileges)
:::

::: sources
**Sources:** [Prisma SD-WAN Releases and Upgrades](https://docs.paloaltonetworks.com/prisma-sd-wan/administration/get-started-with-prisma-sd-wan/prisma-sd-wan-releases-and-upgrades) · [Features Introduced in February 2026](https://docs.paloaltonetworks.com/content/techdocs/en_US/prisma-sd-wan/release-notes/new-features/prisma-sd-wan-release-information/prisma-sd-wan-features-introduced-in-2026/features-introduced-in-february-2026.html) · [End-of-Life Summary](https://www.paloaltonetworks.com/services/support/end-of-life-announcements/end-of-life-summary) · [Hardware End-of-Life Dates](https://www.paloaltonetworks.com/services/support/end-of-life-announcements/hardware-end-of-life-dates) · [Prisma SD-WAN Administrator Authorization and Authentication](https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-administrator-authorization-and-authentication) · [System Roles](https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-administrator-authorization-and-authentication/role-based-access-control/system-roles) · [TACACS+ Authentication](https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-administrator-authorization-and-authentication/tacacs-authentication) · [Add TACACS+ Profile](https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-administrator-authorization-and-authentication/tacacs-authentication/add-tacacs-profile) · [Audit Logs](https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-administrator-authorization-and-authentication/audit-logs) · [Configure the ION Device at a Branch Site](https://docs.paloaltonetworks.com/content/techdocs/en_US/prisma-sd-wan/administration/prisma-sd-wan-sites-and-devices/configure-the-ion-at-a-branch-site.html) · [Configure Device Access One-Time Password](https://docs.paloaltonetworks.com/content/techdocs/en_US/prisma-sd-wan/administration/prisma-sd-wan-sites-and-devices/set-up-devices/configure-device-access-otp.html) · [Claim the ION Device](https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-sites-and-devices/set-up-devices/claim-the-ion) · [Prisma SD-WAN ZBFW](https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-stacked-security-policies/prisma-sd-wan-security-policies/prisma-sd-wan-zbfw) · [Device Management Policies](https://docs.paloaltonetworks.com/content/techdocs/en_US/prisma-sd-wan/administration/prisma-sd-wan-stacked-policies/configure-device-management-policies.html) · [Configure Ciphers](https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-sites-and-devices/set-up-sites/configure-ciphers) · [Prisma SD-WAN SASE Easy Onboarding](https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-native-integrations) · [Configure a Site Protection Profile](https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-sites-and-devices/set-up-sites/configure-a-site-protection-profile) · [Configure Syslog Server Support](https://docs.paloaltonetworks.com/content/techdocs/en_US/prisma-sd-wan/administration/prisma-sd-wan-sites-and-devices/use-external-services-for-monitoring/syslog-server-support-in-prisma-sd-wan/configure-syslog-server-support.html) · [Configure IPFIX Profiles and Templates](https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-sites-and-devices/use-external-services-for-monitoring/configure-ipfix-profiles) · [Essential Eight maturity model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) (ASD)
:::
