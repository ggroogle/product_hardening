---
title: Security Hardening Guides
short: Home
order: 1
eyebrow: December 2026 edition
description: Practical checklists to secure your Cisco, Microsoft and Palo Alto Networks environments, on-premises and in the cloud, based on vendor and Australian Government guidance.
toc: false
layout: home
---
<!-- FINDER -->

::: home-info
## How to use these guides {#how-to-use}

1. **Find each environment you run.** The same product needs different controls depending on how it is run. A Catalyst switch configured from its own CLI is hardened differently from one managed in Meraki Dashboard, and Exchange Server differently from Exchange Online.
2. **Start with the "At a glance" table** at the top of each page. It lists the controls that matter most.
3. **Work through the full checklist** for each environment. Every checklist follows the same four steps:
   - **Patch and lifecycle:** run fixed, supported software on supported hardware.
   - **Lock down administration:** keep admin interfaces off untrusted networks and sign admins in centrally with phishing-resistant MFA.
   - **Harden the configuration:** turn off what you don't use and protect what you do.
   - **Monitor and detect:** send logs somewhere central and alert on the changes an attacker would make.
4. **Review quarterly.** Accounts, roles, rules and exposed services drift over time. Each checklist ends with a quarterly review.

## Who patches what {#who-patches-what}

| Service | Who applies security fixes |
|---|---|
| On-premises switches, firewalls, servers, hypervisors and appliances | You, or your managed service provider |
| On-premises Microsoft servers (Windows Server, Exchange Server, SharePoint Server, SQL Server) | You, or your managed service provider |
| Catalyst switches in Meraki Dashboard (cloud configuration) | You schedule firmware upgrades in Dashboard |
| Microsoft 365, Entra ID and other Microsoft cloud services | Microsoft |
| Azure virtual machines and other infrastructure you deploy in Azure | You. Microsoft patches the underlying platform |
| Webex cloud services and Webex Calling Dedicated Instance | Cisco |
| Prisma Access and Cortex cloud platforms | Palo Alto Networks |
| Windows devices and Cisco video devices registered to the cloud | You set the update policy. Updates are delivered automatically |

Cloud services still need you to secure sign-in, admin roles and settings, which is what the checklists cover.

## Controls that apply everywhere {#everywhere}

A few controls appear in almost every checklist, because they defeat most real-world attacks on infrastructure:

- **Require phishing-resistant MFA for every admin login.**
- **Sign admins in centrally, with separate privileged accounts,** instead of shared local accounts.
- **Keep management interfaces on a separate management network,** never reachable from the internet or user networks.
- **Keep one or two break-glass accounts per system,** with credentials held in a vault.
- **Send logs to a central platform** and alert on new admins, configuration changes and unexpected reloads.
- **Back up configurations and data, protect the backups from deletion, and test a restore.**

These map directly to the Essential Eight strategies of restricting administrative privileges, multi-factor authentication, patching and regular backups.

## About these guides {#about}

This edition reflects vendor guidance and advisories published up to 12 December 2026. Recommendations are based on:
- Cisco, Microsoft and Palo Alto Networks documentation and security advisories
- Australian Signals Directorate guidance
- CISA's secure configuration baselines and its Known Exploited Vulnerabilities catalogue

Specific vulnerable releases and fixes are kept on the current threats pages, which are updated each quarter. The checklists themselves are written to stay valid between editions.

The guides are published by Data#3, a Cisco, Microsoft and Palo Alto Networks partner. They are general guidance, not a substitute for assessing your own environment. Always confirm against the linked sources and test changes before applying them in production.
:::
