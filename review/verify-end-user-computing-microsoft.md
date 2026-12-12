# Fact-check: end-user-computing-microsoft.md

Checked on 2026-12-12 against live pages on Microsoft Learn, Microsoft Support, Tech Community, microsoft.com, cyber.gov.au and blueprint.asd.gov.au. The file `guide/content/end-user-computing-microsoft.md` was edited in place. No headings, anchors, front matter or internal links were changed.

About 120 specific claims were checked. 19 edits were made. None of the claims were outright fabricated. Most of the fixes tighten wording that went further than the source, correct licence packaging, or fix wrong detail in AVD and Windows 365.

## Changes

1. **Licensing table: Intune Plan 2, Remote Help and Advanced Analytics row**
   - Old: "also sold as Intune Plan 2 or the Intune Suite"
   - New: "otherwise sold as separate add-ons or in the Intune Suite"
   - Reason: Remote Help and Advanced Analytics aren't part of Intune Plan 2. Each is its own add-on or comes in the Intune Suite. The old wording implied Plan 2 includes them. The July 2026 inclusion in E3 and E5 is correct.
   - Evidence:
     - https://www.microsoft.com/en-us/security/business/microsoft-intune-pricing
     - https://learn.microsoft.com/en-us/intune/fundamentals/advanced-capabilities
     - https://techcommunity.microsoft.com/blog/microsoftintuneblog/microsoft-365-adds-advanced-microsoft-intune-solutions-at-scale/4474272

2. **Windows 11 sources: ASD guide date**
   - Old: "(ASD, January 2026)"
   - New: "(ASD, September 2025)"
   - Reason: The current edition is "Hardening Microsoft Windows 11 workstations (September 2025)". 23 Jan 2026 is only the page's "Last reviewed" date.
   - Evidence: https://www.cyber.gov.au/business-government/protecting-devices-systems/hardening-systems-applications/system-hardening/hardening-microsoft-windows-11-workstations

3. **BitLocker bullet**
   - Old: "ASD's January 2026 guide accepts the XTS-AES 128-bit default."
   - New: "ASD's guide accepts the XTS-AES 128-bit default."
   - Reason: Same date error as change 2. The setting itself is correct.
   - Evidence: as change 2.

4. **LAPS bullet**
   - Old: "Legacy Microsoft LAPS is deprecated, and Windows 11 23H2 and later block its installer."
   - New: "Legacy Microsoft LAPS is deprecated from Windows 11 23H2, and newer Windows versions block its installer."
   - Reason: Microsoft says legacy LAPS is "deprecated as of Windows 11 23H2 and later. Newer OS versions block installation". It doesn't say that 23H2 itself blocks the installer.
   - Evidence: https://learn.microsoft.com/en-us/windows-server/identity/laps/laps-overview

5. **Administrator protection bullet: availability**
   - Old: "It became generally available in August 2026"
   - New: "It became available, off by default, in the August 2026 update"
   - Reason: Microsoft says it "is now available with KB5120998" (August 2026) and "The feature is off by default". It doesn't use the term "generally available".
   - Evidence: https://learn.microsoft.com/en-us/windows/security/application-security/application-control/administrator-protection/

6. **Administrator protection bullet: LAPS**
   - Old: "Test it against your LAPS deployment before you roll it out."
   - New: "Test it before you roll it out, and keep devices managed with Windows LAPS on `Legacy Admin Approval Mode` until Microsoft removes that limit."
   - Reason: Microsoft lists devices "managed with Local Administrator Password Solution (LAPS)" under "When not to enable this feature". This page recommends Windows LAPS on every device, and the October 2026 baselines turn Administrator protection on. "Test it" understated the conflict. The setting value comes from the same page.
   - Evidence: as change 5.

7. **Security baselines bullet**
   - Old: "Where they conflict, ASD's Essential Eight says the most restrictive guidance wins"
   - New: "For browsers, Office and PDF software, Essential Eight ML2 says the most restrictive of ASD and vendor guidance wins where they conflict"
   - Reason: The Essential Eight rule covers only web browsers, office productivity suites and PDF software, from ML2. It doesn't cover Windows baselines in general.
   - Evidence: https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model

8. **Local admin bullet**
   - Old: "as ASD's guide requires"
   - New: "as ASD's guide recommends and the Essential Eight requires from ML1"
   - Reason: The Windows 11 guide says privileged accounts "should have external web and email access blocked", which is a recommendation. The requirement is Essential Eight ML1: "Privileged user accounts (excluding those explicitly authorised to access online services) are prevented from accessing the internet, email and web services."
   - Evidence: ASD Windows 11 guide (change 2) and the Essential Eight maturity model (change 7).

9. **AVD intro: shared responsibility**
   - Old: "Microsoft runs the gateway, broker and physical hosts. You are responsible for identity, the session host operating system, deployment configuration and network controls."
   - New: "Microsoft runs the virtualisation control plane and the physical hosts, network and datacentre. You are responsible for identity, user devices, app security, the session host operating system, deployment configuration and network controls."
   - Reason: These are the rows of Microsoft's shared-responsibility table. The table doesn't name a gateway or broker, and the customer also owns user devices and app security.
   - Evidence: https://learn.microsoft.com/en-us/azure/virtual-desktop/security-recommendations

10. **AVD monitor: Azure Monitor agent**
    - Old: "After a session host update, reinstall the Azure Monitor agent through Azure Policy, because the update doesn't add it."
    - New: "If you use Azure Virtual Desktop Insights, add the Azure Monitor agent back after a session host update, for example through Azure Policy, because the update doesn't install it."
    - Reason: Microsoft says the agent "isn't automatically installed" and that you "can" use Azure Policy, in the context of AVD Insights. Azure Policy is one option, not the required method.
    - Evidence: https://learn.microsoft.com/en-us/azure/virtual-desktop/session-host-update

11. **Screen capture protection: mobile and web clients**
    - Old: "For iOS, Android and web users, also apply an Intune app protection policy that blocks screen capture, and a Conditional Access policy that requires an app protection policy."
    - New: The same requirement for iOS and Android, plus "Web client users need Microsoft Edge for Business with its own app protection and Conditional Access setup."
    - Reason: The web client works only through Edge for Business. Its app protection setting is a cut/copy/paste restriction rather than a screen-capture block, and its Conditional Access policy differs.
    - Evidence: https://learn.microsoft.com/en-us/azure/virtual-desktop/screen-capture-protection

12. **Watermarking**
    - Old: "You need Azure Virtual Desktop Insights to look up the connection ID."
    - New: "Look up the connection ID in Azure Virtual Desktop Insights or Log Analytics."
    - Reason: Microsoft also documents a Log Analytics query (`WVDConnections`) for looking up the ID.
    - Evidence: https://learn.microsoft.com/en-us/azure/virtual-desktop/watermarking

13. **Clipboard value**
    - Old: "to plain text only"
    - New: "to `Allow plain text`"
    - Reason: This is the exact option name in the policy.
    - Evidence: https://learn.microsoft.com/en-us/azure/virtual-desktop/clipboard-transfer-direction-data-types

14. **Sign-in frequency**
    - Old: "Use the same frequency on both policies."
    - New: "Align the frequency across your virtual desktop policies."
    - Reason: The page isn't consistent here. One part says "Match or exceed Policy 1", and the troubleshooting section says "Align sign-in frequency across both policies". The new wording follows the troubleshooting section. The claim that "Every time" works only on Windows Cloud Login is correct.
    - Evidence: https://learn.microsoft.com/en-us/azure/virtual-desktop/set-up-mfa

15. **Entra sign-in logs check**
    - Old: "Each connection should show the Azure Virtual Desktop and Windows Cloud Login apps succeeding"
    - New: "With single sign-on on, a connection should show both the Azure Virtual Desktop and Windows Cloud Login sign-ins succeeding"
    - Reason: The Windows Cloud Login sign-in appears only when single sign-on is enabled.
    - Evidence: as change 14.

16. **Licensing table: Azure Virtual Desktop access row**
    - Change: Added "Student Use Benefit". "Lets users connect" became "Lets internal users connect".
    - Reason: Microsoft's list includes Student Use Benefit. These licences cover internal users only, and external commercial users need per-user access pricing.
    - Evidence: https://learn.microsoft.com/en-us/azure/virtual-desktop/licensing

17. **AVD sources**
    - Change: Added [Licensing Azure Virtual Desktop](https://learn.microsoft.com/en-us/azure/virtual-desktop/licensing).
    - Reason: It supports the licence row in change 16.

18. **Intune compliance bullet: added omission**
    - Added: "Cloud PCs don't support BitLocker, so exclude them from the BitLocker requirement."
    - Reason: The bullet requires `Require BitLocker`, and the page applies the Intune checklist to Cloud PCs. Without this exclusion, every Cloud PC would be non-compliant and blocked by compliant-device Conditional Access. Microsoft says: "Cloud PCs don't support BitLocker. We recommend excluding this setting from compliance policies targeting Cloud PCs."
    - Evidence: https://learn.microsoft.com/en-us/windows-365/enterprise/security

19. **Intune sources**
    - Change: Added [Overview of security concepts in Windows 365](https://learn.microsoft.com/en-us/windows-365/enterprise/security).
    - Reason: It supports change 18.

## Confirmed claims

### Lifecycle and dates
- **Windows 10:** end of support was 14 Oct 2025. ESU needs version 22H2, is paid per device, and runs for up to three years for organisations. It's free for Windows 10 VMs in Windows 365 and AVD. Source: [Extended Security Updates for Windows 10](https://learn.microsoft.com/en-us/windows/whats-new/extended-security-updates).
- **Windows 11 servicing:** 24H2 Home/Pro has reached end of updates. 24H2 Enterprise/Education ends 2027-10-12. 25H2 Enterprise ends 2028-10-10. 26H2 (GA 2026-09-29) Enterprise ends 2029-10-09. Source: [Windows 11 release information](https://learn.microsoft.com/en-us/windows/release-health/windows11-release-information).
- **Office LTSC 2021:** support ended 13/14 Oct 2026. Source: [Office LTSC 2021 lifecycle](https://learn.microsoft.com/en-us/lifecycle/products/office-ltsc-2021).
- **Secure Boot certificates** ([KB5062710](https://support.microsoft.com/help/5062710)):
  - KEK CA 2011 expired 24 Jun 2026 and UEFI CA 2011 expired 27 Jun 2026.
  - Windows Production PCA 2011 expired 19 Oct 2026.
  - Devices still boot but miss new early-boot protections.
  - Both DB and KEK need updating, and OEM firmware updates are needed where required.
- **Microsoft 365 Apps channels:** from Version 2606 (July 2026), Semi-Annual Enterprise Channel gets the same updates as Monthly Enterprise Channel. Each Monthly Enterprise Channel version is supported for three months. Sources: [unified update channels](https://learn.microsoft.com/microsoft-365-apps/updates/unified-update-channels) and [update channels overview](https://learn.microsoft.com/en-us/microsoft-365-apps/updates/overview-update-channels).
- **PowerShell 2.0:** removed from Windows 11 24H2 starting August 2025. Source: [KB5065506](https://support.microsoft.com/help/5065506).

### Essential Eight (November 2023 model, still current)
- Same maturity level across all eight strategies before moving higher.
- **Patch operating systems:**
  - ML1: unsupported OS replaced. Workstations patched within one month. Scanner runs fortnightly for workstation OS.
  - ML3: latest or previous OS release. 48 hours when critical or exploited. Drivers and firmware included.
- **Patch applications:**
  - ML1: office suites, browsers, email clients, PDF software and security products patched within two weeks and scanned weekly. Unsupported versions removed.
  - ML3: 48 hours when critical or exploited.
- **Application control:**
  - ML2: Microsoft's recommended application blocklist, annual ruleset validation, and central logging of allowed and blocked events, with event logs protected.
  - ML3: vulnerable driver blocklist.
- **Restrict administrative privileges:**
  - ML2: local admin credentials long, unique, unpredictable and managed.
  - ML3: just-in-time administration, Credential Guard, Remote Credential Guard and LSA protection.
- **User application hardening:**
  - ML2: PowerShell module logging, script block logging and transcription centrally logged. Command line process creation events centrally logged.
  - ML3: .NET Framework 3.5 disabled, PowerShell 2.0 disabled or removed, Constrained Language Mode.
- **Office macros:**
  - ML1: disabled for users without a need, and blocked in files from the internet.
  - ML2: Win32 API calls blocked.
  - ML3: V3 signatures.

### ASD hardening guides
- **Windows 11 guide:**
  - LAPS: `Enable password encryption`, `Password Length` 30, `Password Age (Days)` 365.
  - `Apply UAC restrictions to local accounts on network logons` (MS Security Guide).
  - UAC prompts: `Prompt for credentials on the secure desktop` for admins, `Automatically deny elevation requests` for standard users.
  - VBS and Credential Guard "Enabled with UEFI lock". LSASS "Enabled with UEFI Lock". WDigest disabled.
  - Kernel DMA `Block All`. XTS-AES 128-bit (default). `Do not enable BitLocker until recovery information is stored`.
  - Secure Boot and Measured Boot are high priorities. TPM 1.2 is excluded for Windows Hello for Business.
  - PowerShell logging settings, and `Allow only signed scripts`.
  - `Include command line in process creation events`.
  - The latest Windows 11 version.
  - The Office and Adobe Reader ASR rules, including `Block Win32 API calls from Office macros`.
- **Office guide:** `PackagerPrompt` = 2. `Turn off trusted documents`. Latest supported Office.
- **Macros publication (November 2023):** `Disable all without notification`, `Disable all except digitally signed macros`, `Block macros from running in Office files from the Internet`, `Macro Runtime Scan Scope` = `Enable for all documents`, and `Only trust VBA macros that use V3 signatures`.

### Microsoft (Windows)
- **Credential Guard:** on by default from 22H2 without UEFI lock. Needs Windows Enterprise E3/E5 or Education A3/A5, and isn't available in Pro.
- **App Control for Business:** works on Pro. Smart App Control "switches off within 48 hours for enterprise managed devices unless the user turns it on first". You can start from the Smart App Control example policy. Intune can act as a managed installer. Interactive PowerShell runs in Constrained Language Mode.
- **Windows LAPS:** free, with Entra backup on Entra ID Free.
- **Macro policies:** apply to Microsoft 365 Apps for enterprise only, not Microsoft 365 Apps for business.
- **Administrator protection:**
  - The baselines enable it from the October 2026 update.
  - Don't enable it on Cloud PCs, AVD hosts, Hyper-V devices or LAPS-managed devices.
  - Turn it off with `User Account Control: Configure type of Admin Approval Mode` set to `Legacy Admin Approval Mode`.

### Microsoft (Intune)
- **RBAC:**
  - Avoid Global Administrator and Intune Administrator for daily work.
  - The built-in role names are correct.
  - Don't scope with `Add all users` or `Add all devices`. Use scope tags.
  - PIM works for the Intune Administrator role or through PIM for Groups. Group-based elevation takes up to 15 minutes. PIM needs Entra ID P2 or Governance.
  - Monitor > `Admin permissions` and `Roles by permission`.
- **Multi Admin Approval:** the resource types listed are correct. Approvers must be in a security group directly assigned to a role. There's a deadlock warning for the Role policy. Actions are recorded in the audit logs.
- **Compliance:**
  - `Mark devices with no compliance policy assigned as` defaults to `Compliant`.
  - Validity period defaults to 30 days.
  - All the Windows compliance setting names are correct, and the machine risk score values include `Clear` and `Low`.
- **Enrolment restrictions:** personal Windows devices can be blocked. Corporate methods (Autopilot, GPO and co-management, provisioning packages, device enrollment manager) still work. Microsoft says "Enrollment restrictions are not security features".
- **Autopilot:** `User account type` set to `Administrator` adds the user to local Administrators.
- **ASD Blueprint update rings:** General Availability Channel, Microsoft product updates allowed, 0-day quality and feature deferrals, 10-day uninstall period, and expedited updates "within 48 hours".
- **Autopatch:** licensed by Business Premium, A3+, E3+ or F3. Covers Windows, Microsoft 365 Apps, Edge, Teams, drivers and firmware.
- **Hotpatch:**
  - Licences: Windows 11 Enterprise E3/E5, Microsoft 365 F3, Education A3/A5, Business Premium or Windows 365 Enterprise.
  - Needs 24H2 or later with VBS.
  - Baselines in January, April, July and October.
  - Setting: `When available, apply without restarting the device ("Hotpatch")` = `Allow`.
- **Security baselines:** current versions are Windows 26H2, Microsoft 365 Apps 2512 and Edge 139. Older profiles become read-only. Preview baselines aren't for production. The Defender for Endpoint baseline isn't recommended on VMs or VDI.
- **Cleanup rules:** 30 to 270 days. Cleanup only hides devices, so remove them from Entra separately.
- **Endpoint Privilege Management:** elevates through a virtual account. Automatic rules carry risk. Use `Elevate as current user` only when compatibility needs it. Unmanaged elevation reports are available. Licence: Microsoft 365 E5 from July 2026, the Intune Suite, or an add-on.

### Microsoft (AVD and Windows 365)
- Patch base images monthly.
- Session host update tests one host first, then runs in batches, and removes manual files, registry keys and certificates.
- MSTSC isn't supported for AVD.
- Screen capture protection and watermarking refuse unsupported clients.
- Conditional Access apps: Azure Virtual Desktop, Windows Cloud Login, and Windows 365. Exclude the Azure Resource Manager Provider app. Turn off per-user MFA.
- `Every time` sign-in frequency works only with Windows Cloud Login.
- A Conditional Access policy that targets Windows 365 affects admin portal sign-ins.
- Reverse connect needs no inbound ports. Use just-in-time VM access in Defender for Cloud.
- No admin rights for users, and use a personal host pool where they're needed. Multi-session admins can cross session boundaries.
- The screen capture protection GPO path and setting names are correct.
- Use `Enable watermarking`, not the deprecated setting. Watermarks don't apply to RemoteApp.
- The four `Do not allow ...` redirection GPO names are correct. Redirection GPOs apply only to hybrid-joined Cloud PCs. Hosts joined to Entra Domain Services can't be managed by Intune.
- RemoteApp isn't a security feature. Target App Control policies at devices.
- Trusted launch is the default security type.
- Windows 365 turns on Secure Boot, vTPM, HVCI and Credential Guard on Windows 11 gallery images.
- Lock idle sessions, set session time limits, and keep separate organisations on separate tenants and subscriptions.
- Defender for Endpoint: put the non-persistent VDI script in the golden image, don't onboard the image itself, and use one entry per desktop. The licence list matches the multi-session onboarding page.
- Turn on the Defender for Cloud enhanced features.

### Source links
Every source link was checked and opens the page its title names. These include the ASD guides, the Essential Eight, the Blueprint pages, the Windows, Intune and Autopilot pages, the AVD and Windows 365 pages, KB5062710 and the bypass-rules page.

## Not changed, but worth noting
- "Never give session hosts a public IP address or open inbound port 3389" is stronger than Microsoft's "we recommend you don't". I kept it as a hardening control.
- "Use confidential VMs for the most sensitive workloads" is the guide's own framing. Microsoft describes confidential VMs but doesn't say this.
- Possible addition for later: Microsoft recommends Token Protection on endpoints that run Windows App to connect to AVD. It isn't added because its licence and status weren't verified. Source: https://learn.microsoft.com/en-us/azure/virtual-desktop/security-recommendations
