# PolyWiki Batch003｜正式入库执行日志（`Batch003_Failed4_Master_v1.0`）

- **入库版本**：`Batch003_Failed4_Master_v1.0`
- **入库时间**：`2026-11-27T21:50:00+08:00`
- **治理与审批模式**：`OWNER_SELF_REVIEW`（项目负责人 GitHub `vanyoungyeah89` 于 `2026-11-27T21:48:43+08:00` 明确批准 21 项自审裁定与方案 A 正式入库）
- **唯一源候选基线**：`v01.3 Human Resolution Patch`（Google Drive Folder ID `1bCfTx3DgfSnQ0fBjEc3RiBijLtLJ5sd5`，清单 SHA-256 `591f001f02ac76be48473815307f78436839e7a49547a8a8f637449ad319a9e8`）
- **锁定官方 Skill**：`PolyFT/PolyWiki-Extraction-Skill` `v1.0-rc2`（`main` 分支，Commit `a5852abc7457fa745e732d5116ff9274fdf849ba`）
- **入库前后 `05_正式数据/` 文件数量变化**：`0 -> 27`

## 一、入库后官方校验复验结果（`PYTHONDONTWRITEBYTECODE=1`）

| 论文 | DOI | MC / PC / TP / PR / ME | Evidence（活跃 + Retired） | `validate_current.py` | `validate_text_evidence.py` | `verified / approved` |
|---|---|---:|---|---:|---:|---|
| **Paper15** | `10.1073/pnas.2301364120` | 15 / 8 / 9 / 50 / 6 | 90（89 + 1） | `0 err / 0 rev` | **`0 err`** | `true / true` |
| **Paper16** | `10.1126/sciadv.adw1288` | 16 / 16 / 6 / 53 / 12 | 107（106 + 1） | `0 err / 6 rev` | **`0 err`** | `true / true` |
| **Paper17** | `10.1002/adma.202502040` | 13 / 4 / 10 / 12 / 3 | 46（46 + 0） | `0 err / 2 rev` | **`0 err`** | `true / true` |
| **Paper19** | `10.1002/advs.75746` | 31 / 15 / 18 / 42 / 10 | 133（133 + 0） | `0 err / 4 rev` | **`0 err`** | `true / true` |

## 二、隔离与红线保留说明

- **不完整三元隔离**：11 条不完整三元 PR（12 个 `SOURCE_LINK_NOT_PROVIDED` 缺失字段）已强制登记于 `INCOMPLETE_TERNARY_AND_PENDING_INDEX.csv`，不并入完整三元直读层；
- **暂定归属隔离**：Paper19 `PR-P19-32`、`PR-P19-33`（暂定 `MC-SCA-7.5`，缺 `Fig. 3c`/`Fig. S15`）已单列标记为 `PENDING_SCIENTIFIC_VERIFICATION`，禁止进入已确证配方—性能训练集直读；
- **Retired 证据隔离**：`Paper15/EV-000005` 与 `Paper16/EV-000019` 均标记为 `RETIRED_AUDIT_ONLY`，保留审计追溯、活跃层过滤；
- **跨篇 ID 命名空间**：`CROSS_PAPER_ENTITY_INDEX.csv` 采用 `<PaperID>::<LocalID>` 全局主键，无损解决 `TP-1H-NMR`（3 篇重名）与 `TP-lap-shear`（2 篇重名）跨篇冲突；
- **冻结资产保护**：`v01.3` 原目录（76/76）、`v01`–`v01.2`、四篇原始 Markdown、导师官方 Skill 均零修改、零漂移。
