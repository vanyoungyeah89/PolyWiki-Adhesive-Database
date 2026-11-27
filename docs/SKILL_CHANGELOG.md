# Skill Changelog (`docs/SKILL_CHANGELOG.md`)

## `v1.0-rc2-Batch003-Proposal`（2026-11-27｜Status: `PROPOSED_NOT_APPROVED`）

- **上游基线**：`PolyFT/PolyWiki-Extraction-Skill` `v1.0-rc2`（分支 `main`，Commit `a5852abc7457fa745e732d5116ff9274fdf849ba`）。
- **变更性质**：独立衍生文档最小文字澄清提案；未修改导师官方仓库，未改变五实体模型、字段骨架、五文件输出集合、官方 Validator、官方测试或经验库状态（`active=0`）。
- **新增澄清内容**（详见 `skill/proposed/SKILL_PATCH.diff` 与 `docs/SKILL_IMPROVEMENT_PROPOSAL.md`）：
  1. 澄清单文件输入触发 `single_input_identity` 规范化时，须在 `review.json` 保留原始回写名并独立逐条核对原文行号，不得将规范化等同于科学核验通过（依据：Paper19 `EV-000001`–`EV-000073` 与官方 `234/235` 测试差异）；
  2. 澄清逐字摘录严禁剥离标题标记跨空行拼接不连续段落，疑似原文单位/排版错误（如 `'200 µ inch^2'`）须保留字面原貌并在 `review.json` 显式标记，且严禁由能量/功率反算未报时长或拆分总体样本量（依据：Paper15 `EV-000005`、Paper17 `EV-000017`/`EV-000045`、Paper19 `PR-P19-29`/`30`）；
  3. 澄清 `Retired Evidence` 保留原 ID、原摘录与替代关系用于审计追溯，严禁删除、重激活或由活跃实体继续引用（依据：Paper15 `EV-000005`、Paper16 `EV-000019`）；
  4. 澄清跨论文入库汇总时的局部 ID 碰撞（如 `TP-1H-NMR`、`TP-lap-shear`）仅在外部索引层以 `<PaperID>::<LocalID>` 解决，不改写单篇五文件原始 ID，且将不完整三元记录与 `PENDING_SCIENTIFIC_VERIFICATION` 分离隔离。
