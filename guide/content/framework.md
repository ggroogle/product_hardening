---
title: How the framework works
description: Five steps you run continuously, not once: Discover, Prioritise, Patch, Harden, Validate. Every product page and capability checklist follows them.
---

## The loop {#loop}

1. **Discover: know what is exposed.** A live inventory of every asset, version and internet-facing service.
2. **Prioritise: rank by risk.** Match each new advisory and exploited vulnerability against that inventory, the same day.
3. **Patch: close known gaps.** From a central patching platform, through a pre-approved process: flaws exploited against you in hours (ISM: mitigate within 1 hour, remediate within 24 hours), everything else inside the ISM and Essential Eight timeframes.
4. **Harden: lock it down.** Apply a baseline, remove what you don't need, and watch for drift.
5. **Validate: test it, then watch it.** Prove the fix landed, test restores and controls, and monitor around the clock.

What Validate finds feeds straight back into Discover and Prioritise. The goal is a standing capability: when the next exploited flaw lands, you already know where it is, who fixes it, and how fast.

## Operating rhythm {#rhythm}

| Step | Runs | Trigger | Evidence it works |
|----|----------|--------|----------|
| Discover | Automated discovery at least daily, from inside and outside the network (ISM); at least fortnightly for the Essential Eight | New asset, cloud subscription, SaaS app or internet-facing service | Inventory coverage: every asset has an owner, version and exposure status |
| Prioritise | On every new CISA KEV entry or vendor critical advisory; vulnerability scans at the Essential Eight frequencies below (daily or weekly under the ISM) | Advisory or scan finding | Each advisory triaged against the inventory, with a decision and owner recorded |
| Patch | Monthly cycle from a central platform, plus an emergency path measured in hours | Fix released; exploited or critical flaw | Share of the estate on the fixed release within the timeframe; for exploited flaws, hours to mitigate (from awareness) and to remediate (from fix availability) |
| Harden | Baseline at build; drift watched continuously from a central drift and posture platform per platform family | New system, baseline change, failed check | Baseline compliance % per platform and the posture score trend; exceptions with owners and expiry dates |
| Validate | Monitoring 24/7; restore and DR tests on a schedule; vulnerability assessment and penetration test before deployment, before significant changes and at least every six months (ISM) | Alert, test schedule, change | Rescans confirm fixes; restore test results; incidents detected and contained |

## Essential Eight timeframes {#e8}

The Essential Eight sets the clock for Prioritise and Patch. Targets for Maturity Level Two unless stated.

| What | Scan for missing patches | Patch when critical or a working exploit exists | Patch otherwise |
|-----------|-----|------|-----|
| Internet-facing services and online services | Daily | 48 hours | 2 weeks |
| Office suites, web browsers, email clients, PDF software, security products | Weekly | 2 weeks (48 hours at ML3) | 2 weeks |
| Operating systems of internet-facing servers and network devices | Daily | 48 hours | 2 weeks |
| Operating systems of workstations, other servers and network devices | Fortnightly | 1 month (48 hours at ML3) | 1 month |
| Other applications | Fortnightly | 1 month | 1 month |
| Drivers and firmware (ML3 only) | Fortnightly | 48 hours | 1 month |

The ISM (December 2026) now sets much shorter vulnerability response timeframes than the Essential Eight: for example, mitigate within one hour and remediate within 24 hours when a flaw is exploited against you, and mitigate within four hours and remediate within 24 hours when a working exploit exists for an internet-facing asset ([ISM-2183 to ISM-2190](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management)). The Essential Eight maturity model (November 2023) hasn't changed.

Remove applications, operating systems and devices the vendor no longer supports. See [Current threats](current-threats-cisco.html) for exploited flaws and end-of-life dates.

::: sources
**Sources:** [ASD: Essential Eight Maturity Model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) · [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) · [ASD: Information security manual (December 2026)](https://www.cyber.gov.au/ism/2026-12) · [ASD: ISM December 2026 changes](https://www.cyber.gov.au/sites/default/files/2026-11/ISM%20December%202026%20changes%20%28December%202026%29.pdf)
:::
