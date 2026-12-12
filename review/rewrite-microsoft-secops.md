# Rewrite log: Microsoft SecOps product pages (2026-12-12)

Condensed to the December 2026 page format (pilot: cisco-catalyst-standalone.md). Groups renamed: "Keep current and supported" / "Patch and lifecycle" → Patch, "Lock down administration" → Admin access, "Harden the configuration" → Hardening, "Monitor and detect" → Monitoring. Essential Eight mappings shortened to `(E8: …)`. Front matter, `::: sources` blocks and all link targets are unchanged (checked by diff). Every inline code token, number/date and bold setting name in the originals is still on the page (checked by diff). build.py was not run.

Originals backed up at /tmp/claude-1000/s/042437175325/scratchpad/orig/ (scratch, may be cleared).

## Control counts

| File | Before | After | Merged / removed |
|---|---|---|---|
| microsoft-defender-xdr.md | 22 | 22 | none |
| microsoft-defender-endpoint.md | 23 | 23 | none |
| microsoft-defender-office.md | 18 | 18 | none |
| microsoft-defender-identity.md | 17 | 17 | none |
| microsoft-sentinel.md | 20 | 20 | none |
| microsoft-purview.md | 16 | 16 | none |
| **Total** | **116** | **116** | |

No controls merged or removed. No two controls were true duplicates. XDR "Tag critical assets" and "Grant Secure Score access" both concern Exposure Management but are different actions.

## Content moved out of scope paragraphs, notes and warnings

- **Defender for Endpoint, `::: note` (tamper protection → configuration protection):** folded into the "Turn on tamper protection tenant-wide" control: preview status, Intune name **Configuration protection (Device)**, "use one, not both" and "check status before changing production policy".
- **Defender for Endpoint, scope:** "If you run another antivirus product, Defender Antivirus runs in passive mode and you rely on EDR in block mode" folded into the "EDR in block mode" control.
- **Defender for Office 365, scope:** "CISA replaced the SCuBA Defender baseline with the Security Suite baseline (ScubaGear v2.0.0); cites the Exchange Online baseline too" moved into the "Re-run ScubaGear" control. The scope keeps the EOP rename and the EOP vs Defender for Office 365 feature split, so it is two sentences rather than one line.
- **Sentinel `::: warning`:** shortened. It keeps 31 March 2027, Defender-portal-only, existing redirects, no extra cost, logs staying in the Log Analytics workspace, and the alert correlation, automation rules and API changes.
- **Sentinel and XDR scopes:** generic SIEM and portal descriptions condensed; no facts dropped.

## Explanatory sentences cut (not controls)

- XDR: why to classify alerts ("Microsoft uses classifications to improve detection quality…").
- Defender for Endpoint: "Defender can't make up for an OS that no longer gets security fixes" and "MMA-based onboarding offers far fewer features". The MMA point is now implied by the control "Onboard … with the modern unified solution, not MMA".
- Defender for Office 365: "Strict quarantines more spam and bulk mail" and "attackers use forwarding to take copies of a compromised user's mail".
- Defender for Identity: "One unmonitored DC is enough for an attacker to work unseen" (already stated in the scope) and "because each one silently removes detections".

## Added items (need expert review)

All 9 items are on microsoft-defender-endpoint.md or microsoft-purview.md.

**Exact ASR rule names (7), Defender for Endpoint, Hardening.** The original described these rules but didn't name them. Evidence: [ASR rules reference](https://learn.microsoft.com/en-us/defender-endpoint/attack-surface-reduction-rules-reference) (fetched 2026-12-12, page updated 2026-12-05). The names are copied verbatim from the page's "Microsoft Intune name" fields.

1. Block abuse of exploited vulnerable signed drivers (Device)
2. Block credential stealing from the Windows local security authority subsystem
3. Block persistence through WMI event subscription
4. Block all Office applications from creating child processes
5. Block Adobe Reader from creating child processes
6. Block Office applications from creating executable content
7. Block Office applications from injecting code into other processes

The same page lists rules 1–3 under "Standard protection rules". It also confirms that the LSASS rule isn't required where LSA protection is on.

**Commands (2), Purview.**

8. **`Set-Mailbox -Identity <mailbox> -DefaultAuditSet Admin,Delegate,Owner`** (Purview, "Keep the default mailbox audit actions"). The original gave only the parameter. Evidence: [Manage mailbox auditing](https://learn.microsoft.com/en-us/purview/audit-mailboxes), section "Restore the default mailbox actions", which shows `Set-Mailbox -Identity mark@contoso.onmicrosoft.com -DefaultAuditSet Admin,Delegate,Owner`.
9. **`Set-MailboxAuditBypassAssociation -Identity <user> -AuditByPassEnabled $false`** (Purview, "Remove mailbox audit bypass"). The same page shows the `-AuditByPassEnabled $true` form for adding a bypass and `Get-MailboxAuditBypassAssociation -Identity <MailboxIdentity> | Format-List AuditByPassEnabled` for checking. The `$false` form is the inverse and isn't shown verbatim on the page.

## Possible errors in the original (flagged, not fixed)

1. **XDR, Patch:** "Automatic attack disruption and threat analytics need Defender for Endpoint Plan 2", plus the "(Defender for Endpoint P2)" tag on the threat analytics control. This may overstate the requirement. My understanding is that threat analytics is available with any Defender XDR workload licence (e.g. Defender for Office 365 P2 or Defender for Identity), and attack disruption depends on whichever workloads you have. Check against the [Defender XDR prerequisites](https://learn.microsoft.com/en-us/defender-xdr/prerequisites).
2. **Defender for Endpoint, scope:** says "with notes for macOS and Linux", but the page has no macOS or Linux content. Either add the notes or drop the phrase.
3. **Defender for Endpoint, `DisableLocalAdminMerge`:** "tamper protection through Intune requires it". My recollection is that `DisableLocalAdminMerge` is a requirement for tamper protection *to protect exclusions*, not for managing tamper protection through Intune in general. Check against the [Tamper protection overview](https://learn.microsoft.com/en-us/defender-endpoint/tamper-protection-overview).
4. **Defender for Endpoint, ASR licence tags "(Defender for Endpoint P1)":** the ASR reference says ASR rules are a Defender Antivirus feature on any Windows edition. Defender for Endpoint adds central management, reporting and alerting. The P1 tag is defensible for managed deployment but could be read as "the rule needs P1". Consider wording such as "(managed with Defender for Endpoint P1)".
5. **Purview, "SCuBA: 3 months searchable, 12 months retrievable":** I couldn't confirm this wording. SCuBA audit-retention policies have historically cited OMB M-21-31 (12 months active, 18 months cold storage). Re-check against the Security Suite baseline.
6. **Purview, "Not on by default in Business Basic, Standard or Premium tenants":** lower confidence. The current "Turn auditing on or off" page should be re-read to confirm it still makes this distinction.
