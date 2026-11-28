# PolyWiki Batch004 Top-60 Master Database (`Batch004_Top60_Master_v1.0`)

- **Archived At**: `2026-11-28T09:20:28+08:00`
- **Owner Approval**: `vanyoungyeah89` (`2026-11-28T09:18:57+08:00`)
- **Quality Gate**: 60 / 60 empirically verified **2025 CAS 1区 Top + JCR Q1** open-access adhesive research papers (0 duplicates with Batch001–003; 12 papers per direction across 5 adhesive tracks)
- **Aligned Specification**: `PolyFT/PolyWiki-Extraction-Skill` @ `a5852abc7457fa745e732d5116ff9274fdf849ba` (`v0.8 / v0.8.1 / v1.0-rc2` + `unseen_demo_2026-11-15_26_epoxy_imogolite`)
- **Validation Gate**: 60 / 60 official `validate_current.py` (`0 errors`) + 60 / 60 official `validate_text_evidence.py` (`0 errors`); 100.00% (`1,845 / 1,845`) numeric literal verification against verbatim paper excerpts
- **Scale**: **3,862 entities** (`MC=622`, `PC=294`, `TP=513`, `PR=1,953`, `ME=480`) + **3,888 verbatim evidence records** (`ME.support_list`: `348 / 480`)
- **Downstream Safety Indexes**:
  - `BATCH004_CROSS_PAPER_ENTITY_INDEX.csv`: cross-paper global namespace `<paper_id>::<local_id>`
  - `BATCH004_INCOMPLETE_TERNARY_INDEX.csv`: 552 incomplete-ternary `PropertyRecord`s cleanly isolated without fabricated links
  - `BATCH004_SUSPECTED_DERIVED_VALUES_REVIEW.csv`: 16 suspected AI-derived values quarantined out of `entities.json` into `review.json`
