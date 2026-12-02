# PolyWiki Adhesive Database (`vanyoungyeah89/PolyWiki-Adhesive-Database`)

Structured five-entity scientific database for polymer adhesives, functional coatings, and hydrogels built strictly under the locked upstream PolyWiki Skill (`PolyFT/PolyWiki-Extraction-Skill` @ `v1.0-rc2`, Commit `a5852abc7457fa745e732d5116ff9274fdf849ba`, `SUPPLIED-CORPUS TEXT ONLY`, `active=0`).

## Database Overview (281 Verified CAS Q1/Q2 Papers)

- **Journal Quality Gate**: **216** CAS 1区 Top + **65** CAS 2区 (JCR Q1) + **0** CAS 3区 (empirically verified via 2025 CAS Partition Table & JCR Q1).
- **Scale**: **19441** structured five-entity records (**9277** `PropertyRecord`s) + **20489** verbatim text evidence records.
- **Official Dual Validation**: **281 / 281** pass unmodified official `validate_current.py` (`0 structural_errors`), and all newly added batches (`Batch005`–`Batch008`, including full `164/164` Batch008 effective view) pass official `validate_text_evidence.py` (`0 text_evidence_errors`).
- **Governance Status**: Versioned **provisional archive** (`scientifically_verified = false`, `knowledge_base_approved = false`, awaiting final human expert sign-off before formal knowledge-base release). Substantive non-empty gate enforced: `45` papers with `0` `PropertyRecord`s after lossless evidence quarantine are held back in offline review (`HELD_BACK_PAPERS.csv`).

| Directory | Papers | Tier Composition | Status & Review Tier |
| :--- | :---: | :--- | :--- |
| `database/Batch002_Top3_Master_v1.0/` | 3 | 3 CAS 1区 Top (*Green Chem.*) | `SPOT_CHECKED_OWNER_ARCHIVED` |
| `database/Batch003_Q1Q2_18_Master_v1.0/` | 18 | 12 CAS 1区 Top + 6 CAS 2区 | 4 `OWNER_21_ITEM_SELF_REVIEWED_V1_1` + 14 `OWNER_ARCHIVED` |
| `database/Batch004_Top60_Master_v1.2/` | 60 | 60 CAS 1区 Top + JCR Q1 | `OWNER_TARGETED_REMEDIATED_PROVISIONAL` (Round-4 Plan 1+ clean) |
| `database/Batch005_Master_v1.0/` | 49 | 41 CAS 1区 Top + 8 CAS 2区 (JCR Q1) | `OWNER_TARGETED_REMEDIATED_PROVISIONAL` (`11` 0-PR papers held back) |
| `database/Batch006_PSA_Master_v1.0/` | 4 | 1 CAS 1区 Top + 3 CAS 2区 (JCR Q1) | `OWNER_TARGETED_REMEDIATED_PROVISIONAL` (PSA-focused; `1` held back) |
| `database/Batch007_Acrylate_Master_v1.0/` | 13 | 9 CAS 1区 Top + 4 CAS 2区 (JCR Q1) | `OWNER_TARGETED_REMEDIATED_PROVISIONAL` (2022-2026 Acrylate all-domain OA; `3` held back) |
| `database/Batch008_Master_v1.1/` | 134 | 90 CAS 1区 Top + 44 CAS 2区 (JCR Q1) | `OWNER_ADJUDICATED_PROVISIONAL_V1_1` (61 papers upgraded from frozen `Batch008_Master_v1.0`; 140/140 closure ledger; `30` held back) |

## Key Engineering & Quality-Gate Assets

- **Strict Upstream Skill Lock**: `UPSTREAM_SKILL_LOCK.md` & `skill/upstream/UPSTREAM_REFERENCE.md` — strictly follows unmodified official `PolyWiki-Extraction-Skill` (`v1.0-rc2`, Commit `a5852ab`) with no custom prompt/rule overrides.
- **Unified 281-Paper Indexes**: `database/ALL_281_PAPERS_MASTER_INDEX.csv` & `database/ALL_281_ENTITIES_UNIFIED_INDEX.csv` (includes explicit `scientific_review_tier` column).
- **Four-Gate Anti-Contamination Toolkit** (`scripts/` & `tests/`, `21/21 OK`):
  - `scripts/pmc_xml_to_clean_md.py` — Gate 1 clean text-only XML-to-Markdown converter
  - `scripts/readonly_quality_gate.py` — Gates 2 & 3 strictly read-only 6-check anti-contamination gate (with in-process official `validate_text_evidence()` parity)
  - `scripts/apply_owner_decisions.py` — Gate 4 controlled non-destructive Owner decision applier
  - `scripts/round2_fidelity_audit_lib.py` — deterministic numeric/unit/stage fidelity audit library
- **Owner Review Trail & Experience Notes**: `review_materials/Batch004_Round3_Owner_Review/`, `docs/BATCH003_EXTRACTION_EXPERIENCE_2026-11-27.md`, `docs/SKILL_REV3_BATCH004_AUDIT.md`
