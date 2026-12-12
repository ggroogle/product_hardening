# Verification: networking-paloalto.md (Prisma Access, Prisma SD-WAN)

Checked 2026-12-12 against live Palo Alto Networks TechDocs, the Palo Alto EoL pages and cyber.gov.au.

## Changes

1. **Dataplane upgrade preferences (Prisma Access, Keep current)**
   - Old: "Set your dataplane upgrade preferences for every scheduled upgrade (Prisma Access app).** An email arrives about 21 days before phase 1."
   - New: "... (Strata Cloud Manager).** Strata Cloud Manager emails you about each scheduled upgrade."
   - Reason: the current page says you set upgrade preferences in Strata Cloud Manager and that it sends the emails. The 21-day figure is not on the cited page or the current "Get Upgrade Alerts and Updates" pages; it appears only in older 3.x docs.
   - Evidence: https://docs.paloaltonetworks.com/prisma-access/administration/prisma-access-releases-and-upgrades/upgrade-your-prisma-access-dataplane ; https://docs.paloaltonetworks.com/prisma-access/administration/prisma-access-releases-and-upgrades/use-the-prisma-access-app-to-get-upgrade-alerts-and-updates

2. **Service accounts (Prisma Access, Lock down administration)**
   - Old: "Service accounts don't need a role by default"
   - New: "Roles are optional for service accounts"
   - Reason: matches the source wording ("roles are optional for service accounts"). The old wording suggested a default that the source doesn't describe.
   - Evidence: https://docs.paloaltonetworks.com/common-services/identity-and-access-access-management/manage-identity-and-access/about-roles-and-permissions

3. **Prisma Agent migration (Prisma Access, Harden)**
   - Old: "Rebuild your split-tunnel exclusions as forwarding profiles, and copy only the exclusions you have today."
   - New: "Rebuild your split-tunnel exclusions as forwarding profiles, matching the exclusions you have today."
   - Reason: the source says to create forwarding and destination profiles that match your current exclusions. "Copy only" is not in the source.
   - Evidence: https://docs.paloaltonetworks.com/prisma-agent/administration/migrate-gp-to-paa

4. **Explicit proxy PAC file (Prisma Access, Harden)**
   - Old: "bypass only the SAML, Cloud Identity Engine and Authentication Cache Service URLs"
   - New: "bypass all SAML, Cloud Identity Engine and Authentication Cache Service URLs"
   - Reason: the source says "bypass all SAML, CIE, and ACS URLs". It doesn't say to bypass only those.
   - Evidence: https://docs.paloaltonetworks.com/prisma-access/administration/prisma-access-mobile-users/mobile-users-explicit-proxy/explicit-proxy-best-practices

5. **Named snapshot rollback (Prisma Access, Monitor)**
   - Old: "Load it to roll back"
   - New: "Load it into the candidate configuration and push it to roll back"
   - Reason: Load copies a version into the candidate configuration, which you then have to push. Restore changes the running configuration directly.
   - Evidence: https://docs.paloaltonetworks.com/strata-cloud-manager/navigation/configuration-scm/operations/config-snapshot

6. **Urgent SD-WAN controller upgrades (Prisma SD-WAN, Patch and lifecycle)**
   - Old: "with as little as 48 hours' notice"
   - New: ", and Palo Alto Networks aims to give 48 hours' notice, sometimes less"
   - Reason: the source says Palo Alto Networks aims for 48 hours but notice can be shorter, so 48 hours is not a minimum.
   - Evidence: https://docs.paloaltonetworks.com/prisma-sd-wan/administration/get-started-with-prisma-sd-wan/prisma-sd-wan-releases-and-upgrades

7. **Device Access OTP (Prisma SD-WAN, Lock down administration)**
   - Old: "Only a Super user can generate one."
   - New: "You generate one from the web interface as a Super user."
   - Reason: the source says to log in as a Super user to generate the password. It doesn't say other roles can't.
   - Evidence: https://docs.paloaltonetworks.com/content/techdocs/en_US/prisma-sd-wan/administration/prisma-sd-wan-sites-and-devices/set-up-devices/configure-device-access-otp.html

8. **Physical security (Prisma SD-WAN, Lock down administration)**
   - Old: "publishes the default console login in its documentation"
   - New: "publishes the default console login for unclaimed devices in its documentation"
   - Reason: the documented default credentials apply to unclaimed devices. Claimed devices use the device toolkit credentials.
   - Evidence: Prisma SD-WAN virtual ION serial console pages and ION CLI reference on docs.paloaltonetworks.com (e.g. https://docs.paloaltonetworks.com/prisma/prisma-sd-wan/deployment-and-integrations/prisma-sd-wan-virtual-ion-azure-deployment/deploy-prisma-sd-wan-to-azure/use-azure-serial-console-to-access-virtual-ion)

9. **Flow logging (Prisma SD-WAN, Monitor)**
   - Old: "Turn on flow logging on the syslog server or profile"
   - New: "Turn on flow logging on the syslog server"
   - Reason: "Enable Flow Logging" is on the Add Syslog Server screen. The page doesn't show it on the syslog profile.
   - Evidence: https://docs.paloaltonetworks.com/content/techdocs/en_US/prisma-sd-wan/administration/prisma-sd-wan-sites-and-devices/use-external-services-for-monitoring/syslog-server-support-in-prisma-sd-wan/configure-syslog-server-support.html

10. **Sources lines: four verified links added.** Each one supports a claim that no cited page covered.
    - Prisma Access: [System Settings: Scope Management](https://docs.paloaltonetworks.com/strata-cloud-manager/navigation/system-settings/system-settings-scope-management) supports the scope-management bullet.
    - Prisma Access: [Configuration: Push Status](https://docs.paloaltonetworks.com/strata-cloud-manager/getting-started/operations/push-status) supports "shows the result and the admin who started the push". Push Config doesn't say that.
    - Prisma SD-WAN: [Add TACACS+ Profile](https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-administrator-authorization-and-authentication/tacacs-authentication/add-tacacs-profile) supports the AAA menu path, device attachment and the super/readonly/monitor roles. The parent TACACS+ page has none of these.
    - Prisma SD-WAN: [Configure a Site Protection Profile](https://docs.paloaltonetworks.com/prisma-sd-wan/administration/prisma-sd-wan-sites-and-devices/set-up-sites/configure-a-site-protection-profile) supports the FLOW_LIMIT_PER_SOURCE_EXCEEDED bullet.

## Flagged items checked first

- **Scope management:** confirmed on a full page read. Scopes restrict access to "specific folders, firewalls, Prisma Access deployments, and snippet configurations". They are set under System Settings > Scope Management and created by Superuser, Multitenant Superuser, IAM Administrator, Multitenant IAM Administrator or Business Administrator.
- **TACACS+ AAA menu path:** confirmed on a full read of Add TACACS+ Profile. The path is Configuration > Prisma SD-WAN > Profiles and Templates > AAA, with up to four servers. The profile is attached per device under Insights > Prisma SASE > ION Devices > AAA. The server sends a role of super, readonly or monitor, and readonly is the default.
- **Prisma Agent naming:** the Prisma Agent docs landing page and the migration page use "Prisma Agent". The navigation and some 2026 release notes still say "Prisma Access Agent". The chapter's "Prisma Agent (also documented as the Prisma Access Agent)" is accurate and left as is. The agent requires Cloud Identity Engine for SAML 2.0, which is confirmed.

## Claims confirmed (unchanged)

- Shared responsibility: Palo Alto Networks manages the infrastructure, PAN-OS updates, availability and Strata Logging Service delivery. The customer manages onboarding and authentication, MDM, policy, log analysis and connectivity. On Panorama-managed deployments the customer keeps Panorama on a supported version, upgrades the Cloud Services plugin and backs up the Panorama configuration (Prisma Access Infrastructure Management).
- If you don't choose a location, Prisma Access chooses one. Windows are 4 hours from 10:00 pm in the compute region's time zone. July, November and December allow urgent upgrades only. For CVE/PSIRT fixes Palo Alto Networks aims for 48 hours' notice, sometimes less. Exceptions go through your account representative. The Cloud Services plugin is upgraded after the dataplane upgrade (Dataplane Upgrades page).
- GlobalProtect EoL: 6.0 and 6.1 ended 31 Dec 2025. The 6.0 FIPS-CC and 6.1 iOS/Android/ChromeOS extensions end 31 Dec 2026. 6.2 reaches EoL on 30 Jun 2027, and its Linux end of engineering is 30 Dec 2026 (EoL Summary).
- Prisma Access hosts several GlobalProtect app versions and you select the active one (Set Up GlobalProtect Mobile Users).
- Identity federation: verify the domain with a DNS TXT record, then add it under Common Services > Identity & Access > Access Management > Identity Federations (Entra ID integration page). The MFA advice is the guide's own, not the vendor's.
- Assign Superuser "only to users or service accounts that require unrestricted access". The predefined roles are Network Administrator, Security Administrator, Auditor and View Only Administrator. Roles work as a union with All Apps & Services. Roles are under Identity & Access > Access Management > Roles.
- Override Security Check Block Action permission and Ignore Security Check Failures (unchecked by default) confirmed. A failed block check stops the push. You can revert to the last running configuration (Push Config).
- Cloud Identity Engine is recommended for GlobalProtect mobile users. The path is GlobalProtect > Infrastructure > User Authentication. Successful logins can be checked in Activity > Log Viewer.
- HIP objects have tabs for Disk Encryption, Anti-Malware, Patch Management and Firewall. HIP profiles are under Configuration > NGFW and Prisma Access > Objects > HIP.
- Prisma Agent migration: install in active mode, verify, then uninstall GlobalProtect.
- Explicit proxy: restrict source IPs with address objects, address groups or EDLs. Configure at least one decryption policy and one decryption certificate.
- IKE/IPsec: recommended settings depend on Branch Device Type, and IKEv2 Only Mode exists. "For the strongest security, select the group with the highest number". The default is Group 2. Tunnel monitoring and a secondary tunnel are available.
- Prisma Access enforces best-practice rules by default (malicious URL blocking, malicious file blocking, threat protection). In SCM, profiles apply only through a security profile group.
- ZTNA Connector: deny by default, connectors in the app subnet, separate connector groups, and service connections for dynamic-port apps such as active FTP and VoIP. A Base (ZTNA or Enterprise) licence includes 10 connectors, and Private App Access allows up to 200.
- Licences: Strata Logging Service and Cloud Identity Engine are available for all licence types. AURL, AWF and ADNS are listed as security services. ATP, Enterprise DLP, SaaS Security Inline and Prisma SD-WAN are add-ons. Advanced DNS Security is enabled only on request. Enterprise DLP is also in the CASB bundle and NG-CASB-X. ATP's exfiltration shield covers DNS and HTTP headers.
- Advanced DNS Security needs Threat Prevention or Advanced Threat Prevention. The legacy DNS Security licence is end of sale. It detects DNS hijacking.
- Strata Logging Service forwarding: Sentinel, RFC 5425 syslog and HTTPS (Splunk HEC, Chronicle), using TLS 1.2. The receiver must send its full certificate chain. Requires SCM Pro or Strata Logging Service.
- Config Version Snapshots: under Configuration > Operations, show Edited By and Pushed By, allow comparing two versions, keep 6 months or 200 snapshots, support named saves, and restore within the original scope.
- Prisma SD-WAN: Palo Alto Networks updates the controller. ION upgrades are the customer's and are never automatic. Follow the ION Software Release Guidelines on Live Community. Subscribe to the SASE status page.
- ION software EoL: 5.6 and 6.1 on 30 Jun 2026, 6.4 on 28 Feb 2027, 6.3 on 31 Aug 2027, 6.5 on 15 Feb 2028. ION 7000's last supported releases are 6.1 and 6.3. 6.5 is the last release for ION 1000/2000/3000 (EoL Summary).
- ION hardware EoL: 7000 on 1 Feb 2027, 1000 and 2000 on 1 Feb 2029, 3000 and 9000 on 1 Aug 2029 (Hardware EoL Dates).
- Since February 2026 the Devices page flags ION devices on end-of-life software and links to release guidance.
- SD-WAN system roles: Multitenant Superuser, Superuser, IAM Administrator, Network Administrator, Security Administrator and View-only User, with "assign only to..." guidance for both superuser roles. Strata Cloud Manager identity is managed through Common Services.
- TACACS+: a critical alert is raised when no server accepts accounting records.
- Device Toolkit: Enable Device Session Access, Enable Outbound SSH (default No), Inactive Interval, Retry Login Count and Account Disabled Interval.
- The OTP max-attempts and expiry settings are under Configuration > Prisma SD-WAN > System > Device Offline Access.
- Claiming: done from Configuration > Prisma SD-WAN > ION Devices > Unclaimed, after which customer-specific certificates are downloaded.
- ZBFW: the default rule denies all zone-to-zone traffic. Unsolicited inbound traffic to a public WAN port is dropped regardless of policy. Three to four zones, with the examples given.
- Device management policy: internet ports block Ping, SNMP and SSH, and LAN and private WAN ports allow them.
- Ciphers: four AES ciphers, all enabled on new sites. GCM needs 6.5.1 or later on both ends. The strongest common cipher is chosen. The setting is at Branch Site Details > Configure Ciphers.
- SASE Easy Onboarding: IPsec without a CloudBlade, both services in the same TSG. Panorama-managed deployments need a service account with Superuser for All Apps and Services.
- Syslog: UDP default, TLS port 6514, TLS 1.2 only, self-signed certificates fail, the FQDN must match the SAN, and syslog profiles are available from 5.6.1.
- IPFIX profiles can be attached only to branch ION devices.
- Audit logs record configuration changes and successful and failed portal logins, expire after two years, and export to CSV.
- Essential Eight mappings (MFA, restrict admin privileges, patch applications for the GlobalProtect app, patch operating systems for ION software) are reasonable. The cyber.gov.au URL still resolves (redirects to /publication/essential-eight-maturity-model).
- All cited source URLs resolve to pages matching their titles.
