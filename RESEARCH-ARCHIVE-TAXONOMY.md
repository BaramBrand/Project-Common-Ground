# PCG Research Archive Taxonomy v1

**Status:** Draft proposal for review  
**Prepared:** 2026-12-06  
**Owner:** PCG human steward  
**Scope:** Public-interest research records; not a claim that a functioning archive platform exists.

## 1. Purpose and boundary

This taxonomy gives PCG research a consistent, auditable record structure. It is designed for literature reviews, empirical studies, technical evaluations, historical research, philosophical analysis, and carefully bounded work on contested or esoteric subjects.

The taxonomy is a documentation standard, not a research result, repository license, data-sharing permission, or authorization to collect personal or restricted data. PCG remains independent from SSC. Any SSC infrastructure use requires a separate, purpose-limited approval and data boundary.

## 2. Top-level research domains

Use one primary domain and any number of secondary tags:

| Code | Domain | Typical scope |
|---|---|---|
| COOP | Human–AI cooperation | Collaboration methods, coordination, human oversight |
| GOV | Governance and institutions | Accountability, rights, policy, decision processes |
| COG | Cognition and learning | Cognitive science, learning, metacognition |
| WEL | AI and human welfare | Welfare indicators, ethics, precaution |
| SYS | Systems and engineering | Distributed systems, safety, interoperability |
| EDU | Education and public understanding | Explainability, curricula, public literacy |
| ECO | Cooperative economics | Shared value, incentives, sustainability |
| HIS | History and culture | Historical sources, traditions, contextual analysis |
| CON | Contested and esoteric topics | Testable hypotheses, historical or interpretive studies |

A domain label classifies subject matter. It does not imply endorsement or evidential strength.

## 3. Evidence labels

Every substantive claim must use the labels already defined by PCG Research and Evidence Standards:

- **Established**
- **Incomplete**
- **Preliminary**
- **Plausible hypothesis**
- **Speculative / metaphysical**
- **Contradicted**
- **Unsupported**

Explain the label in context. Do not assign one label to an entire dossier if its component claims have different evidential status. Keep observation, interpretation, causal hypothesis, philosophical argument, and speculation distinct.

## 4. Required record metadata

Each research record should include:

| Field | Requirement |
|---|---|
| Record ID | Stable ID, e.g. `PCG-COOP-2026-001` |
| Title | Neutral, descriptive title |
| Version / status | Version plus proposed, active, under review, superseded, or archived |
| Research question | One answerable question and explicit scope |
| Domain / tags | One primary domain plus secondary tags |
| Claim type | Observation, interpretation, causal hypothesis, philosophical argument, or speculation |
| Evidence label | One of the seven PCG labels, with rationale |
| Sources | Author/institution, title, date, DOI/URL, access date, source type |
| Method | Design, sample, instruments, inclusion/exclusion criteria, and analysis |
| Findings | Results separated from interpretation |
| Uncertainty | Effect sizes or intervals where available; otherwise explain what is unknown |
| Limitations / confounds | Known weaknesses and plausible alternative explanations |
| Replication | Independent replication status and reproducibility materials |
| Ethics / privacy | Consent, data sensitivity, risk, retention, and access boundary |
| Conflicts | Funding, affiliations, author interests, and other relevant conflicts |
| Correction history | Dated changes, reason, and superseded version |
| Next evidence | What observation or study could change the conclusion |
| Steward / review | Responsible reviewer and review date |

If a field is not applicable, write `Not applicable`; if unknown, write `Not reported`. Do not silently omit uncertainty.

## 5. Source provenance classes

Classify each source independently:

1. **Primary empirical:** original experiment, dataset, field observation, or technical measurement.
2. **Primary documentary:** original legal, historical, archival, or institutional record.
3. **Systematic synthesis:** systematic review, meta-analysis, or evidence assessment.
4. **Scholarly secondary:** peer-reviewed review, scholarly monograph, or specialist analysis.
5. **Institutional guidance:** standards body, regulator, public research institution, or official documentation.
6. **Community / experiential:** first-person accounts, practitioner reports, forums, and community discussion.
7. **Unverified lead:** citation or claim not yet independently located and checked.

Record the source's actual type rather than upgrading it because it appears reputable. Community evidence can guide questions but does not substitute for controlled empirical evidence.

## 6. Suggested folder and filename convention

Organize records by domain, then stable record ID:

```text
research/
  README.md
  COOP/
    PCG-COOP-2026-001/
      dossier.md
      sources.csv
      methods.md
      corrections.md
  CON/
    PCG-CON-2026-001/
      dossier.md
      sources.csv
      methods.md
      corrections.md
```

Use lowercase kebab-case for supporting filenames. Keep source snapshots only where redistribution rights permit. Prefer DOI, canonical URL, archived citation metadata, and checksums over copying copyrighted full text.

## 7. Review and lifecycle

1. **Intake:** create an ID, question, scope, domain, and source list.
2. **Triage:** check relevance, provenance, conflicts, ethics, and duplication.
3. **Synthesis:** separate evidence from interpretation; record negative results and alternatives.
4. **Independent review:** have a second reviewer inspect methods, citations, uncertainty, and claims where feasible.
5. **Release decision:** the human steward approves public release and any sensitive-data handling.
6. **Maintenance:** version corrections, preserve superseded records, and record why conclusions changed.

A draft dossier is not a completed study. A reviewed dossier is not necessarily peer-reviewed. Repository presence is not proof of replication.

## 8. Minimum acceptance checklist

- [ ] Research question and scope are explicit.
- [ ] Each material claim has an evidence label and rationale.
- [ ] Sources have complete provenance and access dates.
- [ ] Methods and selection criteria are described where applicable.
- [ ] Limitations, confounds, and alternative explanations are recorded.
- [ ] Negative and null findings are retained.
- [ ] Privacy, consent, safety, and licensing boundaries are checked.
- [ ] Conflicts of interest are disclosed or marked unknown.
- [ ] An independent review or a reason it was not possible is recorded.
- [ ] The human steward has approved any public release.

## 9. Relationship to existing PCG standards

This proposal implements the archive-taxonomy milestone in `ROADMAP.md` and operationalizes the required research-record elements in `RESEARCH-STANDARDS.md`. If this document conflicts with the Charter, Governance, Security, or Research Standards, those canonical documents take precedence until a formally reviewed amendment is approved.

## 10. Limitations and next review

This is a proposed schema, not an implemented database or populated research archive. Before adoption, review the domain list, stable-ID policy, metadata burden, accessibility, file-size limits, and whether any structured machine-readable companion format is justified. Do not collect sensitive personal data merely to fill optional fields.
