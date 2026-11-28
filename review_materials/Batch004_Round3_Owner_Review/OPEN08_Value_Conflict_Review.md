# OPEN-08 独立数值冲突人工审核材料：`B004_P58` — `PR-2a-6a-yield`（`7.0%` vs `53%`）

- **核查时间**：`2026-11-28T11:53:47+08:00`
- **论文**：`B004_P58`（DOI `10.1039/d0sc06283a`，*Chemical Science*，2021，原文文件 `B004_P58_full.md`）
- **当前状态**：在 `Batch004_Top60_Master_v1.1` 中**保持隔离于 `review.json`**（`EV-000023` 标为 `RETIRED` 审计留痕），**未擅自将 `7.0%` 改为 `53%`**。

---

## 一、原始冲突事实完整取证

### 1. 原始抽取记录（`03_AI抽取候选/Batch004_Official_v01/B004_P58/entities.json`）
- **冲突记录 `PR-2a-6a-yield`**：
```json
{
  "id": "PR-2a-6a-yield",
  "material": "MC-bisdiazirine-2a",
  "process": "PC-synth-2a",
  "protocol": null,
  "property": "isolated_yield_of_pure_6a",
  "value": 7.0,
  "unit": "%",
  "value_type": "numerical",
  "review_flag": "source_value_literal 53% does not match numeric value 7.0; extraction requires review",
  "evidence_refs": [
    "EV-000023"
  ]
}
```
- **相邻记录 `PR-cyhex-adduct9-yield`（疑似数值串行来源）**：
```json
{
  "id": "PR-cyhex-adduct9-yield",
  "material": "MC-cyclohexane",
  "process": "PC-crosslink-cyclohexane",
  "protocol": null,
  "property": "isolated_yield_of_bis_cyclohexane_adduct_9",
  "value": 7.0,
  "unit": "%",
  "value_type": "numerical",
  "evidence_refs": [
    "EV-000020"
  ]
}
```
- **原始绑定 Evidence（`EV-000023`）**：
```json
{
  "evidence_id": "EV-000023",
  "target_ref": "PR-2a-6a-yield",
  "target_field_path": "PropertyRecord",
  "source_value_literal": "53%",
  "source_unit_literal": "%",
  "source_column_literal": "53% of pure 6a",
  "source_loc": "Results and discussion — Crosslinker synthesis",
  "source_kind": "body_text",
  "source_excerpt": "provided a crude product that was triturated with dichloromethane to afford 53% of pure 6a as a white solid",
  "source_file": "B004_P58_full.md"
}
```
- **相邻记录 Evidence（`EV-000020`）**：
```json
{
  "evidence_id": "EV-000020",
  "target_ref": "PR-cyhex-adduct9-yield",
  "target_field_path": "PropertyRecord",
  "source_value_literal": "7.0%",
  "source_unit_literal": "%",
  "source_column_literal": "isolated yield of the pure bis-cyclohexane adduct (9)",
  "source_loc": "Results and discussion — Evaluation of crosslinking activity",
  "source_kind": "body_text",
  "source_excerpt": "The isolated yield of the pure bis-cyclohexane adduct (9, Scheme 3) was 7.0% when the reaction was conducted at 140 °C",
  "source_file": "B004_P58_full.md"
}
```

### 2. 原文逐字上下文核查（`B004_P58_full.md`）
- **L40（`Results and discussion — Crosslinker synthesis`）**：
  > The reaction of 4 with 1,4-diiodoperfluorobutane (5a) on 5 gram scale provided a crude product that was triturated with dichloromethane to afford 53% of pure 6a as a white solid. Additional desired product was observed in the supernatant, but recovery was complicated by the presence of homodimer 7 (which could not be readily separated chromatographically), and by the fact that both 6a and 7 readily form hydrates in the presence of air. To maximize the amount of material available for later studies, the mixture of 6a and 7 was carried forward separately from the pure 6a that was available by trituration.
- **L44（后续步骤，核验 6a 仅为中间体而非终产物 2a）**：
  > Following the three-step protocol described above, 2.7 grams (85%) of pure diaziridine 8a were prepared from 3.0 grams of triturated 6a, while a further 0.7 grams of pure 8a was obtained from supernatant-derived material that was contaminated with 7 (the bis-diaziridine derivative of 7 was made at the same time, but the two species could finally be separated chromatographically at the diaziridine stage).
- **L50（环己烷交联模型反应，核验 7.0% 实际归属）**：
  > Following confirmation by Yoshida analysis^9,30 that 2a and 2b are not likely to present a risk of explosion (see Fig. S52 in the ESI†), we sought to characterize the two new compounds as molecular crosslinkers. We previously employed cyclohexane as a molecular model of polyethylene, and showed that 1 could crosslink this challenging substrate upon thermal activation.^9 The isolated yield of the pure bis-cyclohexane adduct (9, Scheme 3) was 7.0% when the reaction was conducted at 140 °C, a number that we regarded as the lower limit of crosslinking efficacy since it does not include alternative crosslinked structures wherein the reagent oligomerizes prior to crosslinking, or structures wherein >1 C–H insertion occurs to the same cyclohexane unit. Repeating this experiment with 2a and 2b, we found that both compounds performed similarly to 1, permitting the isolation of the purified cyclohexane adducts 10a and 10b in 6.4 and 7.0% yield, respectively (Scheme 3).

---

## 二、七维度对照核查表（`7.0%` vs `53%`）

| 核查维度 | 冲突数值 `7.0%`（模型写入 `PR-2a-6a-yield.value`） | 原文数值 `53%`（`EV-000023` 逐字摘录 L40） |
| :--- | :--- | :--- |
| **样品 / 实体归属** | 实际来自 `MC-cyclohexane` 模型交联实验（`PR-cyhex-adduct9-yield`），与 `PR-2a-6a-yield` 的 `material: MC-bisdiazirine-2a` 无关 | 原文反应原料为 `4` + `1,4-diiodoperfluorobutane (5a)`，**产物是酮中间体 `6a`（并非最终双氮杂丙烯终产物 `2a`！）** |
| **具体产物** | `bis-cyclohexane adduct 9`（环己烷双加成产物 `9`） | `pure 6a as a white solid`（纯酮中间体 `6a` 固体） |
| **反应规模 / 分母** | 环己烷模型交联反应（详见 `EV-000020` / Scheme 3） | `5 gram scale` 反应（`4` 与 `5a` 反应后二氯甲烷研磨所得粗产物） |
| **实验条件** | 环己烷模型热/光交联测试（L50） | 二氯甲烷研磨纯化（`triturated with dichloromethane`），上清液中另有与 `homodimer 7` 混杂的未分离 `6a` |
| **产率定义** | 模型交联双加成物 `9` 分离产率 | 经二氯甲烷研磨得到的纯 `6a` 分离产率（不含上清液中残余 `6a`） |
| **表格上下文** | **非表格数据**（正文） | **非表格数据**（正文 L40；此前 `v1.0` 中 `conditions.table_column_context: "53% of pure 6a"` 系由 `EV-000023.source_column_literal` 误带入） |
| **原始 Evidence 位置** | `EV-000020`（L50 附近，对应 `PR-cyhex-adduct9-yield`） | `EV-000023`（`B004_P58_full.md` **L40**，`Results and discussion — Crosslinker synthesis`） |

---

## 三、根因结论与为什么**严禁直接将 `7.0%` 改为 `53%`**

1. **双重错误叠加**：
   - **错误 1（数值串行）**：初跑大模型将 3 条之前的 `PR-cyhex-adduct9-yield` 数值 `7.0` 错填到 `PR-2a-6a-yield`，随后 `v01_2` 的旧数字正则又把 `7.0` 误匹配到了 L40 中的化合物编号 **`homodimer 7`**，导致错误逃过拦截；同时模型还将审核备注键 `review_flag` 泄漏进了 `entities.json`。
   - **错误 2（材料主体混淆）**：即便把数值改为 `53%`，当前 `PR-2a-6a-yield` 绑定的 `material` 仍是终产物 **`MC-bisdiazirine-2a`**，而 L40 明确指出 `53%` 是**中间体酮 `6a`** 的研磨分离产率（后续还需 L44 经 3 步反应生成重氮烷 `8a` 再氧化得 `2a`），直接把 `53%` 挂在 `MC-bisdiazirine-2a` 上仍构成材料归属失真！
2. **当前处理**：继续在 `Batch004_Top60_Master_v1.1` 中保持隔离，等待项目负责人裁定以下选项之一：
   - `[ ]` **选项 A**：在后续版本中为中间体 `6a` 独立登记 `MaterialComposition`（或核验现有中间体节点），再将 `53%` 正确归属至 `6a` 并移除错误的 `table_column_context`；
   - `[ ]` **选项 B**：保持本条永久隔离在 `review.json` 中（因该文核心关注终产物 `2a`/`2b` 的胶粘剂交联性能，中间体研磨产率非必需性质）；
   - `[ ]` **选项 C**：其他人工裁定（请填写说明）。
