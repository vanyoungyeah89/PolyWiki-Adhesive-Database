# PolyWiki-Adhesive-Database

> **Private Research Repository**｜胶粘剂文献结构化五实体数据库（**81 篇中科院一、二区高水平期刊论文，其中一区 Top 75 篇，严禁三区及以下**）与导师官方 Skill 的最小胶粘剂特化衍生提案

本仓库用于托管：
1. **统一全库总索引（81 篇｜5,912 条五实体｜3,042 条性能记录｜6,011 条逐字原文证据｜81/81 官方双校验 0 errors）**：
   - `database/ALL_81_PAPERS_MASTER_INDEX.csv`：跨全库 81 篇论文元数据、官方分区实证与实体统计总表；
   - `database/ALL_81_ENTITIES_UNIFIED_INDEX.csv`：跨全库 5,912 条结构化五实体统一检索表；
2. **三大正式归档批次（统一对齐导师最新 `v0.8.1 / v1.0-rc2` 规范与 `v01_2` 科学忠实度深度质检）**：
   - **`database/Batch002_Top3_Master_v1.0/`**：**3 篇** *Green Chemistry*（100% 2025 中科院化学 1 区 Top + JCR Q1），493 条实体；
   - **`database/Batch003_Q1Q2_18_Master_v1.0/`**：**18 篇**（12 篇 2025 中科院 1 区 Top + 6 篇中科院 2 区；**已永久剔除 2 篇中科院 3 区 *RSC Advances* 论文**），1,557 条实体；
   - **`database/Batch004_Top60_Master_v1.0/`**：**60 篇**（100% 2025 中科院 1 区 Top + JCR Q1，覆盖水下/湿态、可回收/动态脱粘、PSA/OCA、导电/柔性电子、高性能结构/极端环境 5 大方向，每方向 12 篇），3,862 条实体；
3. **抽取经验总结文档**（`docs/BATCH003_EXTRACTION_EXPERIENCE_2026-11-27.md`）；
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
│   ├── ALL_81_PAPERS_MASTER_INDEX.csv                   # 全库 81 篇论文总索引（75 篇 1 区 Top + 6 篇 2 区，0 篇 3 区）
│   ├── ALL_81_ENTITIES_UNIFIED_INDEX.csv                # 全库 5,912 条五实体统一检索表
│   ├── Batch002_Top3_Master_v1.0/                       # Batch002：3 篇 Green Chemistry 1 区 Top（21 文件，3/3 0 errors）
│   ├── Batch003_Q1Q2_18_Master_v1.0/                    # Batch003：18 篇一二区（12 篇 1 区 + 6 篇 2 区，98 文件，18/18 0 errors）
│   └── Batch004_Top60_Master_v1.0/                      # Batch004：60 篇 1 区 Top（308 文件，60/60 0 errors）
└── docs/
    ├── BATCH003_EXTRACTION_EXPERIENCE_2026-11-27.md     # Batch003 实际抽取经验总结
    ├── SKILL_IMPROVEMENT_PROPOSAL.md                    # 逐条对照官方 Skill 的最小改进提案
    └── SKILL_CHANGELOG.md                               # 衍生 Skill 版本变更记录
```

---

## 版权、隐私与数据边界

- **仅托管结构化科学数据、文本溯源清单与方法文档**：严禁上传出版社 PDF 原文、XML 原文、SI 文件、原始图片目录、API Key、密码或本机个人绝对路径；
- **隔离边界明示**：各批次均附带 `*_INCOMPLETE_TERNARY_INDEX.csv`（合法缺失 `process`/`protocol` 的不完整三元记录）与 `*_SUSPECTED_DERIVED_VALUES_REVIEW.csv`（隔离移出的疑似 AI 推算数值），下游机器学习与分子设计建模须先按索引过滤；
- **本仓库保持 `PRIVATE`**，不配置自动抽取 GitHub Actions 或额外数据库服务。
