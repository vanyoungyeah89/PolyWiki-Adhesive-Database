# OPEN-01 & OPEN-07 原文证据独立复核报告

- **复核时间**：`2026-11-28T11:53:47+08:00`
- **核查对象**：`B004_P59 EV-000037`（`OPEN-01`）与 `B004_P07 EV-000018`（`OPEN-07`）
- **复核原则**：独立对照原始冻结 Markdown、核验精确行号、数值/单位/物理量一致性，确认无跨章节错链并保留完整原始错误与修复记录。

---

## 一、`OPEN-01`：`B004_P59 EV-000037`（`PR-particleboard-MOR-70-lignin`）

| 核查项 | 复核实测结果 | 判定 |
| :--- | :--- | :---: |
| **目标 PropertyRecord** | `property = modulus_of_rupture`, `value = 22`, `uncertainty = ± 10`, `unit = MPa` | PASS |
| **原文精确行号** | `B004_P59_full.md` **L[62]**（`Results and discussion – Mechanical performance of plywood and sawdust-based boards`） | PASS |
| **原始错误摘录（`v1.0` 已保留于 `review.json`）** | `Sodium lignosulfonate (DS10, Domsjö, Sweden), softwood kraft lignin (SKL, BioPiva 100, UPM, Finland), zein (22–24 kDa, Sigma Aldrich), sulfuric acid (VWR, Sweden), sodium hydroxide...`（误链至 Materials 章节 `zein (22–24 kDa)`） | 已留痕 |
| **修复后逐字摘录（`v1.1`）** | `The modulus of rupture (MOR) values were 38 ± 7, 30.0 ± 7, and22 ± 10 MPa for the adhesive formulations containing 30, 50, and 70 lignin, respectively (Fig. 4g).` | PASS |
| **物理量纲一致性** | `v1.1` 摘录单位 `MPa`（stress）与目标 `MPa` 完全一致；`parser v2` 对 `v1.1` 匹配 = `True`，对 `v1.0` 错链 `zein (22–24 kDa)` 匹配 = `False`（正确拒绝） | PASS |
| **跨章节错链检查** | 摘录命中唯一行 L62，位于声明章节内，无跨章节错链；官方 `validate_text_evidence.py` = `0 errors` | PASS |

---

## 二、`OPEN-07`：`B004_P07 EV-000018`（`PR_WCA_CENTRAL_CIRCLE_AL`）

| 核查项 | 复核实测结果 | 判定 |
| :--- | :--- | :---: |
| **目标 PropertyRecord** | `property = water_contact_angle`, `value = ~2`, `unit = °` | PASS |
| **原文精确行号** | `B004_P07_full.md` **L[32]**（`Results and discussion, 'Surface design and wettability characterization'`） | PASS |
| **原始错误摘录（`v1.0` 已保留于 `review.json`）** | `**Fig. 5 (Caption Text):** The flexible underwater capillary adhesive.a The construction of flexible underwater capillary adhesives on commercial Al tape that is treated with hybri...`（误链至 L106 Fig. 5 图注 `width of air ring is set at 2 mm`） | 已留痕 |
| **修复后逐字摘录（`v1.1`）** | `Finally, we used the selective fluorination and plasma treatment to render the surface with a hybrid wettability, as exemplified by the water contact angles at the central circle (with a radius \documentclass[12pt]{minimal} \usepackage{amsmath} \usepackage{was...`（完整包含 `being ~2° and ~162°, respectively (see the left panel of Fig. 2b).`） | PASS |
| **物理量纲一致性** | `v1.1` 摘录单位 `°`（angle）与目标 `°` 完全一致；`parser v2` 对 `v1.1` 匹配 = `True`（保留比较符 `~`），对 `v1.0` 错链 `2 mm` 匹配 = `False`（正确拒绝） | PASS |
| **跨章节错链检查** | 摘录命中唯一行 L32，位于声明章节内，无跨章节错链；官方 `validate_text_evidence.py` = `0 errors` | PASS |

---

## 三、复核结论

两项 Evidence 跨章节错链均已在 `Batch004_Top60_Master_v1.1` 中准确修复，底层禁止单数字模糊重链规则已由 17 项回归测试锁定；原始错误摘录与修订理由均完整保留于对应论文 `review.json["round2_remediation"]`。待项目负责人确认签核。
