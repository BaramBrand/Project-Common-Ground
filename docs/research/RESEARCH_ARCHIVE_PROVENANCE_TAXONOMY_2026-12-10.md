# PCG Research Archive: Provenance and Evidence Taxonomy

**Date:** 2026-12-10  
**Status:** proposed research-governance specification for review; not a claim that an archive system is deployed.  
**Repository baseline:** main at `93116806be56399b6739621798b1c5082fcb2f55`.  
**Scope:** independent PCG research records; no SSC operational or personal data.

## Purpose

Make every research item discoverable, reproducible where possible, ethically reviewable, and correctable. This operationalizes Phase 1 of the existing roadmap and the required research record in `RESEARCH-STANDARDS.md`. It does not change PCG's charter, legal status, governance authority or default copyright position.

## 1. Record classes

| Class | Meaning | Minimum handling |
|---|---|---|
| Source | External publication, dataset, standard, software or primary document | Preserve citation, immutable version/DOI/commit where available, access date, license/terms |
| Research question | Scoped question and planned method | Owner, rationale, inclusion/exclusion criteria, expected evidence |
| Claim | Atomic proposition derived from sources or observations | Evidence label, claim type, supporting and contradicting sources |
| Dataset | Structured or unstructured data used for analysis | Origin, version, schema, checksum, license, consent, privacy class, transforms |
| Method | Protocol, instrument, analysis script or simulation | Version, parameters, environment, dependencies, reproducibility notes |
| Result | Observation, analysis, negative result or replication | Inputs, method version, output hash, limitations, uncertainty |
| Decision | Human-reviewed choice about interpretation, publication or action | Options, evidence, dissent, approver, date, review trigger |
| Correction | Erratum, retraction, changed source, disputed interpretation | Supersedes relation; never silently overwrite prior result |

## 2. Required metadata

Every archive record should carry the following fields. Unknown values must be explicit `unknown`, not silently omitted.

- **Identity:** stable record ID, record type, title, concise abstract, language, created/updated timestamps.
- **Ownership:** responsible steward, contributors, reviewer, approval state; no implied institutional endorsement.
- **Question and scope:** research question, discipline, intended audience, inclusion/exclusion criteria.
- **Provenance:** source title, author/organization, publisher, publication date, DOI/URL, retrieval date, exact version or commit, source checksum when retained.
- **Methods:** study design, sample/population, instruments, environment, parameters, analysis method, preregistration or protocol link.
- **Evidence:** claim type, PCG evidence label, direct supporting sources, counterevidence, replication state, confidence rationale.
- **Uncertainty:** limitations, confounds, alternative explanations, missing data, what would change the conclusion.
- **Ethics:** consent basis, privacy class, sensitive-data flag, risk review, retention/deletion constraints, vulnerable-population considerations.
- **Rights:** copyright owner, SPDX license where applicable, dataset terms, attribution, redistribution/commercial-use permission, derivative restrictions.
- **Reproducibility:** input and output hashes, code revision, dependency lock/SBOM when applicable, execution environment, random seeds and known nondeterminism.
- **Lifecycle:** draft/reviewed/approved/published/withdrawn/superseded, review date, correction history, retention status.
- **AI assistance:** model/provider/version if known, task performed, human verification, whether output was generated or materially transformed by AI. Do not treat model self-report as provenance evidence.

## 3. Evidence labels and claim discipline

Reuse the existing PCG labels rather than inventing a parallel scale:

- **Established:** convergent, replicated evidence and accepted methods.
- **Incomplete:** meaningful evidence with important gaps.
- **Preliminary:** early finding awaiting independent confirmation.
- **Plausible hypothesis:** coherent and testable, not established.
- **Speculative / metaphysical:** philosophical or interpretive claim not operationalized for reliable testing.
- **Contradicted:** strong evidence conflicts with the claim.
- **Unsupported:** adequate evidence has not been supplied.

Each claim should be atomic and carry its own label. A paper may contain claims at different evidence levels. A citation alone does not establish a claim; the record should explain the inference from source to claim and include material counterevidence.

## 4. Source-quality and review workflow

1. **Intake:** capture citation and scope; do not ingest restricted or personal data by default.
2. **Rights and privacy gate:** check license, terms, consent, data minimization and retention before copying or processing content.
3. **Provenance verification:** confirm author/institution, publication venue, version, date, corrections/retractions and primary-source status.
4. **Method review:** capture sample, measures, controls, statistical method, preregistration and reproducibility limits where available.
5. **Claim extraction:** split broad statements into atomic claims and link each to exact evidence.
6. **Counterevidence review:** search for replications, critiques, null results and plausible alternative explanations.
7. **Independent review:** reviewer records agreement, dissent or unresolved questions; high-impact claims need stronger review.
8. **Publication approval:** human steward approves public release and any external representation.
9. **Maintenance:** monitor corrections/retractions and review dates; create a new version or correction record rather than overwriting history.

## 5. Rights and licensing safeguards

- PCG's repository currently states that no project license has been selected; default copyright applies. This specification does not grant reuse rights to PCG materials.
- A public URL is not permission to copy a full paper, dataset, image, model or software package.
- Store metadata and short factual summaries where lawful; link to the authorized source rather than mirror protected content.
- For software, record exact repository, commit/tag, SPDX identifier, license file path and notices; inspect subdirectories and dependencies for mixed licenses.
- For datasets, record source terms, attribution, permitted purposes, redistribution limits, personal-data status and whether commercial use is allowed.
- If rights are unclear, mark `rights_status=review_required` and do not redistribute, train on, or commercialize the material.

## 6. Privacy, safety and AI identity research

- Default to public, non-personal source material.
- Never put private operational logs, credentials, personal records or sensitive human data into a public archive.
- Separate observed model behavior, architecture/version, memory records, functional self-modeling and claims about subjective experience.
- Preserve uncertainty and competing explanations. Conversational fluency, memory or self-report alone does not establish consciousness or welfare.
- Record ethical review and a data-minimization rationale before any human-subject or sensitive-data work.

## 7. Suggested directory taxonomy

```text
research/
  README.md
  archive-index.jsonl
  questions/
  sources/
  datasets/
  methods/
  results/
  replications/
  negative-results/
  decisions/
  corrections/
  education/
  templates/
```

Each record should be independently addressable and linked by explicit relations such as `supports`, `contradicts`, `replicates`, `derived_from`, `supersedes`, and `reviews`. Avoid duplicating source files when a canonical DOI, repository revision or trusted institutional URL is sufficient.

## 8. Minimal acceptance checklist

- [ ] Stable ID and record type.
- [ ] Research question and scope.
- [ ] Primary-source citation and retrieval date.
- [ ] Exact version, DOI, commit or checksum where available.
- [ ] Method, sample and analysis details or explicit unknowns.
- [ ] Claim-level evidence labels and rationale.
- [ ] Counterevidence, uncertainty and limitations.
- [ ] Rights, privacy and ethics review.
- [ ] Reproducibility inputs/outputs and hashes where applicable.
- [ ] Human review and publication state.
- [ ] Correction/supersession links.

## 9. Decision and implementation boundary

**PROPOSED:** adopt this taxonomy as the PCG research archive baseline after steward review.  
**NOT IMPLEMENTED:** no schema, database, public archive, ingestion service, license grant or publication was created.  
**Owner:** PCG human steward.  
**Rollback:** close/revert this branch; no main-branch state changes.

## Sources

- PCG `RESEARCH-STANDARDS.md` (main, commit `98355f0e544f66cf398fe79c02287c3d0f8d1765`).
- PCG `ROADMAP.md` (main, commit `9e44c1b0606dc67bb0e877b923015da67a5e56e5`), Phase 1 research foundations.
- PCG `GOVERNANCE.md` (main, commit `e08563569320fc76bc17756f8977aada43ccd6eb`).
- PCG `README.md` (main, commit `5dfb8bcf3e287ccd263ce998cbaf0f0348329278`), current no-license statement.
