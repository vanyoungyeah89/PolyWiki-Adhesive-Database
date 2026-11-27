# Batch003 Master v1.0 → v1.1 Lossless Format Standardization Report

- **Timestamp**: `2026-11-27T22:47:43+08:00`
- **Target Spec**: `docs/JSON_DATA_LAYER_DESIGN_V08.md`, `docs/FIVE_ENTITY_FIELD_SCHEMA_REDESIGN_V081.md`, `benchmarks/unseen_demo_2026-11-15_26_epoxy_imogolite/` (`PolyFT/PolyWiki-Extraction-Skill` @ `a5852abc7457fa745e732d5116ff9274fdf849ba`)
- **Lossless Assertions**: 100% Entity IDs preserved; 100% `PropertyRecord` values/units/ranges/uncertainties preserved; 11 incomplete-ternary `PropertyRecord` missing links preserved without fabrication; all Retired evidence preserved; zero `unknown` placeholders; zero `chemical_identity_v04`; zero `_L<line>` audit suffixes in `entities.json`.

## Per-Paper Summary

| Paper | MC | PC | TP | PR | ME | Evidence | `validate_current` Errors | `validate_current` Reviews | `validate_text_evidence` Errors | `MechanismEvidence.support_list` Linked | Field Migrations | `target_field_path` Synced |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :---: | ---: | ---: |
| Paper15 | 15 | 8 | 9 | 50 | 6 | 90 | 0 | 0 | 0 | 5/6 | 12 | 0 |
| Paper16 | 16 | 16 | 6 | 53 | 12 | 107 | 0 | 6 | 0 | 11/12 | 2 | 0 |
| Paper17 | 13 | 4 | 10 | 12 | 3 | 46 | 0 | 2 | 0 | 3/3 | 3 | 0 |
| Paper19 | 31 | 15 | 18 | 42 | 10 | 133 | 0 | 4 | 0 | 9/10 | 64 | 3 |

## Six Standardization Actions Applied

1. **`MechanismEvidence.support_list`**: Added verified, text-grounded `PropertyRecord` links across 28/31 mechanisms; 3 purely qualitative mechanisms (`ME-bubble-shielding`, `ME-P16-12`, `ME-P19-03`) honestly retain `support_list: []` with zero fabricated links.
2. **`TestProtocol` Unification**: Populated all 17 missing `technique` fields in `Paper19` directly from verbatim descriptions; unified `standard`, `instrument`, `specimen`, `reported_repetitions`, and `conditions` across all 4 papers (consolidating 20+ scattered top-level fields in `Paper19` and mixed list/dict `parameters` in `Paper15/16/17`); migrated `TP-thermal-Tg` SI pointer to `review.json`.
3. **`ProcessCondition` Unification**: Unified `material`, `stage`, `description`, `inputs`, `operations` (structured `{order, operation}` replacing `ordered_operations`), and `conditions`; eliminated line-number field-name leaks (`duration_results_L53`, `duration_methods_L101`, `microwave_power_W_methods_L131`, `microwave_power_W_fig3_caption_L53`, `irradiation_duty_cycle_methods_L131`) while preserving all conflicting values verbatim in `conditions.*_reported_values` and `review.json`.
4. **`PropertyRecord` Cleanup**: Consolidated scattered context fields (`substrate`, `specimen`, `soaking_time`, `environment`, `temperature`, `filler_content`, `irradiation`, `value_basis`, `value_qualifier`, `test_conditions`) into unified `conditions`; migrated Paper15 `PR-adhesion-PI-80C-40min` `L53` audit note into `review.json`.
5. **`MaterialComposition` Cleanup**: Migrated `Paper17` `alternate_spelling_in_source` (`L87`/`L109`/`L47`) and `Paper19` self-invented `entity_classification` to `review.json`; folded `Paper15` `approximate_thickness` into `description`.
6. **Top-Level Metadata & Directory Purity**: Added `source_doi` to all 4 `entities.json` files matching `unseen_demo26`; moved `Paper19` coverage files to `reports/Paper19/` so every `papers/PaperXX/` directory strictly holds the 5 canonical layered files.
