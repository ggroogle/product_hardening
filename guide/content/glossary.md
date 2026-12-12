---
title: Glossary
short: Glossary
order: 8
description: Plain-English definitions of the terms and acronyms used in these guides.
toc: false
---

| Term | Meaning |
|---|---|
| 802.1X | A standard that makes devices authenticate before a switch port or wireless network lets them on. |
| AAA | Authentication, authorisation and accounting: who can log in, what they can do, and a record of what they did. |
| ACI | Cisco Application Centric Infrastructure, a data centre fabric controlled by APIC. |
| AD CS | Active Directory Certificate Services: Microsoft's on-premises certificate authority. Misconfigured templates can let attackers impersonate any user. |
| AD DS | Active Directory Domain Services: on-premises Windows identity and authentication. |
| AD FS | Active Directory Federation Services: on-premises federated sign-in, often used with Microsoft 365. |
| APIC | Application Policy Infrastructure Controller, the controller for an ACI fabric. |
| App Control for Business | Windows application control (formerly WDAC): only approved software can run. |
| App-ID | Palo Alto Networks traffic classification that identifies applications regardless of port, used to write application-based firewall rules. |
| ASR rules | Attack surface reduction rules in Microsoft Defender: block common malware behaviours such as Office apps creating child processes. |
| AsyncOS | The operating system on Cisco Secure Email Gateway, Secure Web Appliance and Secure Email and Web Manager. |
| Azure Arc | Extends Azure management (patching, inventory, Defender) to servers outside Azure. |
| Break-glass account | A local emergency admin account, kept in a vault, for use when central authentication is unavailable. |
| CIMC | Cisco Integrated Management Controller, the out-of-band management controller in UCS servers. |
| Conditional Access | Microsoft Entra ID policies that decide whether a sign-in is allowed, based on user, device, location and risk. |
| Control Hub | The Webex administration portal. |
| CoPP | Control Plane Policing: rate-limits traffic sent to a device's CPU so it can't be overwhelmed. |
| Cortex Cloud | Palo Alto Networks' cloud security platform (formerly Prisma Cloud) for cloud posture and workload protection. |
| Cortex XDR / XSIAM | Palo Alto Networks' extended detection and response platform, built on its endpoint agent (XDR), and its security operations platform (XSIAM). |
| Credential Guard | A Windows feature that isolates credentials using virtualisation-based security, so they can't be stolen from memory. |
| CUBE | Cisco Unified Border Element, a session border controller between your phone system and a carrier. |
| CVE | Common Vulnerabilities and Exposures: the public identifier for a vulnerability. |
| CVSS | Common Vulnerability Scoring System: a 0–10 severity score. |
| DAI | Dynamic ARP Inspection: blocks ARP spoofing on access networks. |
| Defender XDR | Microsoft's unified security portal and incident queue across Defender for Endpoint, Office 365, Identity and Cloud Apps. |
| DRS | Disaster Recovery System, Unified CM's built-in backup tool. |
| Entra Connect / Cloud Sync | Tools that synchronise on-premises Active Directory identities to Microsoft Entra ID. |
| Entra ID | Microsoft's cloud identity service (formerly Azure AD). |
| Essential Eight | ASD's eight prioritised mitigation strategies against cyber threats, with maturity levels one to three. |
| ESU | Extended Security Updates: paid security updates for Microsoft products past end of support. |
| Expressway | Cisco's collaboration edge: lets remote users and external partners reach your call control securely. |
| FMC | Cisco Secure Firewall Management Center, which manages Secure Firewall Threat Defense devices. |
| FTD | Cisco Secure Firewall Threat Defense, the firewall software on Firepower and Secure Firewall hardware. |
| GlobalProtect | Palo Alto Networks' remote access VPN, made up of a portal, gateways and the GlobalProtect app. |
| gMSA | Group managed service account: an AD service account with an automatically rotated password. |
| Hardening release | A Cisco security advisory that bundles fixes for several vulnerabilities in one release. |
| HIP | Host Information Profile: GlobalProtect's device posture check before granting access. |
| IMM | Intersight Managed Mode: UCS servers managed directly from Intersight instead of UCS Manager. |
| Install mode | The recommended way to boot Catalyst 9000 switches, using packages instead of a single bundle image. |
| Intersight | Cisco's cloud platform for managing UCS servers. |
| Intune | Microsoft's cloud device management service. |
| ION | Prisma SD-WAN branch and data centre devices. |
| IPMI | Intelligent Platform Management Interface, a legacy server management protocol with known weaknesses. |
| KEV | CISA's Known Exploited Vulnerabilities catalogue: vulnerabilities confirmed as exploited in the wild. |
| krbtgt | The Active Directory account whose key signs every Kerberos ticket. Resetting it twice invalidates forged "golden tickets". |
| LAPS | Windows Local Administrator Password Solution: a unique, rotated local admin password on every device. |
| Live Protect | Cisco technology that applies temporary "shields" against a specific vulnerability without a reboot. |
| Local Gateway | A Cisco IOS XE router connecting Webex Calling to a PSTN carrier or on-premises phone system. |
| MFA | Multi-factor authentication. |
| Mixed mode | The Unified CM security mode that enables encrypted signalling and media for phones. |
| MRA | Mobile and Remote Access: lets Webex and Jabber clients register through Expressway without a VPN. |
| PAN-OS | The operating system on Palo Alto Networks next-generation firewalls. |
| Panorama | Palo Alto Networks' central management for firewalls and log collection. |
| Phishing-resistant MFA | MFA that can't be relayed by a fake sign-in page, such as FIDO2 security keys, passkeys or Windows Hello for Business. |
| PIM | Privileged Identity Management: Entra ID admin roles that are activated just in time, with approval and expiry. |
| Prisma Access | Palo Alto Networks' cloud-delivered security service (SASE) for remote users and sites. |
| Prisma SD-WAN | Palo Alto Networks' SD-WAN (formerly CloudGenix). |
| PSIRT | Cisco Product Security Incident Response Team, which publishes Cisco security advisories. |
| Purview | Microsoft's compliance and data protection suite, including audit, sensitivity labels and DLP. |
| RoomOS | The software on Cisco Board, Desk and Room Series video devices. |
| SAML / SSO | Single sign-on through an identity provider, usually with SAML. |
| SASE | Secure access service edge: networking and security delivered from the cloud. |
| SCuBA | CISA's Secure Cloud Business Applications project, which publishes secure configuration baselines for Microsoft 365 and Google Workspace. |
| Secure Score | Microsoft's measure of how many recommended security controls you've applied. |
| Sentinel | Microsoft's cloud SIEM. |
| SMB signing | Signs SMB file-sharing traffic so it can't be tampered with or relayed. |
| SNMPv3 | The version of SNMP that supports authentication and encryption. Earlier versions send community strings in clear text. |
| SRTP | Secure RTP: encrypted voice and video media. |
| Strata Cloud Manager | Palo Alto Networks' cloud management and best-practice/posture platform for firewalls, Prisma Access and Prisma SD-WAN. |
| SWIM | Software Image Management in Catalyst Center. |
| TACACS+ | A protocol for centralised device admin login, per-command authorisation and command logging. |
| Tier 0 | The most privileged assets, such as domain controllers, AD CS, AD FS and Entra Connect servers. Compromise of any one gives control of the whole identity system. |
| Toll fraud | Criminals using your phone system to make expensive international or premium calls at your cost. |
| UCS Manager | The management software for UCS servers attached to Fabric Interconnects. |
| VRF | Virtual routing and forwarding: separate routing tables on one device, such as a management VRF. |
| WildFire | Palo Alto Networks' cloud malware analysis service. |
| Zone protection | PAN-OS profiles that protect a network zone from floods, reconnaissance and packet-based attacks. |
| ZTNA | Zero trust network access: access to specific applications instead of the whole network. |
