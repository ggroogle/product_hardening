# Internal consistency, gaps and wording findings

Checks that need no web sources: summary slides vs checklist slides, add-on tables vs each other, terminology, and wording that won't suit a public customer guide.

## Contradictions and inconsistencies

### [slide 23] "Disable posture checks on the default profiles" contradicts the rest of the slide
**Severity:** wording (revised after fact-check)
**Deck says:** CONTROL ACCESS: "Check device posture with ISE before granting access" … "Disable posture checks on the default profiles"
**Finding:** Updated after the fact-check: this is a real Cisco step (turn off HostScan on the unused default profiles so attackers can't consume headend resources), but its placement and wording make it read as the opposite. See findings-firewall-vpn.md.
**Suggested fix:** Move it next to the default-profile item and reword it as in findings-firewall-vpn.md.

### [slides 12, 16] Nexus Dashboard admin authentication differs between summary and checklist
**Severity:** inconsistency
**Deck says:** Slide 12: "Authenticate admins with TACACS+ and role-based access." Slide 16: "Sign admins in through LDAPS or OIDC with Duo MFA".
**Suggested fix:** Use one statement in both places, matching what Nexus Dashboard supports (Data Centre agent checking).

### [slides 4, 9] Naming of Catalyst switches in Meraki Dashboard
**Severity:** inconsistency
**Deck says:** Slide 2/4 "Catalyst Dashboard"; slide 9 title "Secure Every Catalyst Dashboard" but the content is about Catalyst switches managed or monitored in Meraki Dashboard.
**Finding:** Customers won't find a product called "Catalyst Dashboard". The slide title also says "every Catalyst Dashboard" but the content secures the *switches* in a Dashboard org.
**Suggested fix:** Rename the environment to the current Cisco term (Network agent checking), e.g. "Catalyst switches in Meraki Dashboard (cloud-managed / cloud-monitored)".

### [slides 27, 35] CUBE trusted list
**Severity:** inconsistency
**Deck says:** Slide 27 "Trust carrier addresses only on CUBE"; slide 35 "Keep the CUBE trusted list to carrier and CUCM IPs".
**Suggested fix:** Use slide 35's wording in both places (CUCM addresses also have to be trusted).

### [slides 4, 7] Standalone Catalyst summary misses checklist items
**Severity:** inconsistency (minor)
**Finding:** Summary rows are meant to be a subset, which is fine. But slide 4's Catalyst Center row says "Authenticate admins via ISE with role-based access" while slide 8 adds Duo MFA. The summaries for Catalyst Center and Nexus Dashboard leave out MFA, while the Meraki and Collaboration summaries include it.
**Suggested fix:** Mention MFA in every summary row that covers admin sign-in.

### [slides 5, 13, 20, 28] "Also protects" column
**Severity:** wording
**Finding:** Values are consistent across the four tables. But Live Protect on slide 5 lists "Data Centre" and on slide 13 lists "Networking", which only holds if Live Protect really covers both (products agent checking). Backup Assure appears in all four tables yet has no product page or explanation anywhere in the deck.
**Suggested fix:** In the guide, describe each add-on once in a shared "Security add-ons" chapter and reference it from each section, instead of four repeated tables.

### [slides 5, 7] Live Protect platform scope
**Severity:** inconsistency
**Deck says:** Slide 5: Live Protect shields "Smart Switches and 9800 controllers". Slides 4/7: apply Live Protect shields on every standalone Catalyst switch, including older models.
**Finding:** If Live Protect only runs on specific models or releases, the standalone checklist should say "where supported". (Products agent checking.)

### [slide 9] Contradiction about Dashboard and patching
**Severity:** wording
**Deck says:** "Schedule firmware upgrades for managed switches" and "Patch monitored switches on the CLI; Dashboard won't".
**Finding:** It's correct but terse. "Dashboard won't" is too casual for a public guide, and readers need the managed vs monitored distinction explained.
**Suggested fix:** "Monitored switches are not upgraded by Dashboard; patch them on the CLI or with Catalyst Center."

## Gaps

### [all sections] The add-on platforms themselves aren't hardened
**Severity:** gap
**Finding:** The deck tells customers to run admin access through ISE, Duo and Splunk, and backups through Backup Assure. Those systems then become the keys to everything, but there's no checklist for hardening ISE, Duo or Splunk themselves (admin MFA, patching, break-glass, backup).
**Suggested fix:** Add a short "Secure the security tools" checklist in the guide (ISE, Duo admin panel, Splunk, FMC already covered).

### [Network] Wireless has no checklist
**Severity:** gap
**Finding:** 9800 wireless controllers are mentioned (slide 5, Live Protect), and Meraki SSIDs on slide 10, but there's no Catalyst 9800 / standalone wireless checklist.
**Suggested fix:** Either add a 9800 checklist or remove 9800 from slide 5 and state that wireless is out of scope.

### [Security] Secure Client / endpoint posture
**Severity:** gap (minor)
**Finding:** The VPN slide doesn't mention keeping Cisco Secure Client (AnyConnect) itself patched.
**Suggested fix:** Add "Keep Secure Client current on every endpoint" to slide 23 Patch and Exposure.

### [Collaboration] Expressway MRA
**Severity:** gap (minor; Collaboration agent checking)
**Finding:** The Calling Edge slide covers toll fraud but not Mobile and Remote Access exposure (MRA allow lists, SSO/OAuth for MRA).

### [Data Centre] Hypershield and Secure Workload have no "how to deploy" guidance
**Severity:** gap (minor)
**Finding:** They're recommended on slide 13 but don't appear in any checklist. That's fine for a deck, but the guide should at least link to them.

## Wording for a public guide

| Slide | Deck says | Issue | Suggested |
|---|---|---|---|
| 1 | "Cisco Security Call to Action" | Fine for a deck. As a guide title it doesn't say what it is | "Cisco Security Hardening Guide" (subtitle: "A Data#3 call to action, December 2026") |
| 2, 4, 12 | "Catalyst (Stand alone)", "Nexus (Stand alone)" | Spelling | "Standalone" |
| 2 | "Cisco Splunk" | Product name | "Splunk" (products agent checking) |
| 10, 31 vs sources | "Organisation" vs Cisco's "Organization" | Mixed spelling | Use AU English ("organisation", "centre") in our own text and keep Cisco's spelling in document titles and UI labels |
| 19 | Title "Secure Security" | Awkward | "Secure Security Appliances" |
| 19 | "has had three exploited flaws since September" | Goes stale, and the CVE IDs need verifying (Email/Web agent) | State dates explicitly: "between September and December 2026" |
| 19 | "Email gateway" | Capitalisation differs from slide 24 | "Email Gateway" |
| 27 | "On-prem servers and devices are the customer's job, or ours." | Partner-internal voice | "Cisco patches the Webex cloud. You (or your managed service provider) patch on-premises servers and devices." |
| 20, 5 | "Deploy these wherever the customer runs…" | Addresses Data#3 staff, not the customer | Rewrite in second person throughout ("your network") |
| 8, 4 | "Encrypt and protect backups with Backup Assure." | Trailing full stop on a bullet | Remove |
| 9 | "Fix the Meraki tunnel flaw on Catalyst 9200 and 9300" | Vague; needs the advisory/CVE named | Name the advisory (Network agent checking) |
| All | "Duo MFA", "ISE TACACS+", "Backup Assure", "Splunk" in nearly every checklist | Fine for a Data#3 sales deck. In a customer guide it reads as product-first | In the guide, say the control generically first, then name the Cisco product that delivers it ("Require MFA for every admin login (Cisco Duo)"). Customers on other MFA products can still follow it |

## Not checked
- Visual layout: no slide renderer is installed (LibreOffice is missing), so I reviewed text only. The visual design doesn't carry over to the guide anyway.
- The deck has no speaker notes.
