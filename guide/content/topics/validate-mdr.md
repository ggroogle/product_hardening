---
title: MDR and managed SOC
pillar: validate
order: 4
practices: security
vendors:
service: MDR and Managed SOC with SecurityHQ
---

Detect and respond around the clock, in-house or through a managed SOC: the right logs kept and protected, a tested response plan, and containment agreed in advance.

## Own it

::: checklist
- **Name an incident owner and 24/7 contacts.** Primary and secondary internal contacts reachable 24/7 (ASD); the CISO oversees incident response (ISM-1618).
- **Keep an incident response plan, with hard copies.** ISM-0576. Store up-to-date hard copies of the plan and playbooks securely (ASD, CISA). ML2: enact the plan when an incident is identified. (E8: incident response requirements, ML2)
- **Write the SOC's scope into the contract.** Your access to all logs about your data (ISM-1573); the provider reports incidents to your named contact as soon as possible (ISM-0141); provider access logged where it can't alter the logs (ISM-2125).
- **Pre-approve containment actions and name who decides the rest.** ASD: document decision authorities, escalation triggers, and partial or full, temporary or permanent containment. Automate the approved actions (SecurityHQ uses logic apps for Microsoft environments).
:::

## Cadence and triggers

::: checklist
- **Monitor 24/7 (in-house SOC, or a managed SOC such as SecurityHQ).** ML2: analyse internet-facing server logs and security events in a timely manner; ML3 adds other servers and workstations. SecurityHQ: 24/7/365 from six global SOCs. (E8: event logging requirements, ML2)
- **Hunt for threats at least every three months.** Informed by current threat intelligence (ISM-2153).
- **Exercise the plan at least annually, with the board.** ISM-1784; boards take part in exercises (ISM-2006). Tabletop or functional exercises (ASD), run in-house or by a provider (SecurityHQ offers tabletop exercises).
- **Review the plan after each incident and significant change.** Post-incident review; ASD suggests a time-bound review, such as annually.
- **Report incidents to the CISO and to ASD's ACSC as soon as possible.** [cyber.gov.au report](https://www.cyber.gov.au/submit-a-report) or 1300 CYBER1 (1300 292 371), 24/7. (E8: incident reporting requirements, ML2)
- **Report ransomware or extortion payments within 72 hours.** Cyber Security Act 2024: businesses with annual turnover of $3 million or more, and responsible entities for critical infrastructure assets.
:::

## Do it

::: checklist
- **Onboard EDR, network device and domain controller logs first.** ASD SIEM priority: EDR, network devices, domain controllers and Active Directory, Windows endpoints, then virtualisation, operational technology and cloud. ASD also prioritises identity servers, edge devices and email servers.
- **Centrally log the Essential Eight events.** MFA successes and failures, privileged access, privileged account and group changes, application control, PowerShell and command-line process creation. (E8: event logging requirements, ML2)
- **Send logs promptly and encrypted, with synchronised time; protect them from access, change and deletion.** ISM-1983, ISM-1984, ISM-0988, ISM-1985, ISM-1815; ASD prefers UTC. (E8: event logs are protected from unauthorised modification and deletion)
- **Keep logs searchable for at least 12 months.** ISM-1988; the Essential Eight sets no period. ASD: some incidents take up to 18 months to discover.
- **Write playbooks for phishing, data breach, malware, ransomware and denial of service.** ASD; store them with the plan. Tune detections and playbooks after each incident (SecurityHQ tunes them continuously).
- **Agree out-of-band communications.** Phone or a separate channel when the network may be compromised (ASD, CISA).
- **After eradication, watch closely until the attacker is shown to be gone.** ISM-1213; plan remediation on trusted systems separate from the compromised one (ISM-1731).
:::

## Prove it

::: checklist
- **Keep an incident register.** Date occurred, date discovered, description, actions taken, who it was reported to (ISM-0125, ISM-1803).
- **Track every action from incidents and exercises to closure.** Action register (ASD).
- **Test that detections fire on each priority log source.** Purple team or simulated attacks (SecurityHQ offers purple team assessments); set and record a target.
:::

## Product checklists

- [Microsoft Sentinel](microsoft-sentinel.html#validate) — Connector health, rule-change alerts, UEBA
- [Microsoft Defender XDR portal and RBAC](microsoft-defender-xdr.html#validate) — Action center approvals, alert classification, retention
- [Microsoft Defender for Endpoint](microsoft-defender-endpoint.html#validate) — Sensor health and tampering alerts
- [Cortex XDR and Cortex XSIAM](paloalto-cortex-xdr.html#validate) — Log ingestion, agent health and retention
- [Microsoft Entra ID](microsoft-entra-id.html#validate) — Sign-in logs and emergency access alerts
- [Azure subscriptions](microsoft-azure.html#validate) — Activity and resource logs to a central workspace
- [Panorama and Strata Cloud Manager](paloalto-panorama.html#validate) — Firewall and admin logs to your SIEM
- [Microsoft Defender for Office 365 and Exchange Online Protection](microsoft-defender-office.html#validate) — User-reported phishing and email alerts

::: sources
**Sources:** [ASD: Essential Eight Maturity Model](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model) · [ASD ISM: Guidelines for security assurance (December 2026)](https://www.cyber.gov.au/ism/2026-12/guidelines-for-security-assurance) · [ASD ISM: Guidelines for cyber security incidents (December 2026)](https://www.cyber.gov.au/ism/2026-12/guidelines-for-cyber-security-incidents) · [ASD ISM: Guidelines for procurement and outsourcing (December 2026)](https://www.cyber.gov.au/ism/2026-12/guidelines-for-procurement-and-outsourcing) · [ASD ISM: Guidelines for cyber security roles (December 2026)](https://www.cyber.gov.au/ism/2026-12/guidelines-for-cyber-security-roles) · [ASD: Cyber security incident response planning: Practitioner guidance](https://www.cyber.gov.au/publication/cyber-security-incident-response-planning-practitioner-guidance) · [ASD: Best practices for event logging and threat detection](https://www.cyber.gov.au/publication/best-practices-for-event-logging-and-threat-detection) · [ASD: Priority logs for SIEM ingestion](https://www.cyber.gov.au/publication/priority-logs-for-siem-ingestion-practitioner-guidance) · [ASD: Submit a report](https://www.cyber.gov.au/submit-a-report) · [ASD: Ransomware payment and cyber extortion payment reporting](https://www.cyber.gov.au/ransomware-payment-and-cyber-extortion-payment-reporting) · [CISA: #StopRansomware Guide](https://www.cisa.gov/stopransomware/ransomware-guide) · [SecurityHQ: Managed Detection and Response](https://www.securityhq.com/services/managed-detection-response/) · [SecurityHQ: Managed Microsoft security](https://www.securityhq.com/technologies/managed-microsoft-security-solutions/) · [SecurityHQ: Digital Forensics and Incident Response](https://www.securityhq.com/services/digital-forensics-incident-response/) · [SecurityHQ: Solutions](https://www.securityhq.com/solutions/)
:::
