# PolyWiki Batch003 Master Database (`Batch003_Failed4_Master_v1.1`)

- **Generated At**: `2026-11-27T22:47:43+08:00`
- **Aligned Official Baseline**: `PolyFT/PolyWiki-Extraction-Skill` @ `a5852abc7457fa745e732d5116ff9274fdf849ba` (`v0.8 / v0.8.1 / v1.0-rc2` + `unseen_demo_2026-11-15_26_epoxy_imogolite`)
- **Predecessor Snapshot**: `Batch003_Failed4_Master_v1.0` (preserved untouched)
- **Owner Approval**: `vanyoungyeah89` (21-item owner self-review approval + Option 1 lossless v1.1 format standardization approval)

## Directory Layout (Strict 5-File Layered Structure per Paper)

- `papers/Paper15|Paper16|Paper17|Paper19/`: strictly 5 canonical files (`entities.json`, `evidence.jsonl`, `review.json`, `source_manifest.json`, `validation_report.json`)
- `reports/Paper19/`: Paper19 coverage statistics (`Paper19_Quantitative_Fact_Coverage.csv`, `coverage_stats.json`)
- `BATCH003_CROSS_PAPER_INDEX.csv`: external cross-paper global index (`<paper_id>::<local_entity_id>`)
- `IMPORT_MANIFEST.json`: SHA-256 inventory and official validator gate summary
- `V1_1_STANDARDIZATION_DIFF_REPORT.md`: lossless field-level standardization audit trail
