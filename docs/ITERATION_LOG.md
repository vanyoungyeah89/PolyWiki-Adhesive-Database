# Iteration Log

## 2026-12-05 - Batch010_Master_v1.0 provisional archive release

- Source: `Batch010_Remediation_v02_1`; 238 papers extracted using official `extract_current.py` + `deepseek-flash`.
- Archived 176 papers: 120 `Core_Research` / 56 `CrossDomain_Reference`; 61 held back and `B010_P001` excluded (62 metadata rows).
- Synced 885 byte-identical archive files; built `ALL_462_PAPERS_MASTER_INDEX.csv` (462 rows) and `ALL_462_ENTITIES_UNIFIED_INDEX.csv` (28,930 rows), preserving the frozen `ALL_286_*` indexes.
- Re-ran unmodified official `validate_current.py` validation across all 9 active batches (Batch002-Batch010; Batch008 v1.1 active): **462/462 passed, 0 structural errors**.
- Totals recomputed from active paper payloads: 28930 entities, 13686 PropertyRecords and 30148 evidence records.
- Status: **Provisional Versioned Archive**; every Batch010 paper retains `scientifically_verified = false` and `knowledge_base_approved = false`; scientific review remains pending.
