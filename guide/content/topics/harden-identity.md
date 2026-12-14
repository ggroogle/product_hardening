---
title: Identity: MFA and admin access review
pillar: harden
order: 4
practices: security
vendors: microsoft, cisco
service: Identity: MFA and admin access review
---

Who can administer what, and how they prove it: phishing-resistant MFA, separate and just-in-time admin accounts, break-glass and service accounts, and regular access reviews.

## Own it

::: checklist
- **Name one owner for privileged access across every platform.** Entra ID, Active Directory, network devices, firewalls, backup. One register of privileged accounts, roles and approvers.
- **Validate every privileged access request when it's first made.** E8 Maturity Level One. (E8: restrict administrative privileges)
:::

## Cadence and triggers

::: checklist
- **Revalidate privileged access at least every 12 months; disable it after 45 days unused.** E8 Maturity Level Two. (E8: restrict administrative privileges)
- **Run recurring access reviews of admin roles: set and record a target.** Entra access reviews recur weekly, monthly, quarterly or annually; reviews of Entra and Azure roles run in PIM (Entra ID P2 or Entra ID Governance); group and app reviews need Entra ID Governance or Entra Suite.
- **Remove access when people move or leave.** Microsoft: moves and departures leave old access behind; review the affected groups and roles at that point.
- **Test break-glass accounts at least every 90 days, and after staff or subscription changes.** Microsoft emergency access guidance. Test emergency access again whenever core infrastructure changes (ISM-1610).
- **Review accounts with DCSync rights at least every six months.** Remove them where there's no ongoing need (ISM-1934).
:::

## Do it

::: checklist
- **Require phishing-resistant MFA for every admin, on every platform.** Entra: Conditional Access with the Phishing-resistant MFA authentication strength (Entra ID P1). Network and firewall consoles: sign in through your identity provider where supported. E8 Maturity Level Two: phishing-resistant MFA for users of online services and systems. (E8: multi-factor authentication)
- **Require MFA on every remote access path.** VPN, virtual desktops, remote support. ASD: SMS and voice-call MFA are weaker. Keep a list of authorised remote access and RMM tools (ISM-2149).
- **Give admins separate accounts with no email or web access.** E8 Maturity Level One. Entra admins: cloud-only accounts, not synchronised from AD (ISM-1952; SCuBA MS.AAD.7.3v1). (E8: restrict administrative privileges)
- **Make admin roles eligible, not permanent (Microsoft Entra Privileged Identity Management, Entra ID P2 or Entra ID Governance).** MFA and justification on activation; approval for Global Administrator (SCuBA MS.AAD.7.4v1, 7.6v1). Just-in-time administration is E8 Maturity Level Three.
- **Administer from secure admin workstations through jump servers.** Jump servers at Maturity Level Two; Secure Admin Workstations at Maturity Level Three (ISM-1898, ISM-1387).
- **Route network device logins through Cisco ISE (TACACS+) with Cisco Duo, then close the phishing-resistant gap.** ISE 3.3 Patch 1+ native Duo (ISE Advantage or Premier; Duo Essentials, Advantage or Premier) offers only Duo Push and phone call; the RADIUS proxy adds passcodes. None is phishing-resistant (ISM-1682): reach device CLIs only from a jump server that requires phishing-resistant MFA.
- **Keep break-glass accounts few, strong and watched.** Entra: two or more cloud-only `.onmicrosoft.com` accounts, passkey (FIDO2) or certificate-based authentication, alert on every sign-in. Devices: one vaulted local account each. Credentials long, unique, unpredictable and managed (E8 Maturity Level Two).
- **Move services off user accounts.** Entra: managed identities or service principals (workload identities). AD: gMSA, or dMSA on Windows Server 2025 (machine-bound; disables the old account's password). No service accounts in Domain Admins or Enterprise Admins (ISM-1940).
:::

## Prove it

::: checklist
- **Show phishing-resistant MFA coverage for every admin.** Entra sign-in logs show MFA details for each sign-in; report exclusions by name.
- **Keep review and activation history.** Completed access reviews with decisions; PIM audit history download.
- **Investigate every break-glass sign-in.** Microsoft: alert on every use, then a post-mortem: drill, real emergency or misuse.
- **Log privileged access centrally.** Privileged access events and privileged account and group changes (E8 Maturity Level Two).
:::

## Product checklists

- [Microsoft Entra ID](microsoft-entra-id.html#harden) — Admin MFA, roles, PIM and emergency access settings
- [On-premises Active Directory Domain Services](microsoft-active-directory.html#harden) — Tiering, privileged groups, Protected Users
- [Azure subscriptions](microsoft-azure.html#harden) — Azure admin MFA, eligible roles, subscription owners
- [Microsoft Intune](microsoft-intune.html#harden) — Scoped roles and just-in-time Intune admins
- [Windows Server](microsoft-windows-server.html#harden) — LAPS, jump servers and Remote Credential Guard
- [Standalone Catalyst switches](cisco-catalyst-standalone.html#harden) — TACACS+ with Duo and local fallback account
- [Standalone Nexus switches](cisco-nexus-standalone.html#harden) — TACACS+ with Duo and break-glass account
- [Firewalls (Secure Firewall, ASA and Management Center)](cisco-firewall.html#harden) — Central admin authentication with MFA
- [Remote access VPN](cisco-remote-access-vpn.html#harden) — MFA on every VPN connection
- [Panorama and Strata Cloud Manager](paloalto-panorama.html#harden) — Central admin authentication, roles and access domains
- [GlobalProtect](paloalto-globalprotect.html#harden) — MFA on every remote connection

::: sources
**Sources:** [ASD: Essential Eight maturity model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) · [ASD: Implementing multi-factor authentication](https://www.cyber.gov.au/publication/implementing-multi-factor-authentication) · [ISM: Guidelines for system management](https://www.cyber.gov.au/ism/latest/guidelines-for-system-management) · [ISM: Guidelines for system hardening](https://www.cyber.gov.au/ism/latest/guidelines-for-system-hardening) · [ISM: Guidelines for system access](https://www.cyber.gov.au/ism/latest/guidelines-for-system-access) · [CISA: Implementing phishing-resistant MFA](https://www.cisa.gov/sites/default/files/publications/fact-sheet-implementing-phishing-resistant-mfa-508c.pdf) · [ASD: Network segmentation and segregation: anti-patterns](https://www.cyber.gov.au/publication/network-segmentation-and-segregation-anti-patterns) · [Require phishing-resistant MFA for Microsoft Entra administrator roles](https://learn.microsoft.com/en-us/entra/identity/conditional-access/policy-admin-phish-resistant-mfa) · [What is Privileged Identity Management?](https://learn.microsoft.com/en-us/entra/id-governance/privileged-identity-management/pim-configure) · [What are access reviews?](https://learn.microsoft.com/en-us/entra/id-governance/access-reviews-overview) · [Microsoft Entra ID Governance licensing fundamentals](https://learn.microsoft.com/en-us/entra/id-governance/licensing-fundamentals) · [Manage emergency access admin accounts](https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/security-emergency-access) · [Plan for mandatory Microsoft Entra MFA](https://learn.microsoft.com/en-us/entra/identity/authentication/concept-mandatory-multifactor-authentication) · [Delegated Managed Service Accounts overview](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/delegated-managed-service-accounts/delegated-managed-service-accounts-overview) · [CISA SCuBA Microsoft Entra ID baseline](https://cisagov.github.io/ScubaGear/PowerShell/ScubaGear/baselines/aad.html) · [ISE 3.3 native multi-factor authentication](https://www.cisco.com/c/en/us/support/docs/security/identity-services-engine-33/221232-configure-ise-3-3-native-multi-factor-au.html) · [Duo for Cisco ISE](https://duo.com/docs/ciscoise-api) · [Duo for Cisco ISE (RADIUS)](https://duo.com/docs/ciscoise-radius)
:::
