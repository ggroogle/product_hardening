---
title: Palo Alto Networks subscriptions
short: Palo Alto subscriptions
order: 62
eyebrow: Reference · Palo Alto Networks
description: Which Palo Alto Networks subscription or licence delivers each control in the Palo Alto checklists, what Strata Cloud Manager adds and how its tiers differ, and how to secure Panorama, Strata Cloud Manager and Cortex tenants.
---

The Palo Alto Networks checklists in this guide are written control-first. Each one states the control, then the product and subscription that delivers it, for example "(Advanced Threat Prevention subscription)". This page explains those subscriptions in one place, so you can see which controls you already have and which need an add-on.

::: note
**Palo Alto renames and repackages subscriptions often.** This page reflects Palo Alto's published documentation as at 12 December 2026. Palo Alto groups its firewall security subscriptions as Cloud-Delivered Security Services (CDSS). Confirm what your contract includes with Palo Alto or your partner before you buy or remove anything. In Strata Cloud Manager, the **CDSS Adoption** and **Feature Adoption** dashboards show which subscriptions you use and where coverage gaps exist.
:::

## Controls and the subscriptions that deliver them {#subscriptions}

| Control used in the checklists | Subscription or licence | Notes |
|---|---|---|
| Block known exploits, malware and command-and-control (C2) traffic with signatures, including the Threat IDs Palo Alto publishes for new PAN-OS vulnerabilities | Threat Prevention | Antivirus, anti-spyware and vulnerability protection, plus built-in external dynamic lists |
| Detect unknown and evasive C2 traffic inline | Advanced Threat Prevention | Includes everything in Threat Prevention, plus inline cloud detection using deep learning |
| Protection against vulnerabilities before they're disclosed (Frontier Virtual Patching) | Advanced Threat Prevention Plus | Introduced with PAN-OS 12.2. The CVE-2026-0342, CVE-2026-0343 and PHP (CVE-2026-109618) advisories say it gave early coverage on PAN-OS 12.2.4 and later |
| Protect control traffic to the management plane on GlobalProtect firewalls (PAN-OS Shield) | No subscription strictly required | PAN-OS 12.2.2 and later, off by default. An Advanced Threat Prevention licence delivers its signatures in regular content updates; application-only content updates also work |
| Block malicious, phishing and risky web categories | Advanced URL Filtering | Inspects web traffic in real time with a cloud machine-learning engine. URL Filtering is no longer sold on its own and is included in Advanced URL Filtering |
| Analyse unknown files and get new malware signatures | WildFire or Advanced WildFire | Basic WildFire comes with Threat Prevention. The WildFire subscription adds faster signature updates, more file types and API uploads, and is needed to forward files to a WF-500 appliance. Advanced WildFire adds Intelligent Run-time Memory Analysis for evasive malware |
| Block DNS tunnelling and malicious domains | DNS Security or Advanced DNS Security | DNS Security needs a Threat Prevention licence. Advanced DNS Security adds real-time detection of hijacked and misconfigured domains |
| Inventory IoT and unmanaged devices and use device attributes in policy | Device Security | Discovers and classifies devices with machine learning and recommends policy. Enterprise, Medical and OT Device Security variants are also sold |
| Discover SaaS applications and enforce SaaS policy | SaaS Security Inline | Works with Strata Logging Service. The App-ID Cloud Engine needs it |
| Stop sensitive data leaving the network | Enterprise Data Loss Prevention (DLP) | Cloud-based classification using machine learning, patterns and data profiles |
| Host information profile (HIP) checks, the GlobalProtect mobile app, IPv6 and Clientless VPN | GlobalProtect Gateway licence (one per gateway) | Portals and gateways work without a licence, but without these features |
| Central, long-term log storage | Strata Logging Service | Cloud log storage. Palo Alto says it's required or highly recommended for Cortex XDR, Device Security and Prisma Access. Strata Cloud Manager Pro includes it with one year of retention |
| Best-practice checks, posture dashboards and compliance reports | [Strata Cloud Manager](#strata-cloud-manager) Essentials (no cost) or Pro | Best-practice checks are in both tiers. Compliance Center needs Pro. See below |
| Endpoint protection, detection and response | Cortex XDR | Variants: Cortex XDR ONE, Cortex XDR Pro EP (on-premises hosts) and Cortex XDR EP Cloud (cloud hosts and containers). Add-ons include Identity Threat Detection and Response, Forensics and Host Insights |
| Security information and event management, and automated response | Cortex XSIAM | Tiers: NG-SIEM; Enterprise (adds a Cortex XDR agent per endpoint); Premium (adds cloud posture, cloud runtime and threat intelligence) |
| Cloud security posture and runtime protection | Cortex Cloud Posture Management and Cortex Cloud Runtime Security | Annual subscriptions sized by protected workloads. Cloud Runtime includes posture scanning on the same asset |
| Secure remote access and cloud-delivered network security | Prisma Access | Prisma Access licences include access to Strata Cloud Manager |
| Branch WAN with integrated security | Prisma SD-WAN | Licensed by bandwidth and deployment model. Prisma SD-WAN licences include access to Strata Cloud Manager |

Some advisory workarounds depend on these subscriptions. For example, the Threat IDs that block exploitation of several 2026 PAN-OS flaws need Threat Prevention or Advanced Threat Prevention. Some of them only protect the management interface if its traffic is routed through a dataplane interface and decrypted. See [current Palo Alto threats](current-threats-paloalto.html#cybersecurity).

Palo Alto also sells subscriptions that the checklists don't depend on, including Advanced IP Defense (blocks attacker infrastructure and direct-to-IP connections), AI Access Security and AutoFocus.

**Learn more:** [Subscriptions you can use with the firewall](https://docs.paloaltonetworks.com/ngfw/administration/subscriptions/all-subscriptions) · [Cloud-Delivered Security Services](https://www.paloaltonetworks.com/network-security/security-subscriptions) · [PAN-OS Shield](https://docs.paloaltonetworks.com/ngfw/administration/security-settings/panos-shield) · [Introducing Frontier Virtual Patching](https://www.paloaltonetworks.com/blog/network-security/harnessing-ai-for-prevention-introducing-frontier-virtual-patching/) · [Cortex XDR license plan](https://cortex-docs.paloaltonetworks.com/cortex-xdr/learn-about-cortex-xdr/cortex-xdr-license-plan) · [Cortex XSIAM license tiers](https://cortex-docs.paloaltonetworks.com/cortex-xsiam/learn-about-cortex-xsiam/cortex-xsiam-product-licenses) · [Cortex Cloud license plans](https://cortex-docs.paloaltonetworks.com/cortex-cloud-posture-management/get-started/understand-license-plans)

## Strata Cloud Manager {#strata-cloud-manager}

Strata Cloud Manager is Palo Alto's cloud management and operations console. It combines cloud management, AIOps and Autonomous Digital Experience Management (ADEM) in one interface. It supports:

- **Next-generation firewalls**, including VM-Series funded by Software NGFW Credits
- **Prisma Access**, whether it's managed by Panorama or by Strata Cloud Manager. If Panorama manages it, you keep managing configuration in Panorama, and Strata Cloud Manager adds monitoring, alerting, dashboards and reports.
- **Prisma SD-WAN**

Firewalls managed by Panorama can still have their health and security posture monitored in Strata Cloud Manager. They need to send telemetry, and Palo Alto's documentation ties this to an AIOps for NGFW Premium licence (now Strata Cloud Manager Pro).

**Tiers.** Strata Cloud Manager has had two licence tiers since October 2024:

- **Essentials:** no cost with NGFW and Prisma Access purchases. It replaced AIOps for NGFW Free. Strata Logging Service is an optional add-on, and some features, such as Log Viewer, Command Center and reports, need it.
- **Pro:** paid. It includes everything in Essentials, plus advanced operational health features, ADEM, and Strata Logging Service with one year of retention and unlimited storage. It replaced AIOps for NGFW Premium, which reached end of sale on 8 May 2025. From March 2025, Palo Alto began migrating Premium customers to Strata Cloud Manager Pro in phases, at no additional cost.

**What it adds to the checklists.** Strata Cloud Manager checks your configuration against Palo Alto's best practices as you work:

- **Best Practices dashboard:** a daily report mapped to the CIS Critical Security Controls. You can share it as a PDF and schedule it for email delivery.
- **Compliance Center:** assesses your posture against standards such as NIST CSF 2.0 and your own policies.
- **Inline checks:** Best Practice Scores on feature dashboards, Best Practice Field Checks that flag individual settings, and a Best Practice Assessment that shows passed and failed checks for each feature.
- **What it checks:** the rulebase; security rules and profiles (anti-spyware, vulnerability protection, WildFire and antivirus, URL access management and DNS Security); and authentication, decryption, DoS protection, device setup, GlobalProtect portals and gateways, log forwarding, SSL/TLS service profiles, file blocking, zones and zone protection profiles.
- **Clean-up tools:** Config Cleanup removes unused objects and rules, Policy Optimizer tightens over-permissive rules, and Policy Analyzer checks rule changes for duplicates and conflicts.
- **Adoption dashboards:** Feature Adoption and CDSS Adoption show which features and subscriptions you use and where coverage gaps exist.

Palo Alto's Essentials and Pro feature comparison lists best-practice checks in the Zero Trust Posture Center for both tiers. Compliance Center, Config Cleanup, Policy Optimizer, Policy Analyzer and custom posture checks need Pro. Confirm with Palo Alto which of the other features your tier includes.

**Learn more:** [What products are supported with Strata Cloud Manager?](https://docs.paloaltonetworks.com/strata-cloud-manager/getting-started/overview/whats-supported) · [Strata Cloud Manager Licenses](https://docs.paloaltonetworks.com/strata-cloud-manager/activation-and-onboarding/strata-cloud-manager-licenses-and-support) · [How best practices are built in to Strata Cloud Manager](https://docs.paloaltonetworks.com/strata-cloud-manager/getting-started/overview/built-in-best-practices) · [AIOps for NGFW](https://docs.paloaltonetworks.com/strata-cloud-manager/aiops/about)

## Secure the security tools {#secure-the-tools}

Panorama pushes policy to every firewall. Strata Cloud Manager manages firewalls, Prisma Access and Prisma SD-WAN. Cortex investigates and responds to threats on every endpoint it protects. An attacker who controls one of these controls everything it manages. Harden them at least as carefully as the systems they protect.

::: checklist
- **Keep Panorama and firewall management interfaces off the internet (PAN-OS Permitted IP Addresses).** Allow access only from a dedicated management network, and enable only HTTPS and SSH. Panorama was affected by most of the 2026 management interface flaws (see [current Palo Alto threats](current-threats-paloalto.html#cybersecurity)).
- **Patch Panorama as quickly as the firewalls it manages.** Check that your M-Series appliances are still supported. The M-200 and M-600 reach end of life on 15 February 2029.
- **Require MFA for every administrator.** For Panorama and firewalls, use an external authentication service such as SAML or RADIUS rather than local accounts. For Cortex, use SAML 2.0 single sign-on and enforce MFA and conditional access in your identity provider. For Strata Cloud Manager, federate sign-in to your SAML identity provider (Common Services Identity & Access). If you use SAML for PAN-OS or Panorama administrator login, make sure you're on a release that fixes CVE-2026-0342.
- **Give each administrator an individual account and the least role they need.** Use Admin Role Profiles on Panorama and firewalls. In Cortex, copy a predefined role (such as Investigator, Responder or Viewer) to create least-privilege custom roles, and use scope-based access control to limit what each user and API key can see. In Strata Cloud Manager, assign predefined or custom roles for each app and service.
- **Restrict Cortex console and API access to approved IP ranges.** In Cortex XDR, go to **Settings > Configurations > General > Security Settings**. Set approved IP ranges and domains, a login session expiry of 1 to 24 hours with an inactivity logout, and automatic deactivation of inactive users.
- **Control API keys and service accounts.** Give each one a least-privilege role and a comment that says what it's for. In Cortex, use the **Advanced** security level, which protects against replay attacks, and set an expiration date. A Strata Cloud Manager service account's client secret is shown only once, so store it in a secrets vault. Revoke keys you no longer use.
- **Keep one local break-glass superuser account on each firewall and Panorama.** Replace the default `admin` account with a new local superuser, keep it as the only local account, and use it only in emergencies. Store its credentials in a vault and test it, so an identity provider outage doesn't lock you out.
- **Log and review administrator activity.** On PAN-OS and Panorama, turn on administrator activity tracking and forward system logs to an external server. In Cortex, review the management audit log and forward it to your SIEM. Alert on new administrators, role changes and new API keys, and review all admin accounts every quarter.
- **Shut down Expedition.** It reached end of life on 31 December 2024 and stored firewall credentials and API keys. Rotate any credentials it processed.
:::

::: sources
**Sources:** [Deploy Administrative Access Best Practices](https://docs.paloaltonetworks.com/best-practices/10-1/administrative-access-best-practices/administrative-access-best-practices/deploy-administrative-access-best-practices) · [Cortex XDR access control and authentication](https://cortex-docs.paloaltonetworks.com/cortex-xdr/insights-and-tips-cortex-xdr/data-and-platform-administration/access-control-and-authentication) · [Cortex XDR: Configure security settings](https://cortex-docs.paloaltonetworks.com/cortex-xdr/onboard-cortex-xdr/post-deployment-steps/set-up-your-environment/configure-security-settings) · [Cortex XDR: Manage API keys](https://cortex-docs.paloaltonetworks.com/cortex-xdr/onboard-cortex-xdr/deployment-steps/manage-api-keys) · [Common Services: Add a Service Account](https://docs.paloaltonetworks.com/content/techdocs/en_US/common-services/identity-and-access-access-management/manage-identity-and-access/add-service-accounts.html) · [Common Services: Add an Identity Federation](https://docs.paloaltonetworks.com/content/techdocs/en_US/common-services/identity-and-access-access-management/manage-third-party-identity-provider-integrations/add-identity-federations.html) · [Hardware End-of-Life Dates](https://www.paloaltonetworks.com/services/support/end-of-life-announcements/hardware-end-of-life-dates) · [PAN-SA-2025-0001](https://security.paloaltonetworks.com/PAN-SA-2025-0001)
:::
