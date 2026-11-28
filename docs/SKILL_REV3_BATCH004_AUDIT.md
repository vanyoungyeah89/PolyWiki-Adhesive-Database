# Batch004 Round-2 定向缺陷修复总报告（OPEN-01 ～ OPEN-08）

- **版本**：`Batch004_Top60_Master_v1.1`（独立候选版本，`v1.0` 100% 冻结未改）
- **官方科学依据**：`PolyFT/PolyWiki-Extraction-Skill` `v1.0-rc2`（Commit `a5852abc7457fa745e732d5116ff9274fdf849ba`）`SKILL.md` 与 `specification/CURRENT.md`
- **底层修复模块**：`scripts/round2_fidelity_audit_lib.py` + `tests/test_batch004_round2_remediation.py`

## 1. 五层职责严格分离报告（不合并为单一通过率）

| 分层维度 | 本轮实测结果 | 说明 |
| :--- | :--- | :--- |
| **A. 程序解析层** | 17/17 新增回归测试通过 | 修复句末句号 `(?![0-9.])`、负号空格 `− 11.56`、Unicode 中点科学计数法、XML 粘连词 `and22`、物理量纲兼容校验；永久禁用跨全文单数字模糊重链、关键词自动写 `stage`、词面自动写 `ME.support_list` |
| **B. 结构校验层** | **60 / 60**（`0 structural_errors`） | 未修改官方 `validate_current.py` CLI 实跑通过；不等于科学认证 |
| **C. 原文证据层** | **60 / 60**（`0 text_evidence_errors`） | 未修改官方 `validate_text_evidence.py` 对照原始冻结 Markdown 逐字通过；修复 `B004_P59 EV-000037` 与新发现的 `B004_P07 EV-000018` 错误重链；复核全部 8+3 条截断摘录 |
| **D. 科学分类与机理边界层** | 5 处 `stage` 纠错 + 9 处边界标审；`B004_P44` 剪除 69 条词面过度挂载（76 → 7）；`B004_P58` 隔离 1 条错值与泄漏 `review_flag` | 全部对照原始论文 Markdown 逐段核验，遵循 `CURRENT.md` §三/§四/§六 |
| **E. 人工裁定状态** | **`provisional`（尚未完成专家手签）** | `scientifically_verified = false`，`knowledge_base_approved = false`；16 条隔离记录逐条生成新裁定，未做批量解除隔离 |

## 2. 逐项问题修复摘要

1. **OPEN-01（`B004_P59 EV-000037` 错误重链）**：恢复 `B004_P59_full.md` L62 逐字句（含 `and22 ± 10 MPa`），并在 `round2_fidelity_audit_lib.py` 中永久废止跨全文单数字模糊重链、强制物理量纲兼容校验（`MPa` 不得匹配 `kDa`）。
2. **OPEN-07（新发现｜`B004_P07 EV-000018` 错误重链）**：在“额外检查 8 条截断摘录”中查出 `v1.0` 同类错误——`~2°` 接触角曾被错误重链至 L106 Fig. 5 图注（`width of air ring is set at 2 mm`）。已在 `v1.1` 恢复为 L32 逐字句（`being ~2° and ~162°, respectively`），并在回归测试锁定 `°` 不得匹配 `mm`。
3. **OPEN-08（新发现｜`B004_P58 PR-2a-6a-yield` 数值错配与 `review_flag` 泄漏）**：在“额外检查”中查出 `PR-2a-6a-yield` 值为 `7.0%`，与 L40 逐字原文 `53% of pure 6a` 矛盾（`v1.0` 将 `7.0` 误匹配至 `homodimer 7`），且 `entities.json` 含违规泄漏键 `review_flag`。已在 `v1.1` 将其安全隔离至 `review.json` 并将 `EV-000023` 标为 `RETIRED` 审计保留，未擅自猜测改写为 `53%`。
4. **OPEN-02（全部 58 条 `ProcessCondition.stage` 一致性复核）**：
   - 依官方 `CURRENT.md` §三逐条复核全部 58 条记录：**44 条**一致、**5 条**确证错分已修复（`B004_P15 PC-acidic-degradation` → `synthesis`、`B004_P52 PC-MODEL-TRANSAMIDATION` → `synthesis`、`B004_P03 PC_posttreatment_80C_residual_monomer_removal` → `post-treatment`、`B004_P03 PC_water_immersion` → `post-treatment`、`B004_P27 PC-shelf-storage` → `post-treatment`）、**9 条**兼具化学与物理特征的边界工艺在 `review.json` 显式标为 `STAGE_AMBIGUOUS_PENDING_HUMAN_REVIEW`。
5. **OPEN-03（`B004_P44` 15×26 ME-PR 逐段审查矩阵）**：详见 `B004_P44_ME_PR_REVIEW_MATRIX.csv`。逐段对照 `B004_P44_full.md` L28–L118，剪除 **69 条** 无正文依据的词面过度挂载（76 → **7** 条显式支撑链接；12/15 条 `ME` 诚实保持 `support_list = []`），全部原始链接与剪除理由完整保留于 `B004_P44/review.json`。
6. **OPEN-04（审计正则修复与 16 条隔离记录逐条再裁定）**：详见 `OPEN04_16_RECORDS_READJUDICATION.csv`。修复后的解析器在 `>2000.`、`− 11.56`、`94.`、`1.19.`、`1.27.` 全部通过且正确拒绝 3 条确证 AI 算术派生；全部 16 条均未做批量解除隔离，按 4 类分别给出逐条裁定结论交人工终审。
7. **额外检查：8 条截断修复 + 3 条隔离截断**：`B004_P28` 6 条宽表行（L51/L52）全部核实数值/单位/上下文完整无误；`B004_P07 EV-000018`（OPEN-07）与 `B004_P58 EV-000023`（OPEN-08）已查明并如实处置；隔离区 3 条（`B004_P07 ~162°` L32、`B004_P20 0.108 mN` L44、`B004_P31` L56 文献 Chang 窗口）均已逐条核对原文并留存精确裁定。


---

# Batch004_Top60_Master_v1.1 未解决问题清单（OPEN ISSUES REGISTER）

> 严格执行“任何发现的新科学/程序问题必须新增 OPEN 编号如实上报，严禁隐瞒或自行猜测修复”。

| 编号 | 状态 | 类别 | 详细说明与待裁定事项 |
| :--- | :--- | :--- | :--- |
| `OPEN-01` | **已于 `v1.1` 修复（待人签）** | 程序解析 / 原文证据 | `B004_P59 EV-000037` 已恢复 L62 `and22 ± 10 MPa` 原句，底层已禁用跨全文单数字重链并增加回归测试。 |
| `OPEN-02` | **部分修复 + 9 条待人审** | 科学分类（`stage`） | 5 条确证错分已依 `CURRENT.md` §三修复；9 条双属性边界工艺（`B004_P23`×1、`B004_P29`×5、`B004_P43`×1、`B004_P48`×1、`B004_P50`×1）标为 `STAGE_AMBIGUOUS_PENDING_HUMAN_REVIEW` 待人工裁定。 |
| `OPEN-03` | **`B004_P44` 已剪枝；其余 59 篇待排雷** | 机理关联（`ME.support_list`） | `B004_P44` 已完成 15×26 逐段复核（76→7，剪除 69 条）；**新增提醒（`OPEN-09`）**：其余 59 篇在 `v01_2` 中同样曾接受词面补链（合计 209 条新增），须在后续轮次对高链接密度论文（如 `B004_P41`、`B004_P54`、`B004_P01`）执行同样的人工逐段剪枝，不可仅因 `B004_P44` 修复就宣称全批 60 篇 `ME` 已清零词面过联。 |
| `OPEN-04` | **正则已修 + 16 条待人签恢复/否决** | 程序解析 / 人工裁定 | 5 条正则误报已获新解析器验证但遵守“禁止批量解除隔离”原则暂留 `review.json` 等待人工签字恢复；3 条 AI 派生永久拒入；3 条截断与 5 条科学计数法/笔误待人工逐条裁定。 |
| `OPEN-05` | **OPEN（待人工专家终审）** | 人工科学认证 | 全部 60 篇与 4 篇示范案例仍保持 `provisional` / `scientifically_verified = false` / `knowledge_base_approved = false`。 |
| `OPEN-06` | **OPEN（远端推送前确认）** | 上游分支协调 | 导师仓库 `PolyFT/PolyWiki-Extraction-Skill` 远端存在同基线分支 `w`，推送提案分支前需先获负责人批准并与导师确认命名规范。 |
| `OPEN-07` | **新发现｜已于 `v1.1` 修复（待人签）** | 程序解析 / 原文证据 | `B004_P07 EV-000018`（`~2°` 接触角）在 `v1.0` 被同类模糊重链误挂至 L106 Fig. 5（`2 mm`），已在 `v1.1` 恢复 L32 原句并加回归测试。 |
| `OPEN-08` | **新发现｜已于 `v1.1` 隔离待人审** | 原文错值 / 分层泄漏 | `B004_P58 PR-2a-6a-yield`（`7.0%` vs L40 `53% of pure 6a`；误匹配 `homodimer 7`；且 `review_flag` 泄漏入 `entities.json`）已隔离至 `review.json`，待人工核准是否改为 `53%`。 |
| `OPEN-09` | **新发现｜OPEN（跨批范围提醒）** | 机理关联（`ME.support_list`） | 除 `B004_P44` 外，Batch004 其余 59 篇中由早期 `v01_2` 词面启发式写入的 `ME.support_list` 仍可能存在类似过度挂载，须列为下一轮专项核查任务。 |
