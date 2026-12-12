# Palo Alto product pages: second verification pass (2026-12-12)

Scope: the 7 `guide/content/products/paloalto-*.md` pages after the terse rewrite. Each control was compared with the pre-rewrite text (`git show 55dc9de:guide/content/{cybersecurity-paloalto,networking-paloalto,cybersecurity-paloalto-cortex}.md`), and spot-checked against live Palo Alto documentation. Front matter and links are unchanged. build.py was not run.

## Changes made (4)

| File | Old → new | Reason | Evidence |
|---|---|---|---|
| paloalto-ngfw.md (Patch, control 1) | "…within 48 hours; **others** within two weeks." → "…within 48 hours; **other flaws on them** within two weeks." | Meaning drift. "others" read as "other firewalls". The original meant other flaws on internet-facing firewalls, which matches the Essential Eight timeframes for internet-facing services. | Original text at 55dc9de; ASD Essential Eight maturity model |
| paloalto-panorama.md (Patch, control 2) | "M-200 and M-600 stop at PAN-OS 11.2, EoL 15 Feb 2029." → "M-200 and M-600 stop at PAN-OS 11.2, supported on them until hardware EoL 15 Feb 2029." | Resolves flagged issue 5. The hardware rule sits in Palo Alto's "PAN-OS & Panorama" EoL table: a Last Supported OS stays in Extended Support until that hardware's EoL date. The compatibility matrix shows M-200 and M-600 top out at 11.2. Without this note, readers could think Panorama on these appliances goes unsupported on 31 Aug 2027. | https://www.paloaltonetworks.com/services/support/end-of-life-announcements/end-of-life-summary · https://docs.paloaltonetworks.com/compatibility-matrix/reference/supported-os-releases-by-model/palo-alto-networks-appliances |
| paloalto-cortex-xdr.md (scope line) | "(Enterprise tier and up)" → "(Enterprise and Premium tiers)" | Resolves review edit 3. The current XSIAM tiers are NG-SIEM, Enterprise and Premium. Enterprise "entitles you to one Cortex XDR agent per endpoint", and Premium combines all Enterprise features. NG-SIEM has no agent, except as an add-on. "Enterprise Plus" is legacy only: existing customers keep its Enterprise features. Naming both tiers is exact and avoids implying a tier above Premium. | https://cortex-docs.paloaltonetworks.com/cortex-xsiam/learn-about-cortex-xsiam/cortex-xsiam-product-licenses |
| paloalto-cortex-xdr.md (Patch, control 5) | "Use Content Staging on a test group and a short production delay; don't disable or delay them." → "Use Content Staging on a test group and a short production delay rather than turning updates off." | Meaning drift. The condensed line contradicted itself: "short production delay" and then "don't delay them". The original advice was to stage and briefly delay rather than turn updates off. | Original text at 55dc9de; https://cortex-docs.paloaltonetworks.com/cortex-xdr/protect-your-endpoints/endpoint-protection/guidelines-for-keeping-cortex-xdr-agents-and-content-updated |

## Flagged issues and review edits: resolution

1. **Best-practice docs at `/best-practices/10-1/` (NGFW, Panorama).** Confirmed, no change. The TechDocs best-practices index still lists 10.1 as the only version of "Administrative Access Best Practices" and "Best Practices for Managing Firewalls with Panorama". No 11.x, 12.x or versionless edition exists. The admin access PDF is dated ©2024. https://docs.paloaltonetworks.com/best-practices
2. **E8 tags on logging controls.** Kept. ASD's Maturity Level Two test plan contains ML2-RA-06 ("privileged access events are centrally logged", under Restrict administrative privileges) and ML2-MF-06 ("successful and unsuccessful multi-factor authentication events are centrally logged", under Multi-factor authentication). The mappings are correct. Whether a bare tag reads well is an editorial call for the SME. cyber.gov.au returned 403 to automated fetch, so this was checked through ASD's published ML2 test plan (cyber.gov.au/sites/default/files/2025-03/Example Essential Eight assessment test plan – Maturity Level Two).
3. **Prisma Access "Default DH is group 2".** Confirmed. The Strata Cloud Manager IKE crypto profile lists "Group 2 (1024 bits—default)" and says "For the strongest security, select the group with the highest number." The remote network page repeats this. https://docs.paloaltonetworks.com/network-security/ipsec-vpn/administration/set-up-site-to-site-vpn/define-cryptographic-profiles/define-ike-crypto-profiles-prisma-access-cloud-management · https://docs.paloaltonetworks.com/prisma-access/administration/prisma-access-remote-networks/connect-a-remote-network-site-to-prisma-access
4. **Cortex XDR "withholding the Cortex User role in Cortex Gateway".** Confirmed. The current "Set up authentication" page says: "To restrict a user to SSO login only, ensure they are not assigned the Cortex User role in the Cortex Gateway." It also says: "You should have at least one user in the Customer Support Portal for backup." 2FA on CSP login is documented as optional ("or 2FA (if set up)"). Note that a 5.x page puts the role in the CSP rather than Cortex Gateway; the current page says Cortex Gateway. https://cortex-docs.paloaltonetworks.com/cortex-xdr/onboard-cortex-xdr/deployment-steps/set-up-authentication
5. **Panorama M-200/M-600 at 11.2.** Fixed (see Changes).
6. **NGFW KEV list / GlobalProtect warning.** Not changed. The wording and months are as fact-checked in the first pass. The rewrite log confirms every dated token survived.
- **Review edit 1: Panorama → firewall link.** Confirmed. `paloalto-ngfw.md` exists, and the sentence matches the original ("the firewall controls for patching, management access and authentication apply to it too").
- **Review edit 2: link text "advisory" (CVE number removed).** Confirmed. The target, CVE-2024-0012, documents the Customer Support Portal list (Products → Assets → All Assets → Remediation Required, tagged PAN-SA-2024-0015). It also says a management profile on GlobalProtect portal or gateway interfaces exposes the management web interface, and that access should be restricted to trusted internal IPs. https://security.paloaltonetworks.com/CVE-2024-0012
- **Review edit 3: "Enterprise tier and up".** Fixed (see Changes).

## End-of-life dates: all confirmed, no change

Source: https://www.paloaltonetworks.com/services/support/end-of-life-announcements/end-of-life-summary and https://www.paloaltonetworks.com/services/support/end-of-life-announcements/hardware-end-of-life-dates
- **PAN-OS:**
  - 10.1 extended support ended 31 Mar 2026; 11.0 EoL 17 Nov 2024.
  - 10.2 extended support ends 31 Mar 2027 (updated 12 May 2026).
  - 11.1 and 11.2 extended support end 31 Aug 2027.
  - 12.1: 28 Aug 2029. 12.2: 30 Jul 2030.
- **Firewall hardware:**
  - Last supported releases, from the compatibility matrix: PA-220/220R 10.2; PA-800 and PA-3200 11.1; PA-5200 11.2.
  - Hardware EoL: PA-220 31 Jan 2028; PA-220R 31 Jan 2030; PA-3200 and PA-5200 31 Aug 2028; PA-800 31 Aug 2029.
- **Panorama/M-Series:** M-500 EoL 28 Feb 2025. M-200 and M-600 EoL 15 Feb 2029, maximum 11.2; replacements M-300 and M-700.
- **GlobalProtect app:**
  - 6.0 and 6.1 EoL 31 Dec 2025. Extended to 31 Dec 2026 for 6.0 in FIPS-CC mode and for 6.1 on iOS, Android and ChromeOS.
  - 6.2 EoL 30 Jun 2027; Linux end-of-engineering 30 Dec 2026.
  - 6.3 (not mentioned on the pages) EoL 30 Jun 2028.
- **ION software:** 5.6 and 6.1 EoL 30 Jun 2026; 6.4 28 Feb 2027; 6.3 31 Aug 2027; 6.5 15 Feb 2028. ION 7000 last supported releases are 6.1 and 6.3.
- **ION hardware:**
  - ION 1000, 2000 and 3000: 6.5 is the last supported release.
  - EoL: ION 7000 1 Feb 2027; ION 1000 and 2000 1 Feb 2029; ION 3000 and 9000 1 Aug 2029.
- **Cortex XDR agent:**
  - 9.1 EoL 22 Nov 2026; 9.2 28 Feb 2027.
  - Supported now: 9.4, 9.3, 9.2, 9.1 CE, 8.7 CE, and 7.9.103 CE (Windows 7 and Server 2008 R2 only).
  - Support periods: 9 months standard, 24 months CE.

## Meaning check (rewrite vs original): confirmed

All 163 controls were compared. Apart from the two drift fixes above, the condensed lines keep the original's meaning:
- Subscriptions in brackets are unchanged.
- Version scopes are unchanged: PAN-OS 12.2.2+ grace period, ION 6.5.1+, ION 5.6.1+.
- Defaults are unchanged: Auto-Upgrade off, Outbound SSH No, Ignore Security Check Failures off, syslog UDP, User Credentials AND Client Certificate.
- Negatives are unchanged: "never by port", "not Superuser", "doesn't replace application control".
- No controls were wrongly merged.

Minor dropped qualifiers, judged harmless:
- NGFW "Minimum Password Complexity … for the local account".
- NGFW "Those releases stay supported on that hardware only until it reaches end of life". The hardware EoL dates are still given.

## Menu paths, settings, commands and defaults: confirmed against live docs

**NGFW**
- Source for the following: Administrative Access Best Practices 10.1 PDF.
  - `Device > Setup > Interfaces > Management`: HTTPS and SSH, Permitted IP Addresses = bastion host and management network.
  - Interface Mgmt: no HTTP or Telnet; never expose management on GlobalProtect interfaces (CVE-2024-0012).
  - Bastion host, with management traffic routed through a data port for Security policy.
  - Replace `admin` with a Dynamic Superuser and delete `admin`.
  - `Device > Admin Roles`.
  - `Device > Setup > Management > Authentication Settings`: Idle Timeout, Failed Attempts, Lockout Time, API Key Lifetime.
  - Commit Description; Administrator Activity Tracking; Dashboard admin login activity indicators.
  - SSL/TLS Service Profile Min Version TLSv1.2; replace the default management certificate with an enterprise CA certificate.
  - Monitoring list: excessive logins, unusual hours and IPs, new accounts, password changes, unscheduled commits.
- Master key (`Device > Master Key and Diagnostics`):
  - Lifetime two years or less, with Time for Reminder.
  - When the key expires, the device reboots to maintenance mode and needs a factory reset.
  - Default grace period 60 days (60–120). After it, commits fail.
  - Commit pending changes first; disable Config Sync on HA pairs.
  - Source: https://docs.paloaltonetworks.com/ngfw/administration/certificate-management/master-key-encryption/configure-master-key/configure-the-master-key-panorama-and-pan-os
- Administrator activity audit logs go to syslog only and are not stored on the firewall: https://docs.paloaltonetworks.com/panorama/administration/configure-administrative-access-to-panorama/configure-tracking-of-administrator-activity
- HA1 encryption (Export HA key, Encryption Enabled): typically used when the peers aren't directly connected. https://docs.paloaltonetworks.com/ngfw/help/10-1/device/device-high-availability/ha-communications
- Admin MFA through SAML or RADIUS; SAML not available for CLI: PAN-OS admin authentication docs (search results; first-pass sources).

**Panorama**
- `Panorama > Scheduled Config Export`: not synchronised between HA peers, so configure it on each peer. https://docs.paloaltonetworks.com/panorama/administration/administer-panorama/manage-panorama-and-firewall-configuration-backups/schedule-export-of-configuration-files
- Secure Communications Settings: Customize Secure Server Communication, SSL/TLS Service Profile, Certificate Profile, Allow Custom Certificate Only. https://docs.paloaltonetworks.com/panorama/administration/configure-authentication-using-custom-certificates/configure-authentication-using-custom-certificates-on-panorama
- Identity federations under Identity & Access (Access Management) > Identity Federations, with DNS TXT domain verification.

**GlobalProtect**
- "Allow Authentication with User Credentials OR Client Certificate": No = both required. The No setting is the default.
- Cookie Lifetime typical values: 24 hours for gateways, 15 days for the portal. CVE-2026-0257 advises a dedicated cookie certificate.
- HIP is checked on connect, then hourly.
- Portal Login Page can be disabled.

**Prisma Access**
- Dataplane upgrades:
  - Email notice for each scheduled upgrade.
  - If you don't pick Phase #1 locations, Prisma Access picks them.
  - 4-hour window from 10:00 pm compute-region time.
  - July, November and December: urgent upgrades only.
  - CVE/PSIRT fixes: aim of 48 hours' notice.
  - Exceptions through your account representative.
  - Panorama-managed: upgrade the plugin after the dataplane upgrade.
- Roles:
  - Superuser only for unrestricted access.
  - Predefined roles: Network Administrator, Security Administrator, Auditor, View Only Administrator.
  - Permissions are additive (union).
  - Roles are optional for service accounts.
  - `Identity & Access > Access Management > Roles`.
- Pushes:
  - Override Security Check Block Action permission; Ignore Security Check Failures unchecked by default.
  - Push Status; revert to the last running configuration.
- Config Version Snapshots (`Configuration > Operations > Config Version Snapshots`):
  - Edited By and Pushed By.
  - Up to 6 months or 200 snapshots.
  - Named snapshots; load into candidate; restore in the original scope.
- Mobile users:
  - `… GlobalProtect > Infrastructure > User Authentication`; Cloud Identity Engine marked "Recommended".
  - HIP objects: disk encryption, anti-malware, patch management, firewall.
- Strata Logging Service forwarding:
  - Targets: Sentinel, RFC 5425 syslog, HTTPS (Splunk HEC, Chronicle).
  - TLS 1.2; the receiver must present its full certificate chain.

**Prisma SD-WAN**
- Upgrades: ION upgrades are never automatic; urgent fixes aim for 48 hours' notice; SASE status page; ION Software Release Guidelines.
- `Configuration > Prisma SD-WAN > Profiles and Templates > AAA`:
  - Up to four servers.
  - Roles super, readonly, monitor.
  - A critical alert is raised when no server accepts accounting records.
- Device Toolkit: Enable Outbound SSH defaults to No; Inactive Interval, Retry Login Count, Account Disabled Interval.
- OTP: generated by a Super user; `Configuration > Prisma SD-WAN > System > Device Offline Access`.
- System roles: Superuser and Multitenant Superuser "only … unrestricted access"; View-only User.
- Zone-based firewall: the Default rule denies inter-zone traffic; unsolicited inbound to a public WAN port is dropped; three to four zones.
- Device management policies: internet ports block Ping, SNMP and SSH by default; LAN and private WAN ports allow them.
- Ciphers: GCM needs 6.5.1+ on both ends; all four ciphers on for new sites; Branch Site Details > Configure Ciphers.
- SASE Easy Onboarding: no CloudBlade; same TSG; Panorama needs a superuser service account for all apps and services.
- Syslog:
  - UDP by default; TLS on port 6514.
  - TLS 1.2 only; self-signed certificates fail; an FQDN must match the SAN.
  - Syslog profile from 5.6.1; Enable Flow Logging.
- Audit logs: config changes and logins; expire after two years; CSV export.
- Devices page flags end-of-life software (February 2026 features).

**Cortex XDR/XSIAM**
- Agent and content updates:
  - Auto-Upgrade disabled by default; scope option "One release before the latest one"; delay 7–45 days.
  - Phased rollout: control group, then 10%, 40%, 80%, then the rest.
  - Auto-upgrade not supported on non-persistent VDI.
  - Content released weekly; minor content updates; Content Staging.
- Critical Environment: 24 months' support, full content coverage. `Settings > Configurations > General > Agent Configurations`.
- Uninstall password:
  - Default `Password1`, 15–64 characters.
  - Can be overridden per Agent Settings profile.
  - Protects against Cytool tampering.
- Tampering protection:
  - Windows: Service, Process, Pipe, File, Registry.
  - Linux: each protection type is set separately.
  - The malware profile must be set to Block, with both profiles assigned to the same endpoints.
- Profile module names:
  - Malware: Global Behavioral Threat Protection Rules, Ransomware, Credential Gathering, Anti Webshell, Anti Tampering. Profiles are flagged Risky when weaker than recommended.
  - Exploit: Browser, Logical, Known Vulnerable Processes, Operating System, Additional Processes (test before Block).
  - Restrictions: Removable Media Files, Optical Drive Files, Network Location Files.
- Disable Injection and Prevention rules: maximum 48 hours.
- Admin access:
  - SSO path `Settings > Configurations > Access Management > Authentication Settings`; Force Authentication; minimal read-only Default Role.
  - Security Settings: Approved IP Ranges, User Login Expiration 1–24 h, Deactivate Inactive User, Same-Site Cookie Policy Strict (recommended).
  - SBAC: endpoint, asset, and case/issue scopes for users, groups and API keys; `… General > Server Settings`; keep some full-access users.
  - Automation rules are "executed using the full system scope"; Owners can Share objects they created (`… Access Management > Objects`).
  - API keys: Advanced level uses nonce and timestamp; Enable Expiration Date; Credentials = None returns 403 (CLI Role).
- Monitoring:
  - Analytics: `Settings > Configurations > Cortex XDR - Analytics`; baseline up to 3 hours; Cloud Identity Engine required.
  - NGFW ingestion: `Settings > Data Sources & Integrations`; Data Collection add-on; migrate devices before the Strata Logging Service licence ends.
  - `Settings > Health Issues`; `metrics_view`, 20-minute example.
  - Management Audit Logs: 365 days; forward by email, syslog or Slack.
  - Retention: 31 days ingested, 186 days cases and issues, 365 days audit.

**Cortex Cloud**
- Notifications: `Settings > Configurations > General > Notifications > Add Forwarding Configuration`. Issue targets: Splunk, S3, SQS, Security Hub, webhook, syslog. Audit logs to email or syslog.
- Licensing: 90-day average usage; `Settings > Cortex License`.
- Prisma Cloud upgrade: link tenants, copy configurations, migrate CLI workflows, at your own pace.
- Admin access:
  - SAML group mapping; MFA in the IdP.
  - Assign scopes before turning SBAC on.
  - IP ranges and 1–24 h session expiry.
- API keys: `Settings > Configurations > Integrations > API Keys` (same platform page as XSIAM).

## Unresolved / for SME

- **Cortex Cloud migration detail.** The top-level "Upgrade from Prisma Cloud to Cortex Cloud" page doesn't name these details, so this pass didn't re-confirm them:
  - the configuration types copied (global, CSPM, CWP, application security);
  - "parallel tenants";
  - custom rules converted to XQL;
  - the legacy "XDR Automation" menu.
  They were verified in the first pass and are kept.
- **Cortex Cloud predefined roles.** Developer, AppSec Admin and CLI Read Only Role are not on the "Access control and authentication" summary page. They were verified in the first pass and are kept.
- **Cortex XDR "Schedule the tenant upgrade to Cortex XDR 6.x".** The upgrade mechanics are confirmed (upgrade now or schedule, Notification Center, tenant unavailable during the upgrade). No 6.x-specific page was found, so the 6.x version label is carried over from the first pass.
- **E8 tags on logging controls.** Technically correct (see issue 2). Whether to keep them is an editorial choice.
- **Pending recheck from memory:** CVE-2026-0342/0343 hotfixes marked "due 16 Dec" on the current-threats page (outside these 7 files).

## Removed as unverifiable

None.
