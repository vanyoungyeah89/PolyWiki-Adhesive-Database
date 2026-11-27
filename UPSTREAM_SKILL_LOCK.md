# Upstream Official Skill Version Lock (`UPSTREAM_SKILL_LOCK.md`)

本文件锁定本仓库所对照的导师官方 `PolyWiki-Extraction-Skill` 精确基线版本。任何 Skill 衍生对比、Diff 生成与合规验证均必须以本文件锁定的 40 位 Commit SHA 为唯一基准。

## 一、锁定基线元数据

- **官方仓库**：`https://github.com/PolyFT/PolyWiki-Extraction-Skill`
- **唯一工作分支**：`main`
- **锁定版本号**：`v1.0-rc2`
- **精确 40 位 Commit SHA**：`a5852abc7457fa745e732d5116ff9274fdf849ba`
- **上游提交时间**：`2026-11-15T01:16:59Z`
- **上游提交摘要**：`fix: score real DeepSeek extraction via source-scoped sample/property aliases, literal units and duplicate conflict checks`
- **官方经验库状态**：`registered_rules = 46`, **`active_rules = 0`**（本仓库严禁擅自激活）
- **上游只读保护**：
  - 本仓库的 `upstream` 远端仅指向官方仓库用于只读比对，且通过 `git remote set-url --push upstream no_push` 禁止向导师官方仓库推送任何提交；
  - 严禁修改官方 `SKILL.md`、`specification/CURRENT.md`、`scripts/validate_current.py`、`scripts/validate_text_evidence.py`、官方单元测试或原始科学定义。

## 二、上游基线关键校验事实披露

- 在 Commit `a5852abc7457fa745e732d5116ff9274fdf849ba` 上运行官方 `python -m unittest discover -s tests -v`，结果为 **`234 / 235` 通过，`1` 项已知上游失败**（`tests/test_multisource_provenance.py::MultiSourceProvenanceTests::test_single_file_false_source_identity_rejected`，`AssertionError: 0 != 1`）；
- 运行官方 `scripts/audit_core3_table_fidelity_v07.py` 结果为 **`357 / 357` 匹配，`0 issues`**；
- 本仓库严禁私自修补官方测试或 Validator 源码，仅如实披露上述上游基线状态并在离线审计中对单文件 `source_file` 规范化记录执行逐条独立核查。
