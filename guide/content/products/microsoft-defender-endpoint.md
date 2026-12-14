---
title: Microsoft Defender for Endpoint
vendor: microsoft
practice: security
order: 24
---

Defender for Endpoint and Microsoft Defender Antivirus on Windows clients and servers. Most controls need Defender Antivirus in active mode. Windows 11 settings: [Windows 11 checklist](microsoft-windows-11.html).

## Discover

::: checklist
- **Identify internet-facing devices (Defender for Endpoint P2).** **Tags** column `internet facing` (Windows only; tag drops after 48 hours without new events). See [Attack surface and asset discovery](discover-attack-surface.html).
- **Discover network devices with authenticated scans (Defender for Endpoint P1 or P2).** **System** > **Settings** > **Device discovery** > **Authenticated scans** (read-only SNMP).
:::

## Prioritise

::: checklist
- **Rank exploited weaknesses first (Defender for Endpoint P2).** **Vulnerability management** > **Weaknesses**, **Threats** filter *Exploit is verified* and *Exploit is available*; match against CISA KEV the same day. See [Rapid Exposure Assessment](prioritise-rapid-exposure.html).
- **Prioritise internet-facing and critical devices (Defender for Endpoint P2).** Device inventory: `internet facing` tag and **Criticality level**; fix those devices' recommendations first. See [Vulnerability scanning and pen testing](prioritise-vuln-scanning.html).
- **Send each recommendation to its owner as a remediation request (Defender for Endpoint P2, Intune).** **Request remediation**; turn on **Microsoft Intune connection** in **Settings** > **Endpoints** > **General** > **Advanced features**.
:::

## Patch

::: checklist
- **Patch from a central platform: deploy Microsoft Intune endpoint security policies (Intune Plan 1 for enrolled devices; security settings management for servers and devices not enrolled, with a Defender for Endpoint licence).** Antivirus **Defender Update controls** set the channels; platform (KB4052623), engine and EDR sensor (KB5005292) updates come through Windows Update, WSUS or Configuration Manager; manage each device from one channel. See [Intune and ConfigMgr endpoint patching](patch-endpoints.html).
- **Patch exploited flaws in hours, not weeks.** Under a pre-approved emergency change, deploy a fixed Defender platform at once through Configuration Manager (**As soon as possible** deadline) or WSUS rather than waiting for the channel; for exploited Windows flaws, Intune expedited quality updates on clients (Intune Plan 1 and Windows Autopatch entitlement) and an Azure Update Manager one-time update on servers; within the hour isolate exposed devices (Plan 1 or 2), turn on the relevant ASR rules and apply Microsoft's documented workaround; roll back a bad platform with `MpCmdRun.exe -RevertPlatform`. E8 for Defender itself: two weeks; 48 hours at ML3 when critical or exploited. ISM: mitigate within 1 hour and remediate within 24 hours if exploitation against you is detected or suspected; 4 and 24 hours if a working exploit exists for an internet-facing asset; 24 and 48 hours for other assets ([ISM-2183 to ISM-2186](framework.html#e8)). (E8: patch applications)
- **Onboard every workstation and server (Defender for Endpoint).** Verify each in the device inventory and run a detection test. No sensor: no EDR, attack disruption or vulnerability data.
- **License servers separately (Defender for Servers or Defender for Endpoint for Servers).** Plan 1 and Plan 2 user licences don't cover servers. Microsoft recommends Defender for Servers Plan 2 for most organisations.
- **Onboard Windows Server 2012 R2 and 2016 with the modern unified solution, not MMA.** Approve KB5005292 so the sensor keeps updating.
- **Keep Defender Antivirus platform, engine and security intelligence current.** `Get-MpComputerStatus`: check `AMProductVersion` and `AMEngineVersion`. Versions older than N-2 are unsupported. Tamper protection, EDR in block mode and network protection have minimum platform versions.
- **Replace out-of-support operating systems.** Windows Server 2016 extended support ends 12 January 2027. (E8: patch operating systems)
- **Find missing patches with vulnerability management (Defender for Endpoint P2).** Security recommendations rank missing updates by exposure. (E8: patch applications; patch operating systems)
- **Stage Defender platform and engine updates in rings.** Select SDP channels (preview) before May 2027, when Microsoft starts using only them: **Validation Channel** (1% or less), **Release Channel - Early**, **- Fast**, **- Broad**; **Delayed Channel** (about 48 hours after Broad) only for critical infrastructure. Existing Preview/Staged/Broad policies map across. See [Patch and config automation](patch-automation.html).
:::

## Harden

### Admin access

::: checklist
- **Scope endpoint permissions with device groups and unified RBAC (Defender for Endpoint P1 or P2).** (E8: restrict administrative privileges)
- **Live response for named responder roles only.** Keep **Allow unsigned script execution in live response** off.
- **Use troubleshooting mode, not tamper protection off.** Lifts protection on one device for a limited time.
- **Turn on authenticated telemetry.** Stops attackers spoofing telemetry into your Defender dashboard.
- **Set `DisableLocalAdminMerge` to `true` on Intune-managed devices.** Local admin settings, such as their own exclusions, stop merging with managed policy. Tamper protection through Intune requires it.
:::

### Configuration

::: checklist
- **Turn on tamper protection tenant-wide (Defender for Endpoint).** **Settings** > **Endpoints** > **Advanced features**. Protects real-time, behaviour monitoring and cloud protection, and can protect exclusions. Configuration protection (preview; Intune shows **Configuration protection (Device)**) extends it to the whole Defender Antivirus configuration: use one or the other, not both, and check its status before changing production policy.
- **Turn on cloud-delivered protection on every device.** Tamper protection, EDR in block mode and several ASR rules depend on it.
- **Block the three standard protection ASR rules on every device (Defender for Endpoint P1).** **Block abuse of exploited vulnerable signed drivers (Device)**, **Block credential stealing from the Windows local security authority subsystem** (not needed where LSA protection is on), **Block persistence through WMI event subscription**.
- **Block Office and Adobe Reader child processes, executable content and code injection (Defender for Endpoint P1).** ASR rules **Block all Office applications from creating child processes**, **Block Adobe Reader from creating child processes**, **Block Office applications from creating executable content**, **Block Office applications from injecting code into other processes**. Audit mode first. (E8: user application hardening)
- **Block Win32 API calls from Office macros (Defender for Endpoint P1).** This ASR rule meets the Maturity Level Two macro requirement. (E8: restrict Microsoft Office macros)
- **Network protection in block mode (Defender for Endpoint P1).** Custom indicators and web content filtering only work outside Edge in block mode. Windows Server: also set `AllowNetworkProtectionOnWinServer`. Turn on **Convert warn verdict to block**.
- **EDR in block mode where another antivirus is primary (Defender for Endpoint P2).** Defender Antivirus then runs in passive mode, where ASR rules, network protection and indicators don't work; EDR in block mode remediates what the other product missed.
:::

### Drift and posture

::: checklist
- **Watch for drift from a central platform: deploy Defender Vulnerability Management security baselines assessment (Defender Vulnerability Management add-on or Standalone, or Defender for Servers P2).** **Vulnerability management** > **Baselines assessment**: a profile per OS from CIS or STIG benchmarks assesses device settings continuously and shows non-compliant devices and settings; advanced hunting `DeviceBaselineComplianceAssessment`. Microsoft notes benchmarks support Group Policy configurations, not Intune. See [Microsoft, Cisco and Palo Alto hardening baselines](harden-baselines.html).
- **Watch antivirus mode and update versions for drift (Defender for Endpoint).** **Reports** > **Device health and compliance** > **Microsoft Defender Antivirus health**: antivirus mode, engine, platform and security intelligence versions.
- **Give every baseline exception a justification and an expiry (Defender Vulnerability Management).** **Baselines assessment** > **Exceptions** > **Create**: justification and duration; excepted settings stop counting against compliance.
:::

## Validate

::: checklist
- **Keep device discovery in Standard mode (the default) and onboard what it finds.** Attack disruption needs it to contain devices. (E8: automated asset discovery at least fortnightly)
- **Review ASR audit events before switching rules to block.** `DeviceEvents`, `Asr...Audited` action types. Narrow exclusions for confirmed business needs only.
- **Alert on tampering attempts.** `DeviceEvents` action type `TamperingAttempt`. Act on the **Turn on Tamper Protection** security recommendation.
- **Watch network protection blocks.** Action type `ExploitGuardNetworkProtectionBlocked`. Disable QUIC and Encrypted Client Hello in non-Microsoft browsers so domain blocking works.
- **Check sensor health and onboarding status weekly.** Inactive or misconfigured sensors drop out of detection without warning.
- **Confirm remediation landed.** **Vulnerability management** > **Remediation**: **Completed by** *System confirmation*; exposure score recalculates daily (allow 24 hours). See [Vulnerability management as a service](validate-vmaas.html).
- **Run the detection test after each onboarding change or new device image.** Expect an alert within about 10 minutes. See [MDR and managed SOC](validate-mdr.html).
- **Re-validate the security posture on a schedule (Defender Vulnerability Management).** Review each baseline profile's compliance and top failing devices, and the exposure score; set and record a target; track the trend.
:::

::: sources
**Sources:** [Tamper protection overview](https://learn.microsoft.com/en-us/defender-endpoint/tamper-protection-overview) · [ASR rules reference](https://learn.microsoft.com/en-us/defender-endpoint/attack-surface-reduction-rules-reference) · [Endpoint detection and response in block mode](https://learn.microsoft.com/en-us/defender-endpoint/edr-in-block-mode) · [Use network protection to help prevent connections to malicious or suspicious sites](https://learn.microsoft.com/en-us/defender-endpoint/network-protection) · [Microsoft Defender for Endpoint device discovery overview](https://learn.microsoft.com/en-us/defender-endpoint/device-discovery) · [Configure Advanced Features in Microsoft Defender for Endpoint](https://learn.microsoft.com/en-us/defender-endpoint/advanced-features) · [Onboard servers to Microsoft Defender](https://learn.microsoft.com/en-us/defender-endpoint/onboard-server) · [Configuration protection in Microsoft Defender for Endpoint](https://learn.microsoft.com/en-us/defender-endpoint/secure-controlled-configuration) · [ASD Essential Eight maturity model](https://www.cyber.gov.au/publication/essential-eight-maturity-model)
· [Device inventory](https://learn.microsoft.com/en-us/defender-endpoint/machines-view-overview) · [Investigate internet-facing devices](https://learn.microsoft.com/en-us/defender-endpoint/internet-facing-devices) · [Set up authenticated network scans](https://learn.microsoft.com/en-us/defender-endpoint/network-devices) · [ASD: Essential Eight maturity model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) · [Vulnerabilities in my organisation (Weaknesses)](https://learn.microsoft.com/en-us/defender-vulnerability-management/tvm-weaknesses) · [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) · [Security recommendations](https://learn.microsoft.com/en-us/defender-vulnerability-management/tvm-security-recommendation) · [Remediate vulnerabilities](https://learn.microsoft.com/en-us/defender-vulnerability-management/tvm-remediation) · [Compare Defender Vulnerability Management plans](https://learn.microsoft.com/en-us/defender-vulnerability-management/defender-vulnerability-management-capabilities) · [Manage the gradual rollout of Defender updates](https://learn.microsoft.com/en-us/defender-endpoint/manage-gradual-rollout) · [Create a custom gradual rollout process for Defender updates](https://learn.microsoft.com/en-us/defender-endpoint/configure-updates) · [Security baselines assessment](https://learn.microsoft.com/en-us/defender-vulnerability-management/tvm-security-baselines) · [Exposure score](https://learn.microsoft.com/en-us/defender-vulnerability-management/tvm-exposure-score) · [Run a detection test](https://learn.microsoft.com/en-us/defender-endpoint/run-detection-test)
· [ASD: ISM Guidelines for system management (December 2026)](https://www.cyber.gov.au/ism/2026-12/guidelines-for-system-management) · [Defender for Endpoint security settings management](https://learn.microsoft.com/en-us/intune/device-security/microsoft-defender/security-settings-management) · [Microsoft Defender Antivirus security intelligence and product updates](https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-antivirus-updates) · [Manage Windows quality updates (Intune)](https://learn.microsoft.com/en-us/intune/device-updates/windows/manage-quality-updates) · [Manually deploy software updates (Configuration Manager)](https://learn.microsoft.com/en-us/intune/configmgr/sum/deploy-use/manually-deploy-software-updates) · [Azure Update Manager overview](https://learn.microsoft.com/en-us/azure/update-manager/overview) · [What is Windows Autopatch?](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/overview/windows-autopatch-overview)
· [Device health reporting](https://learn.microsoft.com/en-us/defender-endpoint/device-health-reports)
:::
