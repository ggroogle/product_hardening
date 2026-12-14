---
title: Intune and ConfigMgr endpoint patching
pillar: patch
order: 2
practices: euc
vendors: microsoft
service: Intune and ConfigMgr endpoint patching
---

Rings, deadlines and reporting that keep Windows, Microsoft 365 Apps, browsers and third-party apps on every endpoint inside Essential Eight timeframes.

## Own it

::: checklist
- **Deploy a central patching platform for every Windows endpoint (Windows Autopatch, or Intune Windows update policies), plus one for third-party apps.** Autopatch: Business Premium, A3+, E3+ or F3. Third-party apps: Enterprise App Management (add-on or Intune Suite, or Microsoft 365 E5 as it rolls out) or Configuration Manager third-party update catalogs. Microsoft recommends Intune for Windows 10 and 11; Azure Update Manager doesn't patch them. Enrol 100% of endpoints and measure it. ISM-0298: a centralised and managed approach that confirms patches applied. (E8: patch applications; patch operating systems)
- **Name owners for Windows, Microsoft 365 Apps, browsers and third-party apps.** One accountable owner per update stream; ASD: define responsibilities for everyone involved in patching.
- **Give each update stream one authority (ConfigMgr co-management).** Move the `Windows Update policies` and `Office Click-to-Run apps` workloads to Intune, and set ConfigMgr client setting Software Updates to `No`, before using Windows Autopatch.
- **Keep a live software inventory of every endpoint.** Defender Vulnerability Management software inventory (Defender for Endpoint P2); tags `EOS software`, `EOS versions` and `Upcoming EOS versions` for Windows products. (E8: patch applications)
:::

## Cadence and triggers

::: checklist
- **Exploited against you (detected or suspected): mitigate within 1 hour and remediate within 24 hours (ISM).** Working exploit: 4 hours and 24 hours for high-risk applications, 24 and 48 for other endpoint software. Mitigation clocks start when you knew, or should have known; remediation clocks at the later of that and fix availability (ISM-2178 to ISM-2182). The Essential Eight 48 hours (ML3) is the minimum baseline. ISM-2183, ISM-2185, ISM-2186 (December 2026). (E8: patch applications; patch operating systems)
- **Windows: patch within one month; scan fortnightly.** ML3: 48 hours if critical or exploited, and the same for drivers and firmware. (E8: patch operating systems)
- **Office, browsers and extensions, email clients, PDF software, security products: patch within two weeks; scan weekly.** ML3: 48 hours if critical or exploited. (E8: patch applications)
- **Other applications: patch within one month; scan fortnightly.** ML2 and ML3. (E8: patch applications)
- **Set out-of-band security updates to automatic approval (Windows Autopatch quality update policy).** Only monthly security updates default to automatic; out-of-band and preview releases default to manual. Exploited flaws: [Current threats](current-threats-microsoft.html#end-user-computing).
- **Plan the annual feature update.** Released in the second half of each year; Enterprise and Education versions get 36 months. Supported versions: [Windows 11](microsoft-windows-11.html#patch). (E8: patch operating systems)
:::

## Do it

::: checklist
- **Deploy in rings mapped to Entra groups (Windows Autopatch groups; Business Premium, A3+, E3+ or F3).** Covers Windows quality, feature, driver and firmware updates, Microsoft 365 Apps, Edge and Teams.
- **Keep quality update deferrals under three days; deadline 0 or 1 day; grace period 1 or 2 days.** Intune update ring: `Use deadline settings`, `Auto reboot before deadline` = `Yes`. Compliance date = release + deferral + deadline. (E8: patch operating systems)
- **Run the emergency path: expedite the fix (Intune expedited quality update policy).** Intune Plan 1 and a Windows licence with the Autopatch entitlement; Pro, Enterprise and Education, not LTSC. Hotpatch-eligible Windows 11 Enterprise 24H2+ devices install security fixes without a restart. Third-party apps: Enterprise App Catalog auto-update reaches all targeted devices at once. (E8: patch applications; patch operating systems)
- **Use a pre-approved emergency change for exploited or critical flaws, valid during change freezes.** No wait for the change board. ASD: keep patching through freezes.
- **Compress the rings for an exploited flaw: pilot, check, then every device inside the ISM remediation timeframe (24 hours if exploited against you).** Keep a standing pilot group. ASD: patch high-risk users' workstations before the rest.
- **Mitigate while the fix rolls out: within the hour if exploited against you.** Apply the workaround in the vendor advisory, uninstall or block the vulnerable app, or isolate exploited devices (Defender for Endpoint `Isolate device`, Plan 1 and Plan 2). Verify it works inside the same timeframe (ISM-2197), then check for compromise (ISM-2184).
- **Roll out feature updates in phases (Autopatch multi-phase release policies).** Feature update deadline 0–30 days; keep an uninstall period (2–60 days) for rollback.
- **Patch third-party apps on the same clock.** Intune Enterprise App Catalog apps with auto-update on a Required assignment, or ConfigMgr `Third-Party Software Update Catalogs` published to the SUP. Auto-update has no rings or rollback. (E8: patch applications)
- **Remove unsupported office suites, browsers, email clients, PDF software and security products.** Required from ML1; ML3 adds every other unsupported application. (E8: patch applications)
- **Have rollback ready before you need it, then resume.** Intune update ring `Uninstall` for the latest quality or feature update; `Pause` up to 35 days. Autopatch: pause a release; devices take up to eight hours to see it.
:::

## Prove it

::: checklist
- **Track platform coverage: endpoints enrolled and reporting, as a share of all devices.** Reconcile Intune and Autopatch device lists against Defender for Endpoint device discovery and Entra ID (ISM-1807, ISM-2171); chase unmanaged and stale devices. Target: 100%. (E8: patch applications; patch operating systems)
- **Work the Not up to Date list weekly (Windows Autopatch quality and feature update reports).** Remediate device alerts. Autopatch aims for at least 95% of Up to Date devices on the latest quality update.
- **Block access from devices below the current build (Intune compliance policy).** `Valid operating system builds` or `Minimum OS version`; noncompliant devices lose access through Conditional Access.
- **Scan for missing patches with a vulnerability scanner (Defender Vulnerability Management, Defender for Endpoint P2).** Weekly for office, browser, email, PDF and security software; fortnightly for the rest. Raise remediation requests with a due date through the Intune connection. (E8: patch applications; patch operating systems)
- **Measure time to patch per stream: hours for exploited flaws, days for the rest.** Exploited against you: time to mitigate from when you knew, and to remediate from when the fix was available or when you knew if later (ISM-2178 to ISM-2182), against 1 hour and 24 hours. Everything else: release to install against the Essential Eight timeframes. Report misses with an owner and a date.
:::

## Product checklists

- [Windows 11](microsoft-windows-11.html#patch) — Supported versions, Secure Boot certificates, Office channels
- [Microsoft Intune](microsoft-intune.html#patch) — ASD Blueprint rings, expedite, hotpatch, baselines
- [Microsoft Defender for Endpoint](microsoft-defender-endpoint.html#patch) — Sensor coverage and vulnerability data
- [Azure Virtual Desktop and Windows 365](microsoft-virtual-desktops.html#patch) — Session host images and patching
- [Patch and config automation](patch-automation.html) — Exceptions, dashboards and time-to-patch reporting

::: sources
**Sources:** [ASD: Essential Eight Maturity Model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) · [ASD: Patching applications and operating systems](https://www.cyber.gov.au/publication/patching-applications-and-operating-systems) · [ASD: ISM (December 2026), Guidelines for system management](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management) · [Manage Windows quality updates (expedite, hotpatch)](https://learn.microsoft.com/en-us/intune/device-updates/windows/manage-quality-updates) · [Azure Update Manager FAQ (Windows 10 and 11)](https://learn.microsoft.com/en-us/azure/update-manager/update-manager-faq) · [Defender for Endpoint: isolate devices](https://learn.microsoft.com/en-us/defender-endpoint/respond-machine-alerts) · [Co-management workloads](https://learn.microsoft.com/en-us/intune/configmgr/comanage/workloads) · [What is Windows Autopatch?](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/overview/windows-autopatch-overview) · [Windows quality updates and .NET Framework updates (Autopatch)](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/manage/windows-autopatch-windows-quality-update-overview) · [Update rings policy settings](https://learn.microsoft.com/en-us/intune/device-updates/windows/ref-update-ring-settings) · [Manage Windows update ring policies](https://learn.microsoft.com/en-us/intune/device-updates/windows/manage-update-rings) · [Update release cycle for Windows clients](https://learn.microsoft.com/en-us/windows/deployment/update/release-cycle) · [Windows compliance settings in Microsoft Intune](https://learn.microsoft.com/en-us/intune/device-security/compliance/ref-windows-settings) · [Enterprise App Management](https://learn.microsoft.com/en-us/intune/app-management/deployment/enterprise-app-management) · [What's new in Microsoft Intune](https://learn.microsoft.com/en-us/intune/whats-new/) · [Third-party software updates in Configuration Manager](https://learn.microsoft.com/en-us/intune/configmgr/sum/deploy-use/third-party-software-updates) · [Remediate vulnerabilities with Defender Vulnerability Management](https://learn.microsoft.com/en-us/defender-vulnerability-management/tvm-remediation) · [End-of-support software in Defender Vulnerability Management](https://learn.microsoft.com/en-us/defender-vulnerability-management/tvm-end-of-support-software)
:::
