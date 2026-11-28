# Batch004 Round-3 项目负责人人工审核材料包（`Batch004_Round3_Owner_Review`）

- **唯一人工科学审核负责人**：项目负责人（用户本人）——不引入外部专家签字门槛
- **生成时间**：`2026-11-28T11:53:47+08:00`
- **官方科学基准**：`PolyFT/PolyWiki-Extraction-Skill` `v1.0-rc2`（Commit `a5852abc7457fa745e732d5116ff9274fdf849ba`）
- **版本隔离状态**：`Batch004_Top60_Master_v1.0`、`Batch004_Top60_Master_v1.1`、rev.2、`proposal/adhesive-domain-v0.1`、`fix/batch004-round2-remediation` 均 **100% 只读未改动**；本目录仅存放供负责人逐项裁定的审核材料，全部数据维持 **`provisional`** 状态。

## 本目录文件导航（8 个完整文件）

| 文件名 | 对应问题 | 核心内容 |
| :--- | :--- | :--- |
| `README.md` | 总览 | 本目录导航与只读边界说明 |
| `OPEN04_Regex_Review.csv` | `OPEN-04`（5 条正则误报） | 逐条展示原始 PR、原文行号、完整摘录、原隔离原因、`parser v2` 识别结果、干扰检查与建议（未自动恢复） |
| `OPEN02_Stage_Review.csv` | `OPEN-02`（9 条边界工艺） | 逐条对照 `CURRENT.md` §三给出工艺描述、原文证据、候选分类与待裁定问题（未自动修改） |
| `OPEN08_Value_Conflict_Review.md` | `OPEN-08`（`B004_P58` 产率冲突） | 深度拆解 `7.0%`（环己烷加成物 `9`）vs `53%`（酮中间体 `6a`）七维上下文，说明为何禁直接改写（保持隔离） |
| `OPEN09_ME_PR_Full_Audit.csv` | `OPEN-09`（剩余 59 篇 ME-PR） | 全部 1561 条 `ME–PR` 链接逐条溯源（`v01_1` 原生 vs `v01_2` 词面注入）与风险初评，`Owner_decision` 全留空 |
| `OPEN09_Summary.md` | `OPEN-09`（59 篇总览） | 59 篇全局指标与逐篇高风险排序表（共检出 1109 条高风险链接、1190 条 `v01_2` 词面注入） |
| `OPEN01_OPEN07_Evidence_Review.md` | `OPEN-01` & `OPEN-07` | `B004_P59 EV-000037` 与 `B004_P07 EV-000018` 修复后逐行独立复核确认 |
| `OWNER_DECISION_TEMPLATE.md` | 负责人一站式裁定表 | 供你本人勾选签核的简洁决策模板（填完直接发回即可执行） |
