# Palo Alto product pages: terse-format rewrite log (2026-12-12)

Scope: the 7 `guide/content/products/paloalto-*.md` pages, rewritten in place to the December 2026 page format (pilot: `cisco-catalyst-standalone.md`). Front matter unchanged. build.py not run.

Checks run after the rewrite, against the pre-rewrite build in `guide/site/*.html` (built 18:35, still the original content):
- Every link target in the original pages is still present in the rewritten pages (no link removed or retargeted).
- Every token containing a digit in the original pages (dates, versions, models, limits) is still present.

## Control counts

| File | Before | After | Merged | Removed |
|---|---|---|---|---|
| paloalto-ngfw.md | 28 | 28 | 0 | 0 |
| paloalto-panorama.md | 18 | 18 | 0 | 0 |
| paloalto-globalprotect.md | 20 | 20 | 0 | 0 |
| paloalto-prisma-access.md | 24 | 24 | 0 | 0 |
| paloalto-prisma-sdwan.md | 24 | 24 | 0 | 0 |
| paloalto-cortex-xdr.md | 28 | 28 | 0 | 0 |
| paloalto-cortex-cloud.md | 21 | 21 | 0 | 0 |
| **Total** | **163** | **163** | **0** | **0** |

No controls were merged or removed. I found no true duplicates. Near-overlaps were kept separate because each has its own action:
- SD-WAN "Move every ION off end-of-life releases" and "Monthly: check the Devices page".
- Prisma Access "Review every push in Config Version Snapshots" and "Save a named snapshot".
- Cortex Cloud "Forward issues and management audit logs" and "Review management audit logs".

### Group changes
- All pages: "Patch and lifecycle" / "Keep current and supported" became **Patch**; "Lock down administration" became **Admin access** (NGFW: **Management access**); "Harden the configuration" became **Hardening**; "Monitor and detect" became **Monitoring**.
- GlobalProtect: "Patch and exposure" became **Patch**. Two exposure controls moved from it to **Hardening**: "Disable the portal login page" and "Clientless VPN for one trusted app only". "Authenticate users" became **User authentication**, because it covers VPN users rather than admins.
- Cortex Cloud: the scope paragraph's "both tenants run in parallel during the move" was folded into the "Plan and date your move from Prisma Cloud" control.

### Text cut (reasons only, no facts)
Removed "why" sentences, for example: Palo Alto's advisory wording on permitted IPs, "keep backups off the firewall" rationale, the Zone Protection description, "a compromise of either is a compromise of your whole firewall estate", and "Content (detection rules and logic)". Where a reason is itself action-relevant, it was kept in short form: HA1 encryption is "especially when not directly connected"; Clientless VPN "bypasses Same Origin Policy"; a leaked client secret "works without MFA"; automation rules "run as system with full scope".

Formatting only: in the Cortex pages, bold menu paths (`**Settings** > **Configurations**`) became backtick paths (`Settings > Configurations`), and setting names became plain text. Month names are abbreviated (31 Mar 2027), as on the Cisco pilot.

## Items added (need expert review)

No CLI commands, menu paths or facts were added. Three small editorial additions:
1. **paloalto-panorama.md scope:** added a link to the existing [firewall](paloalto-ngfw.html) page. The original sentence said "the firewall controls for patching, management access and authentication apply to it too", with no link. Evidence: the page exists in `content/products/`.
2. **paloalto-ngfw.md, "No management on internet-facing or untrusted interfaces":** the link text changed from "CVE-2024-0012 advisory" to "advisory". The target is unchanged. Reason: STYLE.md says no CVE numbers in checklists. The CVE number remains in the URL.
3. **paloalto-cortex-xdr.md scope:** "from the Enterprise tier" became "Enterprise tier and up". Check this matches the XSIAM tiering. If only the Enterprise tier qualifies, revert to the original wording.

## Possible issues in the original (flagged, not fixed)

1. **Old best-practice doc versions in sources (NGFW, Panorama).** "Administrative Access Best Practices" and "Best Practices for Managing Firewalls with Panorama" link to `/best-practices/10-1/…`. PAN-OS 10.1 is past end of life, as the NGFW page itself says. Check whether a current (11.x/12.x or versionless) URL exists.
2. **Essential Eight mappings on logging controls.** NGFW and Panorama log forwarding map to "restrict administrative privileges", and GlobalProtect log forwarding maps to "multi-factor authentication". These are defensible, because ML2/ML3 require logging privileged access and MFA events. But they read oddly as a bare `(E8: …)` tag. Consider whether a reviewer wants them kept.
3. **Prisma Access "Default DH is group 2".** This came from the original ("the default is group 2"). It depends on which IKE crypto profile or branch device type template is meant. Confirm it is the Strata Cloud Manager default for remote network and service connection tunnels.
4. **Cortex XDR "keep everyone else SSO-only by withholding the Cortex User role in Cortex Gateway".** This is carried over unchanged. The mechanism (Cortex User role controlling non-SSO login) is worth confirming against the current "Authenticate users using SSO" page.
5. **Panorama "M-200 and M-600 stop at PAN-OS 11.2".** This is carried over unchanged. Hardware EoL (15 Feb 2029) is after the general 11.2 end date (31 Aug 2027, per the NGFW page). The NGFW page says last-supported releases stay supported on such hardware until hardware EoL, but the Panorama page doesn't say so. Confirm the same rule applies to M-Series, and consider stating it.
6. **NGFW 2026 KEV list and GlobalProtect warning.** These are correct as written as far as I can tell. They are long for a "one-line" warning. I condensed them but kept every month and flaw type.
