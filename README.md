# PolyWiki Adhesive Database (`vanyoungyeah89/PolyWiki-Adhesive-Database`)

Structured five-entity scientific database for polymer adhesives, functional coatings, and hydrogels built strictly under the locked upstream PolyWiki Skill (`PolyFT/PolyWiki-Extraction-Skill` @ `v1.0-rc2`, Commit `a5852abc7457fa745e732d5116ff9274fdf849ba`, `SUPPLIED-CORPUS TEXT ONLY`, `active=0`).

## Database Overview (685 Papers; Provisional Versioned Archive)

- **Journal Quality Gate (legacy 286-paper archive)**: **221** CAS 1区 Top + **65** CAS 2区 (JCR Q1) + **0** CAS 3区 (empirically verified via 2025 CAS Partition Table & JCR Q1).
- **Scale**: **39952** structured five-entity records (**18982** `PropertyRecord`s) + **41222** verbatim text evidence records.
- **Official Validation**: **685 / 685** pass unmodified official `validate_current.py` (`0 structural_errors`), Earlier text-evidence checks cover Batch005–Batch009 (including the 164-paper Batch008 source view); Batch010/011 source remediation reports also record zero text-evidence errors. This release reran structural validation across all 685 archived payloads.
- **Governance Status**: **Provisional Versioned Archive** (`provisional_versioned_archive`) (`scientifically_verified = false`, `knowledge_base_approved = false`, awaiting final human expert sign-off before formal knowledge-base release). For Batch002 through Batch009, the substantive non-empty gate holds back `49` papers with `0` `PropertyRecord`s after lossless evidence quarantine in offline review (`HELD_BACK_PAPERS.csv`).

| Directory | Papers | Tier Composition | Status & Review Tier |
| :--- | :---: | :--- | :--- |
| `database/Batch002_Top3_Master_v1.0/` | 3 | 3 CAS 1区 Top (*Green Chem.*) | `SPOT_CHECKED_OWNER_ARCHIVED` |
| `database/Batch003_Q1Q2_18_Master_v1.0/` | 18 | 12 CAS 1区 Top + 6 CAS 2区 | 4 `OWNER_21_ITEM_SELF_REVIEWED_V1_1` + 14 `OWNER_ARCHIVED` |
| `database/Batch004_Top60_Master_v1.2/` | 60 | 60 CAS 1区 Top + JCR Q1 | `OWNER_TARGETED_REMEDIATED_PROVISIONAL` (Round-4 Plan 1+ clean) |
| `database/Batch005_Master_v1.0/` | 49 | 41 CAS 1区 Top + 8 CAS 2区 (JCR Q1) | `OWNER_TARGETED_REMEDIATED_PROVISIONAL` (`11` 0-PR papers held back) |
| `database/Batch006_PSA_Master_v1.0/` | 4 | 1 CAS 1区 Top + 3 CAS 2区 (JCR Q1) | `OWNER_TARGETED_REMEDIATED_PROVISIONAL` (PSA-focused; `1` held back) |
| `database/Batch007_Acrylate_Master_v1.0/` | 13 | 9 CAS 1区 Top + 4 CAS 2区 (JCR Q1) | `OWNER_TARGETED_REMEDIATED_PROVISIONAL` (2022-2026 Acrylate all-domain OA; `3` held back) |
| `database/Batch008_Master_v1.1/` | 134 | 90 CAS 1区 Top + 44 CAS 2区 (JCR Q1) | `OWNER_ADJUDICATED_PROVISIONAL_V1_1` (61 papers upgraded from frozen `Batch008_Master_v1.0`; 140/140 closure ledger; `30` held back) |
| `database/Batch009_Master_v1.0/` | 5 | 5 CAS 1区 Top + JCR Q1 | `OWNER_AUTHORIZED_PROVISIONAL_VERSIONED_ARCHIVE` (Provisional Versioned Archive; first 5 `GATE_PASS_READY`; `4` held back; `scientifically_verified = false`, `knowledge_base_approved = false`) |
| `database/Batch010_Master_v1.0/` | 176 | 120 `Core_Research` / 56 `CrossDomain_Reference` | **Provisional Versioned Archive**; `OWNER_AUTHORIZED_PROVISIONAL_VERSIONED_ARCHIVE`; `scientifically_verified = false`, `knowledge_base_approved = false` |
| `database/Batch011_Wave1_Master_v1.0/` | 223 | 198 `Core_Research` / 25 `CrossDomain_Reference` | **Provisional Versioned Archive**; 5 `UNRESOLVED_REVIEW` papers; both scientific approval flags false |

Batch010 source: `Batch010_Remediation_v02_1`; 61 papers held back and `B010_P001` excluded. Superseded `Batch008_Master_v1.0` is retained in Git history and local archive; `database/` keeps only the 10 active Master batches (685 papers).

## Key Engineering & Quality-Gate Assets

- **Strict Upstream Skill Lock**: `UPSTREAM_SKILL_LOCK.md` & `skill/upstream/UPSTREAM_REFERENCE.md` — strictly follows unmodified official `PolyWiki-Extraction-Skill` (`v1.0-rc2`, Commit `a5852ab`) with no custom prompt/rule overrides.
- **Latest release entrypoints (685 papers)**: [`ALL_685_PAPERS_MASTER_INDEX.csv`](database/ALL_685_PAPERS_MASTER_INDEX.csv) & [`ALL_685_ENTITIES_UNIFIED_INDEX.csv`](database/ALL_685_ENTITIES_UNIFIED_INDEX.csv): 685 papers and 39,952 entities, with explicit `scientific_review_tier` and layer suffixes for Batch010/011 (prior `ALL_462_*` and `ALL_286_*` snapshots remain in Git history and the frozen local archive).
- **Four-Gate Anti-Contamination Toolkit** (`scripts/` & `tests/`, `21/21 OK`):
  - `scripts/pmc_xml_to_clean_md.py` — Gate 1 clean text-only XML-to-Markdown converter
  - `scripts/readonly_quality_gate.py` — Gates 2 & 3 strictly read-only 6-check anti-contamination gate (with in-process official `validate_text_evidence()` parity)
  - `scripts/apply_owner_decisions.py` — Gate 4 controlled non-destructive Owner decision applier
  - `scripts/round2_fidelity_audit_lib.py` — deterministic numeric/unit/stage fidelity audit library
- **Owner Review Trail & Experience Notes**: `review_materials/Batch004_Round3_Owner_Review/`, `docs/BATCH003_EXTRACTION_EXPERIENCE_2026-11-27.md`, `docs/SKILL_REV3_BATCH004_AUDIT.md`

Batch011 Wave 1 source: `Batch011_Wave1_385_Remediation_v02`. 226 PASS minus 3 OutOfScope_Exclude = 223 archived; 159 held back. 50 deterministic recoveries replace the earlier 35-paper in-memory estimate; see the bundle salvage ledger and [pre-release checks](docs/Batch011_Wave1_PRE_RELEASE_CHECKS.json). Five unresolved High reviews, all 52 spectral coordinates, and 84 missing-ID papers / 2,953 PRs retain their review/isolation status. Both scientific approval flags remain false.
