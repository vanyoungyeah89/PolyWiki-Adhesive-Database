# 项目负责人（本人）人工科学裁定表（Round-3 Decision Template）

> **使用说明**：你是本项目唯一人工科学审核负责人。只需在下方 `[ ]` 中勾选你的裁定（或直接用一句话回复编号），AI 将严格按你的明确裁定执行，**绝不越权自动修改**。

---

## 一、`OPEN-01` & `OPEN-07`（2 条 Evidence 错链修复确认，详见 `OPEN01_OPEN07_Evidence_Review.md`）
- `B004_P59 EV-000037`（`and22 ± 10 MPa` 恢复至 L62）：`[ ] 确认认可` / `[ ] 需进一步核查`
- `B004_P07 EV-000018`（`~2°` 接触角恢复至 L32）：`[ ] 确认认可` / `[ ] 需进一步核查`

## 二、`OPEN-04`（5 条审计正则误报，详见 `OPEN04_Regex_Review.csv`；当前仍保持隔离）
- `B004_P14 PR-SWITCH-RATIO`（`>2000`，原文 `over 2000.`）：`[ ] 批准恢复进 entities.json` / `[ ] 继续隔离`
- `B004_P41 PR-DFT-BINDING-ENERGY`（`−11.56 kcal mol^-1`，原文 `ΔE = − 11.56`）：`[ ] 批准恢复` / `[ ] 继续隔离`
- `B004_P59 PR-green-eco-scale`（`94`，原文 `score of 94.`）：`[ ] 批准恢复` / `[ ] 继续隔离`
- `B004_P60 PR-010`（`1.19`，原文 `Ð_M = 1.19.`）：`[ ] 批准恢复` / `[ ] 继续隔离`
- `B004_P60 PR-013`（`1.27`，原文 `Ð_M = 1.27.`）：`[ ] 批准恢复` / `[ ] 继续隔离`

## 三、`OPEN-02`（9 条双属性边界 `stage`，详见 `OPEN02_Stage_Review.csv`；当前未修改）
- `B004_P23 PC-UIO-TA-synthesis`（当前 `processing`）：`[ ] 改为 synthesis` / `[ ] 保留 processing` / `[ ] 维持待审`
- `B004_P29` 5 条模内原位光聚合（`PC_F30/F60/F80/PSA/joint_prep`，当前 `processing`）：`[ ] 统一改为 synthesis` / `[ ] 统一保留 processing` / `[ ] 维持待审`
- `B004_P43 PC-electrochemical-activation-PFSA-Cu`（当前 `processing`）：`[ ] 改为 post-treatment` / `[ ] 保留 processing` / `[ ] 维持待审`
- `B004_P48 BAP-film-UV-curing`（当前 `processing`）：`[ ] 改为 synthesis` / `[ ] 改为 post-treatment` / `[ ] 保留 processing` / `[ ] 维持待审`
- `B004_P50 PU-PxHy-chemical-recycling`（当前 `synthesis`）：`[ ] 保留 synthesis` / `[ ] 改为 processing` / `[ ] 维持待审`

## 四、`OPEN-08`（`B004_P58 PR-2a-6a-yield` 数值 `7.0%` vs `53%` 且材料为中间体 `6a`，详见 `OPEN08_Value_Conflict_Review.md`）
- `[ ] 选项 A`：继续保持隔离在 `review.json`（最稳妥，不引入半步中间体产率风险）
- `[ ] 选项 B`：新建中间体 `6a` 节点并将 `53%` 准确归属至 `6a`
- `[ ] 选项 C`：其他说明：________________

## 五、`OPEN-09`（剩余 59 篇 `ME.support_list`，共 1561 条链接，其中 `v01_2` 词面脚本注入 1190 条、高风险 1109 条）
- `[ ] 方案 1（最干脆推荐）`：**全量回退全部 1190 条 `v01_2` 离线词面脚本注入链接**（仅保留 `v01_1` 模型原生抽取的 371 条链接，并把被回退的链接完整留档在 `review.json` 中），彻底根除词面过度挂载风险！
- `[ ] 方案 2（精准剪枝）`：只移除 `OPEN09_ME_PR_Full_Audit.csv` 中标为 `HIGH_RISK_*` 的 1109 条高风险链接，其余在 `review.json` 保留待审。
- `[ ] 方案 3（逐条手选）`：由我本人在 `OPEN09_ME_PR_Full_Audit.csv` 的 `Owner_decision` 列填写后再执行。

## 六、远端推送授权（全部完成后再执行）
- 个人私有仓库 `vanyoungyeah89/PolyWiki-Adhesive-Database`：`[ ] 暂不推送` / `[ ] 裁定落地后推送`
- 导师官方仓库 `PolyFT/PolyWiki-Extraction-Skill` 轻量提案分支：`[ ] 暂不推送` / `[ ] 确认分支名后推送（不动 main、不提 PR）`
