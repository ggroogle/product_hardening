---
title: Microsoft Defender for Endpoint
vendor: microsoft
practice: security
order: 24
---

Defender for Endpoint and Microsoft Defender Antivirus on Windows clients and servers, with notes for macOS and Linux. Most controls need Defender Antivirus in active mode. Windows 11 settings: [Windows 11 checklist](microsoft-windows-11.html).

## Patch

::: checklist
- **Onboard every workstation and server (Defender for Endpoint).** Verify each in the device inventory and run a detection test. No sensor: no EDR, attack disruption or vulnerability data.
- **License servers separately (Defender for Servers or Defender for Endpoint for Servers).** Plan 1 and Plan 2 user licences don't cover servers. Microsoft recommends Defender for Servers Plan 2 for most organisations.
- **Onboard Windows Server 2012 R2 and 2016 with the modern unified solution, not MMA.** Approve KB5005292 so the sensor keeps updating.
- **Keep Defender Antivirus platform, engine and security intelligence current.** `Get-MpComputerStatus`: check `AMProductVersion` and `AMEngineVersion`. Tamper protection, EDR in block mode and network protection have minimum platform versions.
- **Replace out-of-support operating systems.** Windows Server 2016 extended support ends 12 January 2027. (E8: patch operating systems)
- **Find missing patches with vulnerability management (Defender for Endpoint P2).** Security recommendations rank missing updates by exposure. (E8: patch applications; patch operating systems)
:::

## Admin access

::: checklist
- **Scope endpoint permissions with device groups and unified RBAC (Defender for Endpoint P1 or P2).** (E8: restrict administrative privileges)
- **Live response for named responder roles only.** Keep **Allow unsigned script execution in live response** off.
- **Use troubleshooting mode, not tamper protection off.** Lifts protection on one device for a limited time.
- **Turn on authenticated telemetry.** Stops attackers spoofing telemetry into your Defender dashboard.
- **Set `DisableLocalAdminMerge` to `true` on Intune-managed devices.** Local admin settings, such as their own exclusions, stop merging with managed policy. Tamper protection through Intune requires it.
:::

## Hardening

::: checklist
- **Turn on tamper protection tenant-wide (Defender for Endpoint).** **Settings** > **Endpoints** > **Advanced features**. Protects real-time, behaviour monitoring and cloud protection, and can protect exclusions. Configuration protection (preview; Intune shows **Configuration protection (Device)**) extends it to the whole Defender Antivirus configuration: use one or the other, not both, and check its status before changing production policy.
- **Turn on cloud-delivered protection on every device.** Tamper protection, EDR in block mode and several ASR rules depend on it.
- **Block the three standard protection ASR rules on every device (Defender for Endpoint P1).** **Block abuse of exploited vulnerable signed drivers (Device)**, **Block credential stealing from the Windows local security authority subsystem** (not needed where LSA protection is on), **Block persistence through WMI event subscription**.
- **Block Office and Adobe Reader child processes, executable content and code injection (Defender for Endpoint P1).** ASR rules **Block all Office applications from creating child processes**, **Block Adobe Reader from creating child processes**, **Block Office applications from creating executable content**, **Block Office applications from injecting code into other processes**. Audit mode first. (E8: user application hardening)
- **Block Win32 API calls from Office macros (Defender for Endpoint P1).** This ASR rule meets the Maturity Level Two macro requirement. (E8: restrict Microsoft Office macros)
- **Network protection in block mode (Defender for Endpoint P1).** Custom indicators and web content filtering only work outside Edge in block mode. Windows Server: also set `AllowNetworkProtectionOnWinServer`. Turn on **Convert warn verdict to block**.
- **EDR in block mode where another antivirus is primary (Defender for Endpoint P2).** Defender Antivirus then runs in passive mode, where ASR rules, network protection and indicators don't work; EDR in block mode remediates what the other product missed.
:::

## Monitoring

::: checklist
- **Keep device discovery in Standard mode (the default) and onboard what it finds.** Attack disruption needs it to contain devices. (E8: automated asset discovery at least fortnightly)
- **Review ASR audit events before switching rules to block.** `DeviceEvents`, `Asr...Audited` action types. Narrow exclusions for confirmed business needs only.
- **Alert on tampering attempts.** `DeviceEvents` action type `TamperingAttempt`. Act on the **Turn on Tamper Protection** security recommendation.
- **Watch network protection blocks.** Action type `ExploitGuardNetworkProtectionBlocked`. Disable QUIC and Encrypted Client Hello in non-Microsoft browsers so domain blocking works.
- **Check sensor health and onboarding status weekly.** Inactive or misconfigured sensors drop out of detection without warning.
:::

::: sources
**Sources:** [Tamper protection overview](https://learn.microsoft.com/en-us/defender-endpoint/tamper-protection-overview) · [ASR rules reference](https://learn.microsoft.com/en-us/defender-endpoint/attack-surface-reduction-rules-reference) · [Endpoint detection and response in block mode](https://learn.microsoft.com/en-us/defender-endpoint/edr-in-block-mode) · [Use network protection to help prevent connections to malicious or suspicious sites](https://learn.microsoft.com/en-us/defender-endpoint/network-protection) · [Microsoft Defender for Endpoint device discovery overview](https://learn.microsoft.com/en-us/defender-endpoint/device-discovery) · [Configure Advanced Features in Microsoft Defender for Endpoint](https://learn.microsoft.com/en-us/defender-endpoint/advanced-features) · [Onboard servers to Microsoft Defender](https://learn.microsoft.com/en-us/defender-endpoint/onboard-server) · [Configuration protection in Microsoft Defender for Endpoint](https://learn.microsoft.com/en-us/defender-endpoint/secure-controlled-configuration) · [ASD Essential Eight maturity model](https://www.cyber.gov.au/publication/essential-eight-maturity-model)
:::
