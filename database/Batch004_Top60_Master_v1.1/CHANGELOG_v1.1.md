# Batch004_Top60_Master_v1.1 修订说明（CHANGELOG）

- **生成时间**：`2026-11-28T11:25:28+08:00`
- **来源基线**：基于冻结版本 `Batch004_Top60_Master_v1.0` 独立新建（`v1.0` 保持 100% 零改动）
- **科学核验状态**：`scientifically_verified = false`，`knowledge_base_approved = false`，`curation_status = "provisional_candidate_v1.1"`
- **结构与证据校验**：官方 `validate_current.py` **60 / 60（0 structural_errors）**；官方 `validate_text_evidence.py` **60 / 60（0 text_evidence_errors）**（二者均不等于人工科学认证）。

## 逐项实体与证据修订明细（共 20 项）

| 问题编号 | 论文 | 修改文件 | 目标字段 | 原始值（`v1.0`） | 修订值（`v1.1`） | 审核状态 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `OPEN-01` | `B004_P59` | `papers/B004_P59/evidence.jsonl` | `EV-000037.source_excerpt` | Sodium lignosulfonate (DS10, Domsjö, Sweden), softwood kraft lignin (SKL, B | The modulus of rupture (MOR) values were 38 ± 7, 30.0 ± 7, and22 ± 10 MPa f | `PROGRAM_BUG_FIXED_PENDING_HUMAN_SIGNOFF` |
| `OPEN-07` | `B004_P07` | `papers/B004_P07/evidence.jsonl` | `EV-000018.source_excerpt` | **Fig. 5 (Caption Text):** The flexible underwater capillary adhesive.a The | Finally, we used the selective fluorination and plasma treatment to render  | `PROGRAM_BUG_FIXED_PENDING_HUMAN_SIGNOFF` |
| `OPEN-08` | `B004_P58` | `papers/B004_P58/entities.json` | `PropertyRecord::PR-2a-6a-yield` | value=7.0 % with leaked review_flag in entities.json | Quarantined to review.json (EV-000023 marked RETIRED audit-only) | `QUARANTINED_PENDING_HUMAN_ADJUDICATION` |
| `OPEN-02` | `B004_P15` | `papers/B004_P15/entities.json` | `ProcessCondition::PC-acidic-degradation.stage` | processing | synthesis | `REMEDIATED_PER_CURRENT_MD_PENDING_HUMAN_SIGNOFF` |
| `OPEN-02` | `B004_P52` | `papers/B004_P52/entities.json` | `ProcessCondition::PC-MODEL-TRANSAMIDATION.stage` | processing | synthesis | `REMEDIATED_PER_CURRENT_MD_PENDING_HUMAN_SIGNOFF` |
| `OPEN-02` | `B004_P03` | `papers/B004_P03/entities.json` | `ProcessCondition::PC_posttreatment_80C_residual_monomer_removal.stage` | synthesis | post-treatment | `REMEDIATED_PER_CURRENT_MD_PENDING_HUMAN_SIGNOFF` |
| `OPEN-02` | `B004_P03` | `papers/B004_P03/entities.json` | `ProcessCondition::PC_water_immersion.stage` | processing | post-treatment | `REMEDIATED_PER_CURRENT_MD_PENDING_HUMAN_SIGNOFF` |
| `OPEN-02` | `B004_P27` | `papers/B004_P27/entities.json` | `ProcessCondition::PC-shelf-storage.stage` | processing | post-treatment | `REMEDIATED_PER_CURRENT_MD_PENDING_HUMAN_SIGNOFF` |
| `OPEN-03` | `B004_P44` | `papers/B004_P44/entities.json` | `MechanismEvidence::ME-surface-hydrophobicity-water-drainage-adhesion.support_list` | ["PR-PAE13T-adhesion-glass", "PR-PAE13T-adhesion-iron", "PR-PAE13T-adhesion | ["PR-PAE13T-adhesion-glass", "PR-PAE0T-adhesion-glass-underwater"] | `PRUNED_TO_TEXT_EXPLICIT_PENDING_HUMAN_SIGNOFF` |
| `OPEN-03` | `B004_P44` | `papers/B004_P44/entities.json` | `MechanismEvidence::ME-energy-dissipation-tough-adhesion.support_list` | ["PR-PAE13T-adhesion-glass", "PR-PAE13T-adhesion-iron", "PR-PAE13T-adhesion | [] | `PRUNED_TO_TEXT_EXPLICIT_PENDING_HUMAN_SIGNOFF` |
| `OPEN-03` | `B004_P44` | `papers/B004_P44/entities.json` | `MechanismEvidence::ME-peha-content-tradeoff-adhesion.support_list` | ["PR-PAE13T-adhesion-glass", "PR-PAE13T-adhesion-iron", "PR-PAE13T-adhesion | [] | `PRUNED_TO_TEXT_EXPLICIT_PENDING_HUMAN_SIGNOFF` |
| `OPEN-03` | `B004_P44` | `papers/B004_P44/entities.json` | `MechanismEvidence::ME-preload-water-exclusion-adhesion.support_list` | ["PR-PAE13T-adhesion-glass", "PR-PAE13T-adhesion-iron", "PR-PAE13T-adhesion | [] | `PRUNED_TO_TEXT_EXPLICIT_PENDING_HUMAN_SIGNOFF` |
| `OPEN-03` | `B004_P44` | `papers/B004_P44/entities.json` | `MechanismEvidence::ME-temperature-chain-mobility-adhesion.support_list` | ["PR-PAE13T-adhesion-glass", "PR-PAE13T-adhesion-iron", "PR-PAE13T-adhesion | [] | `PRUNED_TO_TEXT_EXPLICIT_PENDING_HUMAN_SIGNOFF` |
| `OPEN-03` | `B004_P44` | `papers/B004_P44/entities.json` | `MechanismEvidence::ME-solvent-exchange-duration-phase-separation.support_list` | ["PR-PAE13T-WCA", "PR-PAE0T-WCA", "PR-PAE13T-adhesion-glass", "PR-PAE13T-ad | [] | `PRUNED_TO_TEXT_EXPLICIT_PENDING_HUMAN_SIGNOFF` |
| `OPEN-03` | `B004_P44` | `papers/B004_P44/entities.json` | `MechanismEvidence::ME-salt-neutralization-adhesion-reduction.support_list` | ["PR-PAE13T-adhesion-glass", "PR-PAE13T-adhesion-iron", "PR-PAE13T-adhesion | [] | `PRUNED_TO_TEXT_EXPLICIT_PENDING_HUMAN_SIGNOFF` |
| `OPEN-03` | `B004_P44` | `papers/B004_P44/entities.json` | `MechanismEvidence::ME-hofmeister-seawater-stiffening.support_list` | ["PR-PAE13T-swelling-ratio-water", "PR-PAE0T-swelling-ratio-water", "PR-PAE | [] | `PRUNED_TO_TEXT_EXPLICIT_PENDING_HUMAN_SIGNOFF` |
| `OPEN-03` | `B004_P44` | `papers/B004_P44/entities.json` | `MechanismEvidence::ME-metal-coordination-bond-energy.support_list` | ["PR-PAE13T-adhesion-glass", "PR-PAE13T-adhesion-iron", "PR-PAE13T-adhesion | ["PR-PAE13T-adhesion-iron", "PR-PAE13T-adhesion-pigskin"] | `PRUNED_TO_TEXT_EXPLICIT_PENDING_HUMAN_SIGNOFF` |
| `OPEN-03` | `B004_P44` | `papers/B004_P44/entities.json` | `MechanismEvidence::ME-wca-nonmonotonic-peha.support_list` | ["PR-PAE13T-WCA", "PR-PAE0T-WCA"] | [] | `PRUNED_TO_TEXT_EXPLICIT_PENDING_HUMAN_SIGNOFF` |
| `OPEN-03` | `B004_P44` | `papers/B004_P44/entities.json` | `MechanismEvidence::ME-repeated-contact-area-oxidation.support_list` | ["PR-PAE13T-adhesion-glass", "PR-PAE13T-adhesion-iron", "PR-PAE13T-adhesion | [] | `PRUNED_TO_TEXT_EXPLICIT_PENDING_HUMAN_SIGNOFF` |
| `OPEN-03` | `B004_P44` | `papers/B004_P44/entities.json` | `MechanismEvidence::ME-teng-working-principle.support_list` | ["PR-PAE13TC05-TENG-Voc", "PR-PAE13TC05-TENG-Isc"] | [] | `PRUNED_TO_TEXT_EXPLICIT_PENDING_HUMAN_SIGNOFF` |

> 注：另有 **9 条** `OPEN-02` 边界工艺在对应论文 `review.json` 中显式标记 `STAGE_AMBIGUOUS_PENDING_HUMAN_REVIEW`（未静默改写）；全部 **16 条** `OPEN-04` 隔离记录已逐条生成新裁定记录写入 `OPEN04_16_RECORDS_READJUDICATION.csv` 与各篇 `review.json`（未做批量解除隔离）。
