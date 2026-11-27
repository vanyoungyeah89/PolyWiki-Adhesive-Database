# Skill Improvement Proposal（`v1.0-rc2-Batch003-Proposal`）

- **提案状态**：**`PROPOSED_NOT_APPROVED`**（仅作胶粘剂研究特化最小文字澄清提案，未替代导师官方 Skill）
- **基线版本**：`https://github.com/PolyFT/PolyWiki-Extraction-Skill` @ `main` / `v1.0-rc2` / Commit **`a5852abc7457fa745e732d5116ff9274fdf849ba`**
- **原则承诺**：**不新增第六实体、不改变五实体字段骨架、不改变五文件输出集合、不新增自动补全/自动科学裁定/读图/OCR/SI 抓取功能、不修改官方 Validator/测试/A02、不激活经验库（保持 `active=0`）**。

---

## 一、7 个重点比较方向与官方 `SKILL.md` 逐条对照矩阵

| 序号 | 重点比较方向 | 官方 `SKILL.md`（`a5852abc...`）覆盖现状 | 本提案处理方式 | 实证案例支撑 |
|---|---|---|---|---|
| 1 | **单文件 `source_file` 身份准确性** | 第 11 轮规定了多文件 `source_file` 归属；但未明确单文件模式下若模型误报文件名触发 `single_input_identity` 规范化后的二次核验义务与“规范化 ≠ 审核通过”边界。 | **最小文字澄清（新增 1 条操作注记）** | Paper19 `EV-000001`–`EV-000073`（73/73）及官方 `234/235` 上游单测差异 |
| 2 | **不完整三元关系禁止虚假占位** | `SKILL.md` §1.7、§2 及 `CURRENT.md` §4 **已完整覆盖**（禁止伪造占位节点，不完整记录不得自动入完整三元图谱）。 | **不重复改写核心规则**；仅在经验总结中记录落实效果，并在跨论文索引澄清中提及与 `PENDING_SCIENTIFIC_VERIFICATION` 分离隔离。 | Paper16 `PR-P16-22,23,25,49,50,51`、Paper17 `PR-P17-10,12`、Paper19 `PR-P19-08,31,39` |
| 3 | **原文冲突和疑似单位错误保留原则** | `SKILL.md` §1.7、§3.8 与 `CURRENT.md` §4 已覆盖原文冲突双值保留与不改单位；但未显式举例“疑似原文排版/单位错误须原样保留字面值并在 `review.json` 标注”及“跨空行拼接摘录禁令”。 | **最小文字澄清（新增 1 条边界说明）** | Paper17 `TP-swell-water` `'200 µ inch^2'`（`EV-000017`）、Paper15 `EV-000005` 跨 L73–L75 空行拼接 |
| 4 | **不得推算缺失工艺参数、测试参数或样本量** | `SKILL.md` §1.3、§1.4、第 04 轮 **已基本覆盖**（源报告值与计算量严格分开，未报字段直接省略）；Batch003 进一步证明跨步能量—时长推算与总体通道样本量拆分属胶粘剂高频误区。 | **最小文字补充（1 句禁止反算/拆分示例）** | Paper17 `3000 J` 严禁反算辐照时长、Paper19 `9` 通道严禁拆分为单配方 $n$ |
| 5 | **Retired Evidence 与活跃证据的区分** | 官方 `SKILL.md` 规定不静默删除历史记录，但尚未明确写明 `Retired Evidence` 的保留、替代关系与活跃层禁止继续引用规则。 | **最小文字澄清（新增 1 条生命周期规范）** | Paper15 `EV-000005`（替代为 `EV-000089`/`000090`）、Paper16 `EV-000019` |
| 6 | **程序校验通过不等于科学审核通过** | `SKILL.md` §1.10、§3.7、§4、§5 **已完整覆盖**。 | **不重复新增规则**；仅在经验总结与单文件规范化边界中重申。 | 四篇 `0 errors` 仍须经 21 项自审与隔离 |
| 7 | **跨论文局部 ID 冲突仅在外部索引层解决** | 官方 `SKILL.md` 面向单篇五文件抽取，未说明多篇胶粘剂文献归档至主库时同名局部 ID（如 `TP-1H-NMR`、`TP-lap-shear`）的处理边界。 | **最小文字澄清（新增 1 条跨篇索引纪律）** | Dry Run 实测 `TP-1H-NMR`（3 篇重名）、`TP-lap-shear`（2 篇重名） |
| 8 | **跨论文 `v0.8.1` 字段一致性与零审计痕迹泄漏** | 官方 `FIVE_ENTITY_FIELD_SCHEMA_REDESIGN_V081.md` 与 `unseen_demo26` 已给出清晰五实体推荐结构，但跨多篇独立抽取时极易出现字段名漂移、行号键名泄漏进 `entities.json` 或漏填 `MechanismEvidence.support_list`。 | **最小文字澄清（新增 1 条 `v0.8.1` 落盘一致性约定，不改变五实体骨架）** | `Master_v1.0 → Master_v1.1` 格式体检：Paper19 `TestProtocol` 17/18 缺 `technique` 且散落 20+ 键、31 条 `ME` 均缺 `support_list`、Paper16/17 `PC` 键名带 `_L53`/`_L101`/`_L131`、Paper15 `PR note` 含 `L53` |

---

## 二、修改范围确认（最小化、零功能扩张）

- 相对官方 `SKILL.md`（167 行），`skill/proposed/SKILL.md` **未改动官方原有第 1–167 行中的任何科学定义与禁止红线**，仅：
  1. 在 YAML frontmatter 更新 `version: 1.0-rc2-Batch003-Proposal` 与 `status: PROPOSED_NOT_APPROVED`，并标明 `upstream_repo` 与 `upstream_commit: a5852abc7457fa745e732d5116ff9274fdf849ba`；
  2. 在文末追加一个精炼小节 **`## 胶粘剂批次实证澄清补充（v1.0-rc2-Batch003-Proposal｜PROPOSED_NOT_APPROVED）`**，集中写明上述 5 处最小文字澄清（严格对应 `skill/proposed/SKILL_PATCH.diff`），绝不引入新实体、新脚本或自动规则激活。
