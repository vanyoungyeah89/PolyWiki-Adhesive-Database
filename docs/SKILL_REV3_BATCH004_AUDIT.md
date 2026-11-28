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

---

# Batch004 Round-2 定向缺陷修复总报告（OPEN-01 ～ OPEN-08）

- **版本**：`Batch004_Top60_Master_v1.1`（独立候选版本，`v1.0` 100% 冻结未改）
- **官方科学依据**：`PolyFT/PolyWiki-Extraction-Skill` `v1.0-rc2`（Commit `a5852abc7457fa745e732d5116ff9274fdf849ba`）`SKILL.md` 与 `specification/CURRENT.md`
- **底层修复模块**：`scripts/round2_fidelity_audit_lib.py` + `tests/test_batch004_round2_remediation.py`

## 1. 五层职责严格分离报告（不合并为单一通过率）

| 分层维度 | 本轮实测结果 | 说明 |
| :--- | :--- | :--- |
| **A. 程序解析层** | 17/17 新增回归测试通过 | 修复句末句号 `(?![0-9.])`、负号空格 `− 11.56`、Unicode 中点科学计数法、XML 粘连词 `and22`、物理量纲兼容校验；永久禁用跨全文单数字模糊重链、关键词自动写 `stage`、词面自动写 `ME.support_list` |
| **B. 结构校验层** | **60 / 60**（`0 structural_errors`） | 未修改官方 `validate_current.py` CLI 实跑通过；不等于科学认证 |
| **C. 原文证据层** | **60 / 60**（`0 text_evidence_errors`） | 未修改官方 `validate_text_evidence.py` 对照原始冻结 Markdown 逐字通过；修复 `B004_P59 EV-000037` 与新发现的 `B004_P07 EV-000018` 错误重链；复核全部 8+3 条截断摘录 |
| **D. 科学分类与机理边界层** | 5 处 `stage` 纠错 + 9 处边界标审；`B004_P44` 剪除 69 条词面过度挂载（76 → 7）；`B004_P58` 隔离 1 条错值与泄漏 `review_flag` | 全部对照原始论文 Markdown 逐段核验，遵循 `CURRENT.md` §三/§四/§六 |
| **E. 人工裁定状态** | **`provisional`（尚未完成专家手签）** | `scientifically_verified = false`，`knowledge_base_approved = false`；16 条隔离记录逐条生成新裁定，未做批量解除隔离 |

## 2. 逐项问题修复摘要

1. **OPEN-01（`B004_P59 EV-000037` 错误重链）**：恢复 `B004_P59_full.md` L62 逐字句（含 `and22 ± 10 MPa`），并在 `round2_fidelity_audit_lib.py` 中永久废止跨全文单数字模糊重链、强制物理量纲兼容校验（`MPa` 不得匹配 `kDa`）。
2. **OPEN-07（新发现｜`B004_P07 EV-000018` 错误重链）**：在“额外检查 8 条截断摘录”中查出 `v1.0` 同类错误——`~2°` 接触角曾被错误重链至 L106 Fig. 5 图注（`width of air ring is set at 2 mm`）。已在 `v1.1` 恢复为 L32 逐字句（`being ~2° and ~162°, respectively`），并在回归测试锁定 `°` 不得匹配 `mm`。
3. **OPEN-08（新发现｜`B004_P58 PR-2a-6a-yield` 数值错配与 `review_flag` 泄漏）**：在“额外检查”中查出 `PR-2a-6a-yield` 值为 `7.0%`，与 L40 逐字原文 `53% of pure 6a` 矛盾（`v1.0` 将 `7.0` 误匹配至 `homodimer 7`），且 `entities.json` 含违规泄漏键 `review_flag`。已在 `v1.1` 将其安全隔离至 `review.json` 并将 `EV-000023` 标为 `RETIRED` 审计保留，未擅自猜测改写为 `53%`。
4. **OPEN-02（全部 58 条 `ProcessCondition.stage` 一致性复核）**：
   - 依官方 `CURRENT.md` §三逐条复核全部 58 条记录：**44 条**一致、**5 条**确证错分已修复（`B004_P15 PC-acidic-degradation` → `synthesis`、`B004_P52 PC-MODEL-TRANSAMIDATION` → `synthesis`、`B004_P03 PC_posttreatment_80C_residual_monomer_removal` → `post-treatment`、`B004_P03 PC_water_immersion` → `post-treatment`、`B004_P27 PC-shelf-storage` → `post-treatment`）、**9 条**兼具化学与物理特征的边界工艺在 `review.json` 显式标为 `STAGE_AMBIGUOUS_PENDING_HUMAN_REVIEW`。
5. **OPEN-03（`B004_P44` 15×26 ME-PR 逐段审查矩阵）**：详见 `B004_P44_ME_PR_REVIEW_MATRIX.csv`。逐段对照 `B004_P44_full.md` L28–L118，剪除 **69 条** 无正文依据的词面过度挂载（76 → **7** 条显式支撑链接；12/15 条 `ME` 诚实保持 `support_list = []`），全部原始链接与剪除理由完整保留于 `B004_P44/review.json`。
6. **OPEN-04（审计正则修复与 16 条隔离记录逐条再裁定）**：详见 `OPEN04_16_RECORDS_READJUDICATION.csv`。修复后的解析器在 `>2000.`、`− 11.56`、`94.`、`1.19.`、`1.27.` 全部通过且正确拒绝 3 条确证 AI 算术派生；全部 16 条均未做批量解除隔离，按 4 类分别给出逐条裁定结论交人工终审。
7. **额外检查：8 条截断修复 + 3 条隔离截断**：`B004_P28` 6 条宽表行（L51/L52）全部核实数值/单位/上下文完整无误；`B004_P07 EV-000018`（OPEN-07）与 `B004_P58 EV-000023`（OPEN-08）已查明并如实处置；隔离区 3 条（`B004_P07 ~162°` L32、`B004_P20 0.108 mN` L44、`B004_P31` L56 文献 Chang 窗口）均已逐条核对原文并留存精确裁定。
