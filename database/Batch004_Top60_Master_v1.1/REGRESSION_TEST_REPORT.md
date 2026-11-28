# Batch004 Round-2 回归测试与官方校验汇总报告

- **执行时间**：`2026-11-28T11:25:28+08:00`
- **Python 字节码隔离**：`PYTHONDONTWRITEBYTECODE=1`

## 1. 新增 Round-2 回归测试（`tests/test_batch004_round2_remediation.py`）
- **退出码**：`0`
- **摘要**：`Ran 17 tests in 0.042s | OK`
- **覆盖项**：
  - OPEN-01/07：`and22 ± 10 MPa` 命中局部 L62 且严禁匹配 `zein (22–24 kDa)`；`~2°` 命中 L32 且严禁匹配 `2 mm`；`7.0%` 严禁匹配 `homodimer 7`；禁止跨章节单数字重链；
  - OPEN-02：化学降解/转酰胺化→`synthesis`，烘箱去残单/室温储存→`post-treatment`，物理胶束→`processing`，双属性边界→`AMBIGUOUS_PENDING_HUMAN_REVIEW`，且绝不静默改写输入字典；
  - OPEN-03：拒绝词面自动建链，允许 `support_list=[]`，仅保留显式正文支持链接；
  - OPEN-04：`>2000.`、`− 11.56`、`94.`、`1.19.`、`1.27.`、Unicode 中点科学计数法、复合比较符 `up to ∼` 正例全过；3 条 AI 算术派生负例全拒；正负号边界隔离通过。

## 2. 官方未修改单元测试（`PolyWiki-Extraction-Skill_official/tests`）
- **摘要**：`Ran 235 tests in 2.527s | FAILED (failures=1)`（与锁定 Commit `a5852abc7457fa745e732d5116ff9274fdf849ba` 上游已知 `234/235` 基线完全一致，仅含上游既有 `test_single_file_false_source_identity_rejected` 差异，未私改官方测试）。

## 3. 官方双校验全批实测（`Batch004_Top60_Master_v1.1`，60 篇）
- **官方 `validate_current.py` CLI**：**60 / 60**（`0 structural_errors`）
- **官方 `validate_text_evidence.py` CLI**：**60 / 60**（`0 text_evidence_errors`）
- **重要声明**：结构校验与逐字证据存在性通过均**不等同于科学专家认证**（全批保持 `scientifically_verified = false`）。
