---
title: "Current threats: Palo Alto Networks"
short: Palo Alto threats
order: 4
eyebrow: As at 12 December 2026
description: The Palo Alto Networks vulnerabilities being exploited now, the critical and high advisories to act on, the releases that fix them, and end-of-life dates for PAN-OS, hardware, GlobalProtect, Cortex XDR agents and Prisma SD-WAN.
---

The Palo Alto Networks checklists in this guide tell you to "upgrade to the fixed release in the latest Palo Alto Networks advisory". This page is where those releases are listed. It covers every Palo Alto Networks vulnerability in the CISA [Known Exploited Vulnerabilities (KEV) catalogue](https://www.cisa.gov/known-exploited-vulnerabilities-catalog), the main other critical and high advisories from the past 12 months, Palo Alto's guidance on internet-exposed management interfaces, and products that have reached or are nearing end of life.

For Australian organisations, the Essential Eight sets the timeframe. At every maturity level, patches or other vendor mitigations for internet-facing network devices are to be applied within 48 hours of release when the vendor rates a vulnerability critical or a working exploit exists. Every flaw in the KEV tables below has a working exploit.

::: note
**This page is dated.** It reflects advisories published up to 12 December 2026 and is reviewed each quarter. Palo Alto often adds hotfixes to an advisory after it's published, so always confirm the fixed release in the linked advisory before you upgrade. To hear about new advisories as they're published, subscribe to the [Palo Alto Networks Security Advisories](https://security.paloaltonetworks.com/) RSS feed.
:::

## Cybersecurity {#cybersecurity}

This section covers PAN-OS on PA-Series and VM-Series firewalls, the management web interface, Panorama, GlobalProtect, Expedition, Cortex XDR agents, Cortex XSIAM and Cortex Cloud.

::: warning
**PAN-OS is under sustained attack.** Four PAN-OS flaws were added to the KEV catalogue in 2026, the latest on 10 December 2026. Two PHP flaws were also exploited against internet-facing PAN-OS management interfaces in October 2026. Most of the 2026 attacks needed the management interface, GlobalProtect or the User-ID Authentication Portal to be reachable from untrusted networks.
:::

### Exploited in 2026

#### CVE-2026-0342: SAML signature validation (added to KEV 10 December 2026)

- **Rating:** High (CVSS 4.0 score 8.3), published 9 December 2026. Palo Alto has seen exploit attempts against unpatched devices without mitigations applied.
- **Impact:** An unauthenticated attacker can send a crafted SAML response that reboots the firewall or Panorama, or makes it send requests to internal services. Repeated attempts put the device into maintenance mode.
- **Affected:** Any PAN-OS firewall or Panorama with a SAML authentication profile in use on any of these: GlobalProtect portal (including Clientless VPN), GlobalProtect gateway, firewall or Panorama administrator login, User-ID Authentication Portal (Captive Portal), or an Authentication policy rule. Prisma Access is also affected. Cloud NGFW isn't.
- **Fixed in:** 12.2.4-h5, 12.1.11-h1, 11.2.16-h4, 11.1.16-h8 and 10.2.18-h16, plus hotfixes for other maintenance releases (see [the table of fixed releases](#panos-fixed-releases)).
- **If you can't patch yet:** Move each service listed above to a non-SAML authentication profile. With a Threat Prevention subscription, enable Threat IDs 510056, 510059 and 510060 (Applications and Threats content 9183-10399 or later). They need SSL decryption only for SAML traffic to the management interface, and they don't protect the User-ID Authentication Portal.
- **Advisory:** [CVE-2026-0342](https://security.paloaltonetworks.com/CVE-2026-0342)

Palo Alto published a second advisory the same day, [CVE-2026-0343](https://security.paloaltonetworks.com/CVE-2026-0343): an authenticated administrator can run code as root (High, CVSS 8.6). It isn't known to be exploited, and it has the same fixed releases.

#### PHP2Shell: CVE-2026-109618 and CVE-2026-109619 in the management interface (added to KEV 26 October 2026)

- **Rating:** Critical (Palo Alto CVSS 4.0 score 9.2), published 21 October 2026. CISA lists these under the PHP Group, not Palo Alto Networks, so they don't appear in a KEV search for Palo Alto.
- **Impact:** Two remote code execution flaws in PHP. Palo Alto reports active exploitation of PAN-OS management interfaces exposed to the internet. Unit 42 says about 0.02% of Palo Alto's installed base had an internet-facing management interface and was affected, and that those customers were contacted individually.
- **Affected:** PAN-OS 10.2, 11.1, 11.2, 12.1 and 12.2 on firewalls and Panorama. Palo Alto lists Prisma Access, GlobalProtect app, Cortex XDR, Cortex Cloud, Prisma SD-WAN and Strata Cloud Manager as not affected.
- **Fixed in:** 12.2.4-h1, 12.1.10-h3, 11.2.16-h1, 11.1.16-h4 and 10.2.18-h13, plus hotfixes for other maintenance releases.
- **Advisory:** [Impact of Critical Vulnerabilities in PHP on Palo Alto Networks Products](https://security.paloaltonetworks.com/CVE-2026-109618) · [Unit 42 threat brief](https://unit42.paloaltonetworks.com/cve-2026-109618-cve-2026-109619/)

#### CVE-2026-0322: authenticated code execution in the management interface (added to KEV 14 October 2026)

- **Rating:** High (CVSS 4.0 score 8.6), published 14 October 2026. Palo Alto has seen very limited exploitation targeting the management interface.
- **Impact:** An authenticated attacker with network access to the management interface can run code as root. It affects PA-Series and VM-Series firewalls and Panorama (virtual and M-Series). No special configuration is needed.
- **Fixed in:** 12.2.4, 12.1.10-h2, 11.2.16, 11.1.16-h3 and 10.2.18-h12, plus hotfixes for other maintenance releases.
- **Workarounds:** None. Threat IDs 510046 and 510047 give limited coverage, and only if management traffic is routed through a dataplane interface and decrypted.
- **Advisory:** [CVE-2026-0322](https://security.paloaltonetworks.com/CVE-2026-0322)

#### CVE-2026-0257: GlobalProtect authentication bypass (added to KEV 29 May 2026)

- **Rating:** High (CVSS 4.0 score 7.8), published 13 May 2026. Palo Alto has seen limited exploit attempts. CISA marks it as known to be used in ransomware campaigns.
- **Impact:** An attacker can bypass authentication and establish an unauthorised VPN connection.
- **Affected:** GlobalProtect portals and gateways with authentication override cookies enabled (**Generate cookie for authentication override** or **Accept cookie for authentication override**) and a specific certificate configuration. Prisma Access 10.2 and 11.2 are also affected. Panorama and Cloud NGFW aren't.
- **Fixed in:** 12.1.7, 11.2.12, 11.1.15 and 10.2.18-h6, plus hotfixes for other maintenance releases. Prisma Access is fixed in 10.2.10-h36 and 11.2.7-h13. After the upgrade, GlobalProtect users must authenticate again once.
- **Workarounds:** Use a dedicated certificate for authentication override cookies that isn't shared with the portal, gateway or any other feature, or turn off authentication override.
- **Advisory:** [CVE-2026-0257](https://security.paloaltonetworks.com/CVE-2026-0257)

#### CVE-2026-0300: User-ID Authentication Portal zero-day (added to KEV 6 May 2026)

- **Rating:** Critical (CVSS 4.0 score 9.3), published 6 May 2026 (Australian time). Fixes followed from 13 May.
- **Impact:** An unauthenticated attacker can run code as root on PA-Series and VM-Series firewalls by sending crafted packets to the User-ID Authentication Portal (Captive Portal). Prisma Access, Cloud NGFW and Panorama aren't affected.
- **Affected:** Firewalls with the Authentication Portal enabled and an interface management profile with **Response Pages** enabled on a Layer 3 interface in a zone that untrusted or internet traffic can reach.
- **Campaign:** Unit 42 tracks the activity as CL-STA-1132, a likely state-sponsored cluster. Unsuccessful attempts began on 9 April 2026, and code execution followed about a week later. On compromised firewalls, the attackers cleared crash logs, used the firewall's service account to enumerate Active Directory, and deployed the EarthWorm and ReverseSocks5 tunnelling tools.
- **Fixed in:** 12.1.7, 11.2.12, 11.1.15 and 10.2.18-h6, plus hotfixes for other maintenance releases.
- **Workarounds:** Restrict the Authentication Portal to trusted zones and turn off Response Pages on every interface in untrusted zones, or turn off the Authentication Portal if you don't need it. With a Threat Prevention subscription, enable Threat ID 510019 (needs PAN-OS 11.1 or later).
- **Advisory:** [CVE-2026-0300](https://security.paloaltonetworks.com/CVE-2026-0300) · [Unit 42 threat brief](https://unit42.paloaltonetworks.com/captive-portal-zero-day/)

### PAN-OS fixed releases {#panos-fixed-releases}

The newest fixed releases are those for CVE-2026-0342 and CVE-2026-0343 (9 December 2026). Each release in the first column is at or above the fixed release for its train in every critical and high PAN-OS advisory published in 2026, including all the exploited flaws above. Four medium-rated 2026 advisories (CVE-2026-0266, CVE-2026-0279, CVE-2026-0281 and CVE-2026-0282) have no 10.2 fix; for those, Palo Alto says to upgrade to 11.1 or later. The hotfixes in the second column fix CVE-2026-0342 and CVE-2026-0343, but check each other advisory that applies to you before you choose one. Hotfixes marked "due 16 Dec" weren't released at 12 December 2026; that's Palo Alto's estimated date.

| PAN-OS train | Maintenance release that fixes all 2026 critical and high advisories | Hotfixes for other maintenance releases (CVE-2026-0342 and -0343) |
|---|---|---|
| 12.2 | 12.2.4-h5 | None |
| 12.1 | 12.1.11-h1 | 12.1.10-h7, 12.1.7-h16, 12.1.4-h16 |
| 11.2 | 11.2.16-h4 | 11.2.13-h7 (due 16 Dec), 11.2.10-h20, 11.2.7-h26, 11.2.4-h26 (due 16 Dec) |
| 11.1 | 11.1.16-h8 | 11.1.13-h19, 11.1.10-h39, 11.1.7-h15 (due 16 Dec), 11.1.6-h43, 11.1.4-h41 (due 16 Dec) |
| 10.2 | 10.2.18-h16 | 10.2.16-h15 (due 16 Dec), 10.2.13-h30 (due 16 Dec), 10.2.10-h46, 10.2.7-h42 (due 16 Dec) |

Releases older than 10.2 are unsupported, and Palo Alto's advisories say to upgrade them to a supported fixed release (see [end of life](#cybersecurity-eol)).

### Every Palo Alto Networks entry in the KEV catalogue

The KEV catalogue lists 17 Palo Alto Networks vulnerabilities. CISA marks six as known to be used in ransomware campaigns: CVE-2026-0257, CVE-2024-9474, CVE-2024-0012, CVE-2024-3400, CVE-2020-2021 and CVE-2019-1579. The "fixed in" column shows one fixed release for each affected train, not every fixed release. Each advisory lists further hotfixes.

| Vulnerability | Product | Added to KEV | Impact | Fixed in |
|---|---|---|---|---|
| [CVE-2026-0342](https://security.paloaltonetworks.com/CVE-2026-0342) | PAN-OS SAML authentication (firewalls, Panorama, Prisma Access) | 10 Dec 2026 | Unauthenticated denial of service or requests to internal services | 12.2.4-h5, 12.1.11-h1, 11.2.16-h4, 11.1.16-h8, 10.2.18-h16 |
| [CVE-2026-0322](https://security.paloaltonetworks.com/CVE-2026-0322) | PAN-OS management interface (firewalls, Panorama) | 14 Oct 2026 | Authenticated code execution as root | 12.2.4, 12.1.10-h2, 11.2.16, 11.1.16-h3, 10.2.18-h12 |
| [CVE-2026-0257](https://security.paloaltonetworks.com/CVE-2026-0257) | PAN-OS GlobalProtect portal and gateway, Prisma Access | 29 May 2026 | Authentication bypass, unauthorised VPN connection | 12.1.7, 11.2.12, 11.1.15, 10.2.18-h6 |
| [CVE-2026-0300](https://security.paloaltonetworks.com/CVE-2026-0300) | PAN-OS User-ID Authentication Portal (PA-Series, VM-Series) | 6 May 2026 | Unauthenticated code execution as root | 12.1.7, 11.2.12, 11.1.15, 10.2.18-h6 |
| [CVE-2025-0111](https://security.paloaltonetworks.com/CVE-2025-0111) | PAN-OS management interface | 20 Feb 2025 | Authenticated file read | 11.2.5, 11.1.6-h1, 10.2.13-h3, 10.1.14-h9 |
| [CVE-2025-0108](https://security.paloaltonetworks.com/CVE-2025-0108) | PAN-OS management interface | 18 Feb 2025 | Authentication bypass to invoke PHP scripts | 11.2.5, 11.1.6-h1, 10.2.13-h3, 10.1.14-h9 |
| [CVE-2024-3393](https://security.paloaltonetworks.com/CVE-2024-3393) | PAN-OS DNS Security | 30 Dec 2024 | Unauthenticated reboot through a malicious DNS packet | 11.2.3, 11.1.5, 10.2.14, 10.1.15 |
| [CVE-2024-9474](https://security.paloaltonetworks.com/CVE-2024-9474) | PAN-OS management interface (firewalls, Panorama, WildFire) | 18 Nov 2024 | Administrator to root privilege escalation | 11.2.4-h1, 11.1.5-h1, 11.0.6-h1, 10.2.12-h2, 10.1.14-h6 |
| [CVE-2024-0012](https://security.paloaltonetworks.com/CVE-2024-0012) | PAN-OS management interface | 18 Nov 2024 | Unauthenticated administrator access | 11.2.4-h1, 11.1.5-h1, 11.0.6-h1, 10.2.12-h2 |
| [CVE-2024-9465](https://security.paloaltonetworks.com/PAN-SA-2024-0010) | Expedition | 14 Nov 2024 | SQL injection exposing firewall usernames, password hashes and API keys | Expedition 1.2.96 |
| [CVE-2024-9463](https://security.paloaltonetworks.com/PAN-SA-2024-0010) | Expedition | 14 Nov 2024 | Unauthenticated command injection as root | Expedition 1.2.96 |
| [CVE-2024-5910](https://security.paloaltonetworks.com/CVE-2024-5910) | Expedition | 7 Nov 2024 | Admin account takeover | Expedition 1.2.92 |
| [CVE-2024-3400](https://security.paloaltonetworks.com/CVE-2024-3400) | PAN-OS GlobalProtect | 12 Apr 2024 | Unauthenticated command injection as root (CVSS 10) | 11.1.2-h3, 11.0.4-h1, 10.2.9-h1 |
| [CVE-2022-0028](https://security.paloaltonetworks.com/CVE-2022-0028) | PAN-OS URL Filtering | 22 Aug 2022 | Reflected, amplified TCP denial of service | 10.2.2-h2, 10.1.6-h6, 10.0.11-h1, 9.1.14-h4, 9.0.16-h3, 8.1.23-h1 |
| [CVE-2017-15944](https://security.paloaltonetworks.com/CVE-2017-15944) | PAN-OS and Panorama management interface | 18 Aug 2022 | Unauthenticated code execution through chained flaws | 7.1.14, 7.0.19, 6.1.19 |
| [CVE-2020-2021](https://security.paloaltonetworks.com/CVE-2020-2021) | PAN-OS SAML authentication | 25 Mar 2022 | Authentication bypass when **Validate Identity Provider Certificate** is off | 9.1.3, 9.0.9, 8.1.15 |
| [CVE-2019-1579](https://security.paloaltonetworks.com/CVE-2019-1579) | PAN-OS GlobalProtect | 10 Jan 2022 | Unauthenticated code execution | 8.1.3, 8.0.12, 7.1.19 |

### Earlier campaigns

- **GlobalProtect command injection (CVE-2024-3400), April 2024.** Unit 42 tracked the first exploitation as Operation MidnightEclipse. The attackers set up a cron job that pulled commands from an external server every minute and copied firewall configuration files to a web-accessible folder. Palo Alto noted public proof-of-concept persistence techniques that survive resets and upgrades. Its fixed releases and Threat Prevention signatures stop the initial exploit. [Unit 42 threat brief](https://unit42.paloaltonetworks.com/cve-2024-3400/)
- **Management interface authentication bypass and privilege escalation (CVE-2024-0012 and CVE-2024-9474), November 2024.** Unit 42 tracked this as Operation Lunar Peek. Exploitation of a limited number of management interfaces was reported on 18 November 2024, and it increased after public technical details were released the next day. Attackers dropped PHP web shells, and later open-source C2 tools and crypto miners. [Unit 42 threat brief](https://unit42.paloaltonetworks.com/cve-2024-0012-cve-2024-9474/)
- **Management interface chain, February 2025.** Palo Alto saw attackers chain CVE-2025-0108 with CVE-2024-9474 and CVE-2025-0111 against unpatched management interfaces that weren't secured.
- **Expedition.** The migration tool stored firewall usernames, cleartext passwords, configurations and API keys. Expedition reached end of life on 31 December 2024 and gets no further security updates. If you still run it, shut it down, and rotate every firewall username, password and API key it ever processed.

### Other critical and high PAN-OS advisories (not in KEV)

The table lists every critical-rated 2026 PAN-OS advisory and selected high-rated ones. Palo Alto published 17 other high-rated PAN-OS advisories in 2026, besides CVE-2026-0343. Palo Alto isn't aware of malicious exploitation of any of these. Each one is fixed in the maintenance releases in the [fixed releases table](#panos-fixed-releases).

| Vulnerability | Published | Rating (CVSS 4.0) | Impact | Who is affected |
|---|---|---|---|---|
| [CVE-2026-0330](https://security.paloaltonetworks.com/CVE-2026-0330) | 11 Nov 2026 | High 8.6 | Authenticated administrator runs code as root on Panorama | All Panorama |
| [CVE-2026-0328](https://security.paloaltonetworks.com/CVE-2026-0328) | 11 Nov 2026 | High 7.0 | Unauthenticated user impersonation and VPN connection through GlobalProtect | Only where third-party VPN clients are enabled on the GlobalProtect portal or gateway |
| [CVE-2026-0310](https://security.paloaltonetworks.com/CVE-2026-0310) | 9 Sep 2026 | Critical 9.2 | Unauthenticated code execution as root on PA-Series (denial of service on VM-Series) through XML processing | Anyone with network access to the management web interface or a dataplane interface; no special configuration needed. Panorama is affected |
| [CVE-2026-0288](https://security.paloaltonetworks.com/CVE-2026-0288) | 8 Jul 2026 | Critical 9.2 | Unauthenticated denial of service or code execution | Firewalls with a User-ID Terminal Server Agent configured |
| [CVE-2026-0283](https://security.paloaltonetworks.com/CVE-2026-0283) | 8 Jul 2026 | High 7.8 | Authentication bypass, unauthorised site-to-site VPN | Firewalls using Large Scale VPN (LSVPN) with satellites |
| [CVE-2026-0265](https://security.paloaltonetworks.com/CVE-2026-0265) | 13 May 2026 | Critical 9.2 | Authentication bypass | Authentication profiles using Cloud Authentication Service; highest risk on the management interface |
| [CVE-2026-0264](https://security.paloaltonetworks.com/CVE-2026-0264) | 13 May 2026 | Critical 9.2 | Unauthenticated denial of service, or code execution on PA-Series | DNS Proxy on an interface, or a compromised, untrusted public DNS server configured on the firewall |
| [CVE-2026-0263](https://security.paloaltonetworks.com/CVE-2026-0263) | 13 May 2026 | Critical 9.2 | Unauthenticated code execution in IKEv2 | IKEv2 tunnels using post-quantum ciphers that aren't NIST-approved (11.1 and later) |
| [CVE-2026-0227](https://security.paloaltonetworks.com/CVE-2026-0227) | 14 Jan 2026 | High 8.7 | Unauthenticated denial of service; repeated attempts force maintenance mode. Palo Alto rates exploit maturity as proof of concept | Any firewall or Prisma Access with a GlobalProtect portal or gateway |

Two third-party component flaws also affect PAN-OS:

- **Brotli ([CVE-2026-111497](https://security.paloaltonetworks.com/CVE-2026-111497)), 26 October 2026.** CISA added it to KEV on 27 October 2026 under Google Brotli. Palo Alto isn't aware of exploitation against PAN-OS. It affects 11.2, 12.1 and 12.2 firewalls only when Brotli inspection and SSL decryption are both on. It doesn't affect the management interface.
- **NGINX HTTP/2 ([CVE-2026-123633 and CVE-2026-123007](https://security.paloaltonetworks.com/CVE-2026-123633)), 21 November 2026.** It affects firewalls and Panorama on some 11.2, 12.1 and 12.2 releases, only where the HTTP/2 option is on. 10.2 and 11.1 aren't affected.

### GlobalProtect app

No GlobalProtect app vulnerability is in the KEV catalogue. The app had high-rated advisories in May, August, September, October and November 2026, mostly local privilege escalation. For CVE-2026-0251 (May 2026), Palo Alto rates exploit maturity as proof of concept. The newest fixed versions below cover every 2026 app advisory for Windows, macOS and Linux:

| Platform | 6.3 | 6.2 |
|---|---|---|
| Windows and macOS | 6.3.3-h16 (6.3.3-1199) or later | 6.2.8-h15 (6.2.8-1084) or later |
| Linux | 6.3.3-h15 or later | Upgrade to 6.3.3-h15 or later |

Sources: [CVE-2026-0315](https://security.paloaltonetworks.com/CVE-2026-0315) · [CVE-2026-0307](https://security.paloaltonetworks.com/CVE-2026-0307) · [CVE-2026-0324](https://security.paloaltonetworks.com/CVE-2026-0324) · [CVE-2026-0251](https://security.paloaltonetworks.com/CVE-2026-0251)

### Cortex XDR and Cortex Cloud

No Cortex product is in the KEV catalogue, and Palo Alto isn't aware of exploitation of these advisories.

- **Cortex XDR agent:** a local administrator could turn off the agent on Windows ([CVE-2026-0232](https://security.paloaltonetworks.com/CVE-2026-0232), April 2026, Medium) and macOS ([CVE-2026-0230](https://security.paloaltonetworks.com/CVE-2026-0230), March 2026, Medium). On Windows the fix is content update 2120 or later. On macOS it's agent 8.9.0, 8.7.101-CE, 8.3.102-CE or later.
- **Cortex XDR Broker VM:** a privilege escalation flaw ([CVE-2026-0304](https://security.paloaltonetworks.com/CVE-2026-0304), September 2026, High) is fixed in Broker VM 32.0.52, and an information disclosure flaw ([CVE-2026-0231](https://security.paloaltonetworks.com/CVE-2026-0231), March 2026, High) in 30.0.49. If automatic Broker VM upgrades are on, you don't need to do anything. If they're off, Palo Alto recommends turning them on.
- **Cortex Cloud:** Palo Alto lists Cortex Cloud as not affected by the PHP flaws above.

### Cortex XSIAM Marketplace content packs

These flaws are in content packs and integrations from the Marketplace that Cortex XSIAM shares with Cortex XSOAR. None is in the KEV catalogue, and Palo Alto isn't aware of exploitation. Fix them by updating the pack from the Marketplace.

| Vulnerability | Published | Rating (CVSS 4.0) | Impact | Who is affected | Fixed in | Workaround |
|---|---|---|---|---|---|---|
| [CVE-2026-0313](https://security.paloaltonetworks.com/CVE-2026-0313) | 14 Oct 2026 | High 8.6 | Authenticated administrator runs OS commands on remote endpoints (command injection) | OS Query pack before 1.0.17, where the OS Query pack and the SSH integration are installed and configured | OS Query 1.0.17 or later | Turn off the OSQueryBasicQuery automation |
| [CVE-2026-0274](https://security.paloaltonetworks.com/CVE-2026-0274) | 10 Jun 2026 | Critical 9.3 | Unauthenticated attacker can access and change protected resources (improper validation of credentials) | CommvaultSecurityIQ integration 1.1.0 to 1.1.9; no special configuration needed | CommvaultSecurityIQ 1.2.0 or later | None |
| [CVE-2026-0234](https://security.paloaltonetworks.com/CVE-2026-0234) | 8 Apr 2026 | Critical 9.2 | Unauthenticated attacker can access and change protected resources (signature not verified) | Microsoft Teams integration 1.5.0 to 1.5.51 | Microsoft Teams 1.5.52 or later | None |

### Palo Alto's guidance on exposed management interfaces

Almost every exploited PAN-OS flaw since November 2024 has needed network access to the management interface, GlobalProtect or the Authentication Portal. Palo Alto's guidance:

- **Never expose the management interface directly to the internet.** Allow access only from a dedicated management network, set **Permitted IP Addresses**, and enable only the services you need, such as HTTPS and SSH. This applies to management profiles on dataplane interfaces too. ([Administrative access best practices](https://docs.paloaltonetworks.com/best-practices/10-1/administrative-access-best-practices/administrative-access-best-practices/deploy-administrative-access-best-practices))
- **Check whether Palo Alto has found your devices exposed.** In the [Customer Support Portal](https://support.paloaltonetworks.com/), go to **Products > Assets > All Assets > Remediation Required**. Devices that Palo Alto's internet scans found with an internet-facing management interface are tagged PAN-SA-2024-0015, with a last-seen timestamp.
- **Inspect traffic to the management interface if you rely on Threat IDs.** Several advisories, including CVE-2026-0322 and the PHP flaws, only give signature protection when management traffic is routed through a dataplane interface, decrypted and inspected with Threat Prevention.
- **Restrict the User-ID Authentication Portal and Response Pages to trusted zones.**
- **Use the newer prevention features on PAN-OS 12.2.** PAN-OS Shield (PAN-OS 12.2.2 and later, off by default) protects control traffic to the management plane on firewalls with a GlobalProtect portal or gateway. The CVE-2026-0342, CVE-2026-0343 and PHP advisories say Frontier Virtual Patching (Advanced Threat Prevention Plus, PAN-OS 12.2.4 and later) gave coverage before disclosure.

### Government alerts

- **ASD's ACSC:** [Critical vulnerabilities in PHP](https://www.cyber.gov.au/alert/critical-vulnerabilities-in-php) (critical alert, 21 October 2026). It doesn't name Palo Alto, but PAN-OS management interfaces were among the systems exploited through these flaws.
- **ASD's ACSC:** [Vulnerabilities are moving quickly, so patch, protect, prevent](https://www.cyber.gov.au/alert/vulnerabilities-are-moving-quickly-so-patch-protect-prevent) (critical alert, 17 November 2026). It says some vulnerabilities were exploited within 48 hours of patches or mitigation advice, and asks organisations to reduce internet-facing exposure and address unsupported systems.
- **WA Government SOC:** [PaloAlto Authentication Bypass Vulnerability](https://soc.cyber.wa.gov.au/advisories/20260603004-PaloAlto-Auth-Bypass-Vulnerability/) (June 2026), covering CVE-2026-0257.
- **CISA:** [Critical Vulnerabilities in PHP Require Immediate Patching](https://www.cisa.gov/news-events/alerts/2026/10/21/critical-vulnerabilities-php-require-immediate-patching) (21 October 2026), and the KEV entries above.

### End of life {#cybersecurity-eol}

**PAN-OS and Panorama software.** Extended support starts automatically when standard support ends. A release that is the last supported OS for a hardware model stays in extended support until that hardware's end of life.

| PAN-OS release | Standard support ends | Extended support ends |
|---|---|---|
| 12.2 | 30 July 2029 | 30 July 2030 |
| 12.1 | 28 August 2028 | 28 August 2029 |
| 11.2 | 2 May 2027 | 31 August 2027 |
| 11.1 | 3 May 2027 | 31 August 2027 |
| 11.0 | Ended 17 November 2024 | None |
| 10.2 | Ended 27 August 2025 | 31 March 2027 |
| 10.1 | Ended 1 December 2024 | Ended 31 March 2026 |

**Firewall, Panorama and WildFire hardware.**

| Hardware | End of sale | End of life | Last supported PAN-OS |
|---|---|---|---|
| PA-3000, PA-5000, PA-200, PA-500, M-100 | Ended | Ended (October 2023 to October 2024) | 8.1 or 9.1 |
| M-500 Panorama | Ended | Ended 28 February 2025 | 10.1 |
| PA-7000 older cards and K2-Series | Ended | Ended 28 February 2026 or 8 May 2026 | 10.1 |
| PA-220 | 31 January 2023 | 31 January 2028 | 10.2 |
| PA-3200 Series | 31 August 2023 | 31 August 2028 | 11.1 |
| PA-5200 Series | 31 August 2023 | 31 August 2028 | 11.2 (11.1 also supported to this date) |
| WF-500 | 31 December 2023 | 31 December 2028 | 11.2 |
| M-200 and M-600 Panorama | 15 February 2024 | 15 February 2029 | 11.2 |
| PA-800 Series (PA-820, PA-850) | 31 August 2024 | 31 August 2029 | 11.1 |
| PA-220R | 31 January 2025 | 31 January 2030 | 10.2 |
| PA-7000 Series (PA-7050, PA-7080 and current cards) | 31 December 2025 | 31 December 2030 | 11.2 |
| PA-5450 | 22 November 2026 | 21 November 2031 | 12.2 |
| PA-410 and PA-415 | 22 March 2027 | 21 March 2032 | 12.1 |
| PA-440, PA-445, PA-450, PA-455 and PA-460 | 22 March 2027 | 21 March 2032 | 12.2 |

The critical and high advisories above still list fixes for 10.2, 11.1 and 11.2, so these models can be patched, but they can't move to newer trains or features. Four medium-rated 2026 advisories have no 10.2 fix, so the PA-220 and PA-220R stay exposed to them. Plan to replace the PA-220, PA-3200 and PA-5200 before their 2028 end-of-life dates.

**GlobalProtect app.**

| Version | End of engineering | End of life |
|---|---|---|
| 6.3 | 30 June 2028 | 30 June 2028 |
| 6.2 | 30 June 2027 (Windows, macOS); 30 December 2026 (Linux) | 30 June 2027 |
| 6.1 | Ended (31 December 2026 on iOS, Android and ChromeOS) | 31 December 2025 (extended to 31 December 2026 on iOS, Android and ChromeOS) |
| 6.0 | Ended (31 December 2026 in FIPS-CC mode) | 31 December 2025 (extended to 31 December 2026 in FIPS-CC mode) |

**Cortex XDR agent.**

| Version | End of life |
|---|---|
| 9.4 | 22 August 2027 |
| 9.3 | 16 May 2027 |
| 9.2 | 28 February 2027 |
| 9.1 CE | 22 June 2028 |
| 9.1 | 22 November 2026 (ended) |
| 9.0 | 23 August 2026 (ended) |
| 8.7 CE | 2 July 2027 |
| 8.3 CE | 21 May 2026 (ended) |
| 7.9.103 CE | 31 December 2027 (Windows 7 and Server 2008 R2 only) |

Sources: [End-of-Life Summary](https://www.paloaltonetworks.com/services/support/end-of-life-announcements/end-of-life-summary) · [Hardware End-of-Life Dates](https://www.paloaltonetworks.com/services/support/end-of-life-announcements/hardware-end-of-life-dates) · [PAN-SA-2025-0001 (Expedition end of life)](https://security.paloaltonetworks.com/PAN-SA-2025-0001)

## Networking {#networking}

This section covers Prisma Access and Prisma SD-WAN.

### Prisma Access

Prisma Access runs PAN-OS, so several firewall advisories also apply to it. Palo Alto schedules Prisma Access upgrades, and you can ask Palo Alto Networks Support for an on-demand upgrade window.

- **Exploited flaws:** CVE-2026-0342 (SAML) and CVE-2026-0257 (GlobalProtect authentication bypass) both affect Prisma Access. For CVE-2026-0342, Prisma Access is fixed in 12.1.10-h7, 11.2.7-h26 and 10.2.10-h46. Palo Alto says Prisma Access customers get vulnerability profiles with the threat signatures that mitigate it by default. If you still need the upgrade, contact Palo Alto Networks Support or your account team to schedule it.
- **Other 2026 advisories:** Many other 2026 PAN-OS advisories also list Prisma Access fixed releases, including CVE-2026-0227 (GlobalProtect denial of service), CVE-2026-0288 (Terminal Server Agent) and CVE-2026-0310 (XML processing). Check each advisory's Prisma Access row.
- **Prisma Access Agent:** Palo Alto published high-rated Prisma Access Agent advisories every month from May to September 2026, including local privilege escalation, certificate validation and endpoint DLP bypass. None is known to be exploited. Keep the agent on the latest release.

**Panorama Cloud Services plugin (Panorama-managed Prisma Access).**

| Plugin version | End of life |
|---|---|
| 7.0 | 31 May 2028 |
| 6.2 | 31 December 2027 |
| 6.1 | 31 May 2027 |
| 6.0 and 5.2 | 28 February 2027 (hotfixes ended 30 September 2026) |
| 5.1 | Ended 30 April 2026 |

### Prisma SD-WAN

No Prisma SD-WAN vulnerability is in the KEV catalogue. In May 2026, Palo Alto published two high-rated ION advisories. Neither is known to be exploited.

- **[CVE-2026-0244](https://security.paloaltonetworks.com/CVE-2026-0244):** improper certificate validation lets an attacker on the network path impersonate the controller.
- **[CVE-2026-0243](https://security.paloaltonetworks.com/CVE-2026-0243):** a crafted IPv6 packet from an adjacent network causes denial of service. It applies only where IPv6 is enabled.
- **Fixed in:** ION 6.5.3-b15, 6.4.3-b8 and 6.3.6-b10 or later. ION 6.1 and 5.6 aren't affected.

**Prisma SD-WAN ION software.**

| Release | End of life |
|---|---|
| 6.5 | 15 February 2028 |
| 6.3 | 31 August 2027 |
| 6.4 | 28 February 2027 |
| 6.1 and 5.6 | Ended 30 June 2026 |

Release 6.5 is the last supported release for ION 1000, ION 2000 and ION 3000. For ION 7000, 6.1 and 6.3 are the last supported releases, and Palo Alto doesn't recommend 6.4 or 6.5.

**ION hardware.**

| Hardware | End of sale | End of life | Replacement |
|---|---|---|---|
| ION 7000 | 1 February 2022 | 1 February 2027 | None listed |
| ION 1000 | 1 February 2024 | 1 February 2029 | ION 1200 |
| ION 2000 | 1 February 2024 | 1 February 2029 | ION 1200-S |
| ION 3000 | 15 March 2024 | 1 August 2029 | ION 3200 |
| ION 9000 | 15 June 2024 | 1 August 2029 | ION 9200 |
| ION 1200 and ION 1200-S (C, C5G models) | 1 September 2026 | 31 August 2031 | ION 1200-C5G-WW, ION 1200-S-C5G-WW |

::: warning
**ION 7000 reaches end of life on 1 February 2027.** Replace it before then.
:::

Sources: [End-of-Life Summary](https://www.paloaltonetworks.com/services/support/end-of-life-announcements/end-of-life-summary) · [Hardware End-of-Life Dates](https://www.paloaltonetworks.com/services/support/end-of-life-announcements/hardware-end-of-life-dates)
