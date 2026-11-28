# Batch004_Top60_Master_v1.2 终版收口修订日志（Round-4 Owner-Approved Closure）

- **生成时间**：`2026-11-28T12:58:14+08:00`
- **负责人归档审批**：`vanyoungyeah89`（Owner Approved Round-4 Plan 1+ on `2026-11-28`）
- **历史基线保护**：`Batch004_Top60_Master_v1.0` 100% 冻结不动；Round-2 过渡版 `v1.1` 永久保留于 Git Tag `archive/batch004-v1.1-round2`；Round-3 审核材料保留于 `review_materials/Batch004_Round3_Owner_Review/` 与 Tag `archive/batch004-round3-review`。
- **官方双校验实测**：`validate_current.py` = **60 / 60（0 structural_errors）**；`validate_text_evidence.py` = **60 / 60（0 text_evidence_errors）**；新增回归测试 `17 / 17 OK`。
- **最终实体规模**：`MC=622`、`PC=294`、`TP=513`、`PR=1957`、`ME=480`（总计 **3866** 条实体，**3893** 条逐字原文证据；`entities.json` 中 `v01_2` 词面注入 `ME-PR` 污染 = **0**，125 条高置信同段候选保存于 `OPEN09_HIGH_CONFIDENCE_COLOCATED_CANDIDATES_125.csv` 与各篇 `review.json`）。

## 负责人批准的 6 项收口裁定执行清单

| 问题编号 | 作用范围 | 目标对象 | 执行动作 | 说明 |
| :--- | :--- | :--- | :--- | :--- |
| `OPEN-01` | `B004_P59` | `EV-000037` | `OWNER_CONFIRMED_V1_1_FIX` | Owner confirmed restoration of L62 'and22 ± 10 MPa' verbatim excerpt (fixing v1.0 mislink to zein 22-24 kDa). |
| `OPEN-07` | `B004_P07` | `EV-000018` | `OWNER_CONFIRMED_V1_1_FIX` | Owner confirmed restoration of L32 '~2°' contact angle verbatim excerpt (fixing v1.0 mislink to Fig. 5 2 mm). |
| `OPEN-04` | `B004_P14` | `PropertyRecord::PR-SWITCH-RATIO` | `RESTORED_REGEX_FALSE_POSITIVE` | Restored value=>2000  per Owner approval (verified by parser v2). |
| `OPEN-04` | `B004_P41` | `PropertyRecord::PR-DFT-BINDING-ENERGY` | `RESTORED_REGEX_FALSE_POSITIVE` | Restored value=−11.56 kcal mol^-1 per Owner approval (verified by parser v2). |
| `OPEN-04` | `B004_P59` | `PropertyRecord::PR-green-eco-scale` | `RESTORED_REGEX_FALSE_POSITIVE` | Restored value=94  per Owner approval (verified by parser v2). |
| `OPEN-04` | `B004_P60` | `PropertyRecord::PR-010` | `RESTORED_REGEX_FALSE_POSITIVE` | Restored value=1.19 dimensionless per Owner approval (verified by parser v2). |
| `OPEN-04` | `B004_P60` | `PropertyRecord::PR-013` | `RESTORED_REGEX_FALSE_POSITIVE` | Restored value=1.27 dimensionless per Owner approval (verified by parser v2). |
| `OPEN-02` | `B004_P23` | `ProcessCondition::PC-UIO-TA-synthesis.stage` | `processing -> synthesis` | Zr4+ + BDC + TA coordination MOF synthesis forms new coordination-polymer identity (CURRENT.md §3). |
| `OPEN-02` | `B004_P29` | `ProcessCondition::PC_F30_Fe3O4C_prep.stage` | `processing -> synthesis` | In-situ UV photopolymerization of liquid monomer precursor (with concurrent magnetic alignment/molding noted in review.json). |
| `OPEN-02` | `B004_P29` | `ProcessCondition::PC_F60_Fe3O4C_prep.stage` | `processing -> synthesis` | In-situ UV photopolymerization of liquid monomer precursor (with concurrent magnetic alignment/molding noted in review.json). |
| `OPEN-02` | `B004_P29` | `ProcessCondition::PC_F80_Fe3O4C_prep.stage` | `processing -> synthesis` | In-situ UV photopolymerization of liquid monomer precursor (with concurrent magnetic alignment/molding noted in review.json). |
| `OPEN-02` | `B004_P29` | `ProcessCondition::PC_PSA_prep.stage` | `processing -> synthesis` | In-situ UV photopolymerization of liquid monomer precursor in PET-protected mold. |
| `OPEN-02` | `B004_P29` | `ProcessCondition::PC_joint_F80_prep.stage` | `processing -> synthesis` | In-situ UV curing/polymerization of liquid monomer precursor between glass plates. |
| `OPEN-02` | `B004_P48` | `ProcessCondition::BAP-film-UV-curing.stage` | `processing -> synthesis` | UV crosslinking/polymerization of precursor solution in mold (with concurrent casting noted in review.json). |
| `OPEN-02` | `B004_P43` | `ProcessCondition::PC-electrochemical-activation-PFSA-Cu.stage` | `processing -> post-treatment` | Constant-current 0.1 mA electrochemical activation of pre-formed PFSA film on Cu substrates. |
| `OPEN-02` | `B004_P50` | `ProcessCondition::PU-PxHy-chemical-recycling.stage` | `CONFIRMED_synthesis` | Owner confirmed synthesis: 80 °C DMF triggers dynamic phenol-carbamate bond cleavage for chemical recycling (CURRENT.md §3). |
| `OPEN-08` | `B004_P58` | `PropertyRecord::PR-2a-6a-yield` | `OWNER_CONFIRMED_KEEP_QUARANTINED` | Kept quarantined in review.json; neither 7.0% nor intermediate-6a 53% written to MC-bisdiazirine-2a. |
| `OPEN-09` | `59_PAPERS_EXCL_P44` | `MechanismEvidence.support_list` | `PLAN_1_PLUS_ROLLBACK_1190_V01_2_LINKS` | Rolled back all 1,190 v01_2 lexical links from entities.json into review.json dual pools (125 high-confidence co-located candidates + 1,065 retired noise); retained 371 native v01_1 links tagged LLM_NATIVE_UNVERIFIED. |
