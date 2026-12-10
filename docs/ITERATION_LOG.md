# Iteration Log

## 2026-12-05 - Batch010_Master_v1.0 provisional archive release

- Source: `Batch010_Remediation_v02_1`; 238 papers extracted using official `extract_current.py` + `deepseek-flash`.
- Archived 176 papers: 120 `Core_Research` / 56 `CrossDomain_Reference`; 61 held back and `B010_P001` excluded (62 metadata rows).
- Synced 885 byte-identical archive files; built `ALL_462_PAPERS_MASTER_INDEX.csv` (462 rows) and `ALL_462_ENTITIES_UNIFIED_INDEX.csv` (28,930 rows), preserving the frozen `ALL_286_*` indexes.
- Re-ran unmodified official `validate_current.py` validation across all 9 active batches (Batch002-Batch010; Batch008 v1.1 active): **462/462 passed, 0 structural errors**.
- Totals recomputed from active paper payloads: 28930 entities, 13686 PropertyRecords and 30148 evidence records.
- Status: **Provisional Versioned Archive**; every Batch010 paper retains `scientifically_verified = false` and `knowledge_base_approved = false`; scientific review remains pending.

## 2026-12-10 - Batch011_Wave1_Master_v1.0 provisional versioned archive

- Archived 223 papers (198 Core / 25 CrossDomain) from v02; 159 held + 3 excluded metadata rows. Five copied reviews explicitly marked UNRESOLVED_REVIEW; all approval flags false.
- Exact v01/v02 salvage ledger: 50 HELD_BACK -> PASS (176 -> 226 PASS), superseding the limited 35-paper replay estimate; Stage 2 added no PASS. 52 spectral coordinates retained; 84 missing-ID papers / 2,953 PRs isolated.
- DOI/title/PDF-hash dedup: 0 duplicates; ALL_685 indexes: 39,952 entities, 18,982 PRs, 41,222 EVs. Exact legacy columns retained with explicit layer suffixes in scientific_review_tier.
- Unmodified official validator: 685/685 passed, 0 structural errors. Bundle sync: 1122 files byte-identical. Checks and per-paper hashes: Batch011_Wave1_PRE_RELEASE_CHECKS.json.
- Release checks: 21/21 repository tests; 9,920 frozen files unchanged; 0 new cache directories; 0 local path/secret pattern matches in archive and indexes. Local staging blocked by .git/index.lock permission denial; no commit or push performed in this worker.
