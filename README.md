# PolyWiki Adhesive Database (`vanyoungyeah89/PolyWiki-Adhesive-Database`)

Structured five-entity scientific database for polymer adhesives built strictly under the locked upstream PolyWiki Skill (`PolyFT/PolyWiki-Extraction-Skill` @ `v1.0-rc2`, Commit `a5852abc7457fa745e732d5116ff9274fdf849ba`, `SUPPLIED-CORPUS TEXT ONLY`, `active=0`).

## Database Overview (81 Verified CAS Q1/Q2 Papers)

- **Journal Quality Gate**: **75** CAS 1区 Top + **6** CAS 2区 + **0** CAS 3区 (empirically verified via 2025 CAS Partition Table & JCR Q1).
- **Scale**: **5916** structured five-entity records (**3046** `PropertyRecord`s) + **6016** verbatim text evidence records.
- **Official Dual Validation**: **81 / 81** pass unmodified official `validate_current.py` CLI (`0 structural_errors`) and `validate_text_evidence.py` (`0 text_evidence_errors`).

| Directory | Papers | Tier Composition | Status & Review Tier |
| :--- | :---: | :--- | :--- |
| `database/Batch002_Top3_Master_v1.0/` | 3 | 3 CAS 1区 Top (*Green Chem.*) | `SPOT_CHECKED_OWNER_ARCHIVED` |
| `database/Batch003_Q1Q2_18_Master_v1.0/` | 18 | 12 CAS 1区 Top + 6 CAS 2区 | 4 `OWNER_21_ITEM_SELF_REVIEWED_V1_1` + 14 `OWNER_ARCHIVED` |
| `database/Batch004_Top60_Master_v1.2/` | 60 | 60 CAS 1区 Top + JCR Q1 (5 directions × 12) | **Latest Active** (`OWNER_TARGETED_REMEDIATED_PROVISIONAL`, Round-4 Plan 1+ clean) |
| `database/Batch004_Top60_Master_v1.0/` | 60 | Frozen historical baseline | Frozen baseline (`3B782E66...`; Round-2 `v1.1` archived at tag `archive/batch004-v1.1-round2`) |

## Key Engineering & Skill Governance Assets

- **Unified 81-Paper Indexes**: `database/ALL_81_PAPERS_MASTER_INDEX.csv` & `database/ALL_81_ENTITIES_UNIFIED_INDEX.csv` (includes explicit `scientific_review_tier` column)
- **Deterministic Audit Library & Regression Suite**: `scripts/round2_fidelity_audit_lib.py` & `tests/test_batch004_round2_remediation.py` (`17/17 OK`)
- **Adhesive Skill Clarification Proposals** (never overwriting upstream `main`):
  - rev.2 (frozen): `skill/proposed/SKILL.md`, `skill/proposed/SKILL_PATCH.diff`
  - rev.3.1 (latest): `skill/proposed/SKILL_rev3.md`, `skill/proposed/SKILL_PATCH_rev3.diff`, `docs/SKILL_REV3_BATCH004_AUDIT.md`
- **Owner Review Trail**: `review_materials/Batch004_Round3_Owner_Review/`
