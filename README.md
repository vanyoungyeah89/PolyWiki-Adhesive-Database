# PolyWiki Adhesive Database (`vanyoungyeah89/PolyWiki-Adhesive-Database`)

## Database overview

26 active Master batches contain 3,075 papers, 148,360 entities, 73,846 PropertyRecords and 436,256 evidence records.

**PROVISIONAL_VERSIONED_ARCHIVE**. Both `scientifically_verified = false` and `knowledge_base_approved = false` apply. Structural validation does not establish scientific accuracy.

The original 685 papers include 318 Core_Research, 81 CrossDomain_Reference and 286 without a legacy domain label. Phase 2 adds 1,090 Core_Research and 393 CrossDomain_Reference papers from the Full1767 v02 pass list. Wave 3 recovers 257 of the 284 held-back papers after structural remediation. 27 remain excluded, including SI-only B011_P1777. Across those first 2,499 papers, 1,612 are Core_Research, 601 are CrossDomain_Reference and 286 remain unclassified.

[Paper index](database/ALL_3075_PAPERS_MASTER_INDEX.csv) · [Entity index](database/ALL_3075_ENTITIES_UNIFIED_INDEX.csv)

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
| database/Batch014_HTPSA_P0_Master_v1.0/ | 39 | 39 Core_Research / 0 CrossDomain_Reference | PROVISIONAL_VERSIONED_ARCHIVE |
| database/Batch013_Wave2_Master_v1.0/ | 257 | 236 Core_Research / 21 CrossDomain_Reference | PROVISIONAL_VERSIONED_ARCHIVE |
| database/Batch011_Wave2_Master_v1.0/ | 1187 | 815 Core_Research / 372 CrossDomain_Reference | PROVISIONAL_VERSIONED_ARCHIVE |
| database/Batch011_Wave3_Master_v1.0/ | 257 | 148 Core_Research / 109 CrossDomain_Reference | PROVISIONAL_VERSIONED_ARCHIVE |
| database/Batch016_HTPSA_P0_P1_Master_v1.0/ | 74 | 56 Core_Research / 18 CrossDomain_Reference | PROVISIONAL_VERSIONED_ARCHIVE |
| database/Batch012_FR_TI_Acrylate_Master_v1.0/ | 15 | 14 Core_Research / 1 CrossDomain_Reference | PROVISIONAL_VERSIONED_ARCHIVE |
| database/Batch013_Wave1_Master_v1.0/ | 43 | 43 Core_Research | PROVISIONAL_VERSIONED_ARCHIVE |
| database/Batch015_FR_Acrylate_Master_v1.0/ | 9 | 9 Core_Research | PROVISIONAL_VERSIONED_ARCHIVE |
| database/Batch017_Wave1_Master_v1.0/ | 84 | 74 CrossDomain_Reference / 10 Core_Research | PROVISIONAL_VERSIONED_ARCHIVE |
| database/Batch017_Wave2_Clean199_Master_v1.0/ | 199 | 167 CrossDomain_Reference / 32 Core_Research | PROVISIONAL_VERSIONED_ARCHIVE |
| database/Batch017_Wave3_Remediated_Master_v1.0/ | 68 | 58 CrossDomain_Reference / 10 Core_Research | PROVISIONAL_VERSIONED_ARCHIVE |
| database/Batch017_Wave4_Master_v1.1/ | 23 | 20 CrossDomain_Reference / 3 Core_Research | PROVISIONAL_VERSIONED_ARCHIVE |
| database/Batch018_Wave1_Master_v1.1/ | 31 | 29 CrossDomain_Reference / 2 Core_Research | PROVISIONAL_VERSIONED_ARCHIVE |
| database/Batch031_EPMC_LosslessXML_Master_v1.0/ | 49 | 25 CrossDomain_Reference / 24 Core_Research | PROVISIONAL_VERSIONED_ARCHIVE |
| database/Batch032_Acrylate_AdhCoat_NonElsevier27_Master_v1.0/ | 14 | 0 CrossDomain_Reference / 14 Core_Research | PROVISIONAL_VERSIONED_ARCHIVE |
| database/Batch033_Acrylate_AdhCoat_Elsevier303_Master_v1.0/ | 41 | 0 CrossDomain_Reference / 41 Core_Research | PROVISIONAL_VERSIONED_ARCHIVE |

Batch017_Wave4 v1.1 contains 23 papers, 983 entities, 636 PropertyRecords and 983 evidence records. Batch018_Wave1 v1.1 contains 31 papers, 1,938 entities, 1,127 PropertyRecords and 2,091 evidence records. Batch031_EPMC_LosslessXML v1.0 contains 49 papers, 3,531 entities, 1,805 PropertyRecords and 3,531 evidence records. (Source: 18 Batch031 + 31 Batch031B lossless PMC JATS XML -> clean text-only Markdown -> deepseek-flash Runner v1.1.3; both scientific approval flags remain false.) Batch032_Acrylate_AdhCoat_NonElsevier27 v1.0 contains 14 papers, 1,126 entities, 600 PropertyRecords and 1,126 evidence records. (Source: lossless publisher HTML -> clean text-only Markdown -> deepseek-flash Runner v1.1.3; both scientific approval flags remain false.) Batch033_Acrylate_AdhCoat_Elsevier303 v1.0 contains 41 papers, 3,822 entities, 2,270 PropertyRecords and 3,822 evidence records. (Source: 18 Wave1_v02 + 23 Wave2_PlainMD Elsevier PDF text layer via pymupdf4llm, no OCR -> deepseek-flash Runner v1.1.3; both scientific approval flags remain false.)

Batch017 Wave 3 adds 68 remediated papers under PROVISIONAL_VERSIONED_ARCHIVE. Four papers retain numeric evidence blockers and one awaits material attribution review. Both approval flags remain false.

Batch010 source: `Batch010_Remediation_v02_1`; 61 papers held back and `B010_P001` excluded.

## Engineering and review history

- **Four-Gate Anti-Contamination Toolkit** (`scripts/` & `tests/`, `26/26 OK`):
  - `scripts/pmc_xml_to_clean_md.py` — Gate 1 clean text-only XML-to-Markdown converter
  - `scripts/readonly_quality_gate.py` — Gates 2 & 3 strictly read-only 6-check anti-contamination gate (with in-process official `validate_text_evidence()` parity)
  - `scripts/apply_owner_decisions.py` — Gate 4 controlled non-destructive Owner decision applier
  - `scripts/round2_fidelity_audit_lib.py` — deterministic numeric/unit/stage fidelity audit library
- **Owner Review Trail & Experience Notes**: `review_materials/Batch004_Round3_Owner_Review/`, `docs/BATCH003_EXTRACTION_EXPERIENCE_2026-11-27.md`, `docs/SKILL_REV3_BATCH004_AUDIT.md`

Batch011 Wave 1 source: `Batch011_Wave1_385_Remediation_v02`. 226 PASS minus 3 OutOfScope_Exclude = 223 archived; 159 held back. 50 deterministic recoveries replace the earlier 35-paper in-memory estimate; see the bundle salvage ledger and [pre-release checks](docs/Batch011_Wave1_PRE_RELEASE_CHECKS.json). Five unresolved High reviews, all 52 spectral coordinates, and 84 missing-ID papers / 2,953 PRs retain their review/isolation status. Both scientific approval flags remain false.
