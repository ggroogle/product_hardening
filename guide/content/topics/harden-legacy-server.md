---
title: Isolate or retire Server 2012
pillar: harden
order: 1
practices: hybrid-cloud
vendors: microsoft
service: Isolate or retire Server 2012
---

Every Windows Server 2012 and 2012 R2 server: find it, give it a decommission date, upgrade or retire it, and contain it until then.

## Own it

::: checklist
- **Give every 2012 and 2012 R2 server a named owner and a decommission date.** One register for all of them. ASD: report the aggregate risk of legacy IT to management regularly.
- **Treat each one as a time-limited exception.** Extended support ended 10 Oct 2023; ESU Year 3, the last, ended 13 Oct 2026 (US Pacific): no more security updates. Replace unsupported operating systems (ISM-1501); until then, compensating controls (ISM-1809). Microsoft: third-party application control is no replacement for security fixes. (E8: patch operating systems)
:::

## Cadence and triggers

::: checklist
- **Rescan for 2012 and 2012 R2 at least fortnightly.** E8: automated asset discovery at least fortnightly. Method: [End-of-life hardware and software review](discover-end-of-life.html).
- **Treat every new exploited Windows flaw as unfixable here.** Mitigate a credible attack path to critical or high-value servers within 4 hours if it starts from the internet, otherwise 24 hours (ISM-2191, ISM-2192). Flaws: [Current threats](current-threats-microsoft.html#hybrid-cloud).
- **Re-test isolation after every firewall, routing or server change.** ASD: rule creation, new routes, onboarding and decommissioning should trigger review of the related rules and paths.
- **Track each server against its decommission date: set and record a target.** Report the remaining count and the next dates to the risk owner.
:::

## Do it

::: checklist
- **Record each server's role, application, owner, internet exposure and target platform.** Azure Arc shows ESU coverage for Arc-enabled servers; Azure Migrate assesses Azure readiness and cost.
- **Upgrade in place where the role allows.** 2012 R2 to Windows Server 2025 directly (non-clustered); 2012 only to 2012 R2 or 2016. Clusters: one version at a time (cluster OS rolling upgrade). Check role support and back up first.
- **Rebuild and migrate the rest, or retire the application.** Moving to Azure no longer buys time: free 2012 ESUs in Azure covered three years from end of support, now passed.
- **Put each server in its own segment; allow only the flows its application needs.** Network firewall rules plus a host firewall (ISM-1416); keep servers functionally separate and minimise server-to-server traffic (ISM-0385, ISM-1479). See [Network segmentation and firewall rules](harden-segmentation.html).
- **Take it off the internet.** Internalise any external-facing service (ASD); block outbound except a proxy to the Defender for Endpoint service (ISM-2068).
- **Administer only through an MFA-protected jump server.** ASD: where a legacy host can't do MFA, enforce it at the jump server and do all administration there. Block RDP, WinRM and SMB from everywhere else (ISM-1386, ISM-1387). (E8: restrict administrative privileges)
- **Strip accounts and services.** Remove unused and test accounts; limit access to a named subset; disable unused services and ports, e.g. Print Spooler (ASD).
- **Lock down what runs (AppLocker, 2012 R2 only).** Executable, Windows Installer, script, DLL and packaged app rules; AppLocker isn't supported on 2012. Internet-facing servers at ML2, all servers at ML3. (E8: application control)
- **Keep EDR on it and log centrally (Microsoft Defender for Endpoint, Microsoft Sentinel).** Defender for Endpoint supports 2012 R2, not 2012; needs a server licence (Defender for Servers or Defender for Endpoint Server). Its product updates continue after OS support ends. Log the jump server too (ASD).
- **Power it on only while it's needed.** ASD: legacy IT used for periodic events runs only while in use, with extra monitoring.
- **On the decommission date, shut it down and remove its rules, DNS records and accounts.** ASD: decommissioning should trigger review of related firewall rules and network objects.
:::

## Prove it

::: checklist
- **Show the register: every legacy server has an owner, compensating controls and a decommission date.** No server without all three (ISM-1809).
- **Test real reachability, not the design.** From a user subnet and from another server, RDP, SMB and WinRM must fail; only the jump server succeeds. ASD: assess actual communication paths.
- **Check configuration against the CIS benchmark (Microsoft Defender Vulnerability Management baselines assessment).** CIS for Windows Server 2008 R2 and later. Needs Defender Vulnerability Management Standalone or the add-on; not supported on 2012 R2 with Dynamic Fair Share Scheduling on.
:::

## Product checklists

- [Windows Server](microsoft-windows-server.html#harden) — Baseline and admin access for replacement servers
- [Hyper-V](microsoft-hyper-v.html#harden) — Host hardening where legacy guests still run
- [Microsoft Defender for Endpoint](microsoft-defender-endpoint.html#harden) — Tamper protection, ASR rules, EDR in block mode
- [Firewalls (Secure Firewall, ASA and Management Center)](cisco-firewall.html#harden) — Deny by default, outbound filtering, rule hygiene
- [Next-generation firewalls (PAN-OS on PA-Series and VM-Series)](paloalto-ngfw.html#harden) — App-ID rules, Zone Protection, threat prevention profiles
- [End-of-life hardware and software review](discover-end-of-life.html) — Finding every unsupported system

::: sources
**Sources:** [Windows Server 2012 R2 - Microsoft Lifecycle](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2012-r2) · [Windows Server 2012 - Microsoft Lifecycle](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2012) · [Lifecycle FAQ: Extended Security Updates](https://learn.microsoft.com/en-us/lifecycle/faq/extended-security-updates) · [Plan your Windows Server upgrade path](https://learn.microsoft.com/en-us/windows-server/get-started/install-upgrade-migrate) · [Minimum requirements for Microsoft Defender for Endpoint](https://learn.microsoft.com/en-us/defender-endpoint/minimum-requirements) · [Requirements to use AppLocker](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/app-control-for-business/applocker/requirements-to-use-applocker) · [Defender Vulnerability Management: security baselines assessment](https://learn.microsoft.com/en-us/defender-vulnerability-management/tvm-security-baselines) · [ASD: Managing the risks of legacy IT: practitioner guidance](https://www.cyber.gov.au/publication/managing-the-risks-of-legacy-it-practitioner-guidance) · [ASD: Network segmentation and segregation: anti-patterns](https://www.cyber.gov.au/publication/network-segmentation-and-segregation-anti-patterns) · [ASD: Essential Eight maturity model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) · [ISM: Guidelines for system management](https://www.cyber.gov.au/ism/latest/guidelines-for-system-management) · [ISM: Guidelines for system hardening](https://www.cyber.gov.au/ism/latest/guidelines-for-system-hardening) · [ISM: Guidelines for networking](https://www.cyber.gov.au/ism/latest/guidelines-for-networking)
:::
