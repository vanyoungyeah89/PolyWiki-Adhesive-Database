# PolyWiki-Adhesive-Database

> **Private Research Repository**｜胶粘剂文献结构化五实体数据库与导师官方 Skill 的最小胶粘剂特化衍生提案

本仓库用于托管（当前正式库合计 **64 篇全中科院一区 Top + JCR Q1 顶刊胶粘剂论文**）：
1. **Batch004 顶刊正式归档数据库（60 篇）**：
   - **`database/Batch004_Top60_Master_v1.0/`**：60 篇实证核验 **2025 中科院一区 Top + JCR Q1** 开源顶刊（覆盖水下/湿态、可回收/动态脱粘、PSA/OCA、导电/柔性电子、高性能结构/极端环境 5 大方向，每方向 12 篇），经 `v01_2` 科学忠实度深度质检（60/60 官方双校验 `0 errors`、100.00% 数值逐字出处命中、16 条疑似 AI 自算值隔离）并获负责人 `vanyoungyeah89` 批准正式入库，共 **3,862 条五实体**（含 1,953 条性能数据）与 **3,888 条逐字原文证据**；
2. **Batch003 正式归档数据库（4 篇）**：
   - **当前推荐规范版**：`database/Batch003_Failed4_Master_v1.1/`（依据导师官方 `v0.8 / v0.8.1 / v1.0-rc2` 与 `unseen_demo26` 无损统一字段结构，全部 4 篇官方双校验均 `0 errors`）；
   - **历史冻结初版**：`database/Batch003_Failed4_Master_v1.0/`（保留原貌作为 v1.0 审计基线）；
3. **Batch003 实际抽取经验总结**（`docs/BATCH003_EXTRACTION_EXPERIENCE_2026-11-27.md`）；
4. **导师官方 Skill 的最小必要衍生提案**（`skill/proposed/SKILL.md` 及 `skill/proposed/SKILL_PATCH.diff`，状态 `PROPOSED_NOT_APPROVED`）。

---

## 上游官方 Skill 锁定声明

- **上游官方仓库（只读引用，严禁推送）**：`https://github.com/PolyFT/PolyWiki-Extraction-Skill`
- **锁定分支 / 版本 / Commit**：`main` / `v1.0-rc2` / **`a5852abc7457fa745e732d5116ff9274fdf849ba`**
- **核心底线**：本仓库严格继承上游官方 Skill 的全部不可违背约束——固定统一五实体（`MaterialComposition` / `ProcessCondition` / `TestProtocol` / `PropertyRecord` / `MechanismEvidence`）、五文件分层输出、纯提供文字语料抽取（严禁读图、OCR、推断曲线/谱图、主动下载未提供 SI、补造未报告字段或自动科学裁定）、`experience/registry.json` 保持 `active=0`。

---

## 仓库目录结构

```text
PolyWiki-Adhesive-Database/
├── README.md                                            # 仓库总览与合规边界
├── UPSTREAM_SKILL_LOCK.md                               # 上游官方 Skill 精确 Commit 锁定记录
├── skill/
│   ├── upstream/
│   │   └── UPSTREAM_REFERENCE.md                        # 上游官方 Skill 固定 Commit 只读引用说明
│   └── proposed/
│       ├── SKILL.md                                     # 最小必要改进版衍生 Skill（PROPOSED_NOT_APPROVED）
│       └── SKILL_PATCH.diff                             # 相对官方 SKILL.md (a5852abc...) 的标准 Unified Diff
├── database/
│   ├── Batch004_Top60_Master_v1.0/                      # 新增：60 篇 2025 中科院一区 Top 顶刊正式库（308 文件，60/60 0 errors）
│   │   ├── IMPORT_MANIFEST.json
│   │   ├── README.md
│   │   ├── Batch004_Top60_Tier_Verification.csv
│   │   ├── Batch004_Top60_Scorecard.csv
│   │   ├── Batch004_Scientific_Fidelity_Audit_Report.md
│   │   ├── BATCH004_CROSS_PAPER_ENTITY_INDEX.csv
│   │   ├── BATCH004_INCOMPLETE_TERNARY_INDEX.csv
│   │   ├── BATCH004_SUSPECTED_DERIVED_VALUES_REVIEW.csv
│   │   └── papers/                                      # B004_P01 .. B004_P60，每篇严格仅含 5 个标准分层文件
│   ├── Batch003_Failed4_Master_v1.1/                    # Batch003 推荐规范版（27 个文件，4/4 0 errors）
│   │   ├── IMPORT_MANIFEST.json
│   │   ├── README.md
│   │   ├── V1_1_STANDARDIZATION_DIFF_REPORT.md
│   │   ├── BATCH003_CROSS_PAPER_INDEX.csv
│   │   ├── INCOMPLETE_TERNARY_AND_PENDING_INDEX.csv
│   │   ├── papers/                                      # 每篇严格仅含 5 个标准分层文件
│   │   │   ├── Paper15/
│   │   │   ├── Paper16/
│   │   │   ├── Paper17/
│   │   │   └── Paper19/
│   │   └── reports/
│   │       └── Paper19/
│   └── Batch003_Failed4_Master_v1.0/                    # 历史冻结初版（27 个文件，保持原貌）
└── docs/
    ├── BATCH003_EXTRACTION_EXPERIENCE_2026-11-27.md     # Batch003 四篇实际抽取经验总结
    ├── SKILL_IMPROVEMENT_PROPOSAL.md                    # 逐条对照官方 Skill 的最小改进提案
    └── SKILL_CHANGELOG.md                               # 衍生 Skill 版本变更记录
```

---

## 版权、隐私与数据边界

- **仅托管结构化科学数据、文本溯源清单与方法文档**：严禁上传出版社 PDF 原文、SI 文件、原始图片目录、API Key、密码或本机个人绝对路径；
- **隔离边界明示**：`database/Batch003_Failed4_Master_v1.0/INCOMPLETE_TERNARY_AND_PENDING_INDEX.csv` 明确隔离了 11 条不完整三元记录（12 个合法 `SOURCE_LINK_NOT_PROVIDED` 缺失字段）及 2 条待核验记录（`PR-P19-32`、`PR-P19-33`），下游机器学习与分子设计建模须先按该索引过滤，不得将隔离项冒充已确证完整三元事实；
- **本仓库保持 `PRIVATE`**，不配置自动抽取 GitHub Actions 或额外数据库服务。
