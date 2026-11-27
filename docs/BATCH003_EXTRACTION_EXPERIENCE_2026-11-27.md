# PolyWiki Batch003｜四篇胶粘剂论文主文文字抽取与审核经验总结（2026-11-27）

- **对照官方基线**：`PolyFT/PolyWiki-Extraction-Skill` `v1.0-rc2`（分支 `main`，锁定 Commit `a5852abc7457fa745e732d5116ff9274fdf849ba`）
- **资料范围（严格主文纯文字）**：仅基于 Batch003 四篇规范主文 Markdown（`Paper15_full.md`、`Paper16_full.md`、`Paper17_full.md`、`Paper19_full.md`）、权威 `v01.3` 候选五文件、四篇历史 `Audit_Report.md`、正式入库前门禁与 Dry Run 报告及负责人自审整改记录；**未读取任何未提供 SI、未读图、未执行 OCR、未借助外部化学库补全**。
- **诚实边界声明**：本经验总结记录主文纯文字抽取与离线审核中观察到的真实问题与处理方法，**不宣称四篇论文已完成含图谱与 SI 在内的全篇科学验收，也不将单批次经验夸大为未经跨领域 A/B 验证的普适科学定律**。

---

## 1. Batch003 实际工作流程

Batch003 Failed4 四篇论文（Paper15、Paper16、Paper17、Paper19）完整经历了六个严格隔离、版本冻结的迭代阶段：

1. **原始主文归档与首次抽取重跑**：锁定官方 Skill `v1.0-rc2`（`a5852abc...`）与规范主文 Markdown（SHA-256 冻结），通过官方入口执行重跑生成五文件候选（`entities.json`、`evidence.jsonl`、`review.json`、`source_manifest.json`、`validation_report.json`）。
2. **多轮离线定向科学整改（`v01` → `v04.1` → 独立整改 `v01` → `v01.1` → `v01.2`）**：每轮均新建独立版本目录、校验历史版本 SHA-256 零漂移；落实 6 项前期正式裁定（`DEC-01`–`DEC-06`），将实体层混杂的审核评论、来源行号与未决说明全量迁入 `review.json["migrated_entity_annotations"]`。
3. **18 项人工终审决议落地（`v01.3 Human Resolution Patch`）**：逐条闭合 `HR-P15-01`–`HR-P19-08`（3 项实施最小实体/证据修改：`HR-P15-02`、`HR-P19-03`、`HR-P19-08`；15 项实体零改动并强化 `review.json` 标记），通过官方 Validator 四篇 `0 errors` 与 4 套共 66 项回归测试。
4. **文档收口与正式入库前门禁 / Dry Run**：完成重复目录重命名标记与 CHANGELOG 独立勘误；实跑官方 `validate_current.py`、`validate_text_evidence.py`、`unittest`（`234/235`）与 `audit_core3_table_fidelity_v07.py`（`357/357`），建立 6 张 Dry Run 映射表并暴露跨篇局部 ID 重名（`TP-1H-NMR`、`TP-lap-shear`）与审批门禁缺口，按规输出 `B. IMPORT BLOCKED`。
5. **负责人自审准备与 73 条来源身份专项审计（`OWNER_SELF_REVIEW`）**：拆分不完整三元（11 PR / 12 缺失字段）与待科学核验（`PR-P19-32`/`33`）索引，逐条核验 Paper19 全部 73 条 `single_input_identity` 修正记录，形成 21 项负责人自审台账。
6. **负责人批准后的正式归档（`Batch003_Failed4_Master_v1.0`，27 文件）**：在项目负责人（`vanyoungyeah89`）于 `2026-11-27T21:48:43+08:00` 明确批准 21 项自审裁定与隔离边界后，基于副本写入 `05_正式数据/Batch003_Failed4_Master_v1.0/` 并完成入库后校验与冻结资产零漂移复核。

---

## 2. 四篇论文分别遇到的问题

### 2.1 Paper15（`10.1073/pnas.2301364120`，水下自适应凝胶化胶粘剂）
- **机制键名错误与断链**：初跑中全部 6 条 `MechanismEvidence` 输出了 `"mechanism_id"` 而非标准 `"id"` 键，造成 `EV-000082`–`EV-000087` 的 `target_ref` 为空；`PC-synthesis-PBMA.inputs[0]` 引用了未在 `MaterialComposition` 注册的真实单体原料 `SM-pyrenebutanol`（L71/L75）。
- **摘录非逐字与跨空行拼接**：6 条摘录因剥离 Markdown/HTML 标记（如 `*SI Appendix*`、`4-cm<sup>−1</sup>`、`^1H-NMR`、`10<sup>−1</sup>`）或插入 `...` 未命中原文；`EV-000005` 剥离了 L73 标题标记 `### ` 并跨空行 L74 拼接 L75 正文。
- **对照组工艺语义争议（`HR-P15-01`）**：对照组 `p(PMA-MEA)` 性能记录 `PR-adhesion-control-pPMA-MEA-PI-plasma` 关联的是自由基聚合合成工艺 `PC-synthesis-pPMA-MEA`，而非水下凝胶固化工艺，易被误读为“水下固化”。
- **近似数值保真**：L53 原文 `~600 kPa`（`PR-adhesion-PI-80C-40min`）初跑被写成定值 `600`。

### 2.2 Paper16（`10.1126/sciadv.adw1288`，高韧性可逆双功能胶粘剂）
- **原文内部双值差异与条件归属模糊**：
  - `10:7 TCD-V` 搭接剪切强度：L45（`EV-000067`）报 80°C 6 h 为 `10.9 MPa`、80°C 16 h（`PR-P16-17`）为 `12.1 MPa`；L49（`EV-000103`）前句仅明列 `10:1, 10:2, 10:3, 10:5`（80°C 6 h），随后报 `10:7 = 12.1 MPa`（`PR-P16-52`），具体固化时间归属无法从主文独立证实（`HR-P16-01`）。
  - `10:5 TCD-V` 的 $T_g$：L49（`EV-000072`）报 `58.4 °C`（`PR-P16-21`），L55（`EV-000104`）报 `63.5 °C`（`PR-P16-53`）（`HR-P16-02`）。
  - 热压时长：Results L53（`EV-000014`）报 `1 h`，Methods L101（`EV-000105`）报 `30 min`（`DEC-01`）。
- **投料计量与标称比例基准差异（`HR-P16-03`）**：`PC-TCD-V-mixing` 实际投料为 `0.5 g, 1.8 mmol` 胺 + `0.25 g, 1.4 mmol` TCDAcAc（`EV-000011`, `EV-000106`），但作者标称配方 `10:7`（与 `1.8:1.4 = 9:7` 不同）。
- **不完整三元关系（`HR-P16-04`）**：`PR-P16-22, 23, 25, 49, 50, 51` 共 6 条记录在主文中未给出可证实的 `process` 链接（含商业对照胶与真空/水相 DFT 表面模型）。
- **已废弃证据与实体层注释污染**：`EV-000019` 原先错误地将定性储能模量句挂到 `TP-DFT`；另有 17 处冲突/来源说明字段与 `(Fig. 4C)` 等纯附图引用曾混入 `entities.json`。

### 2.3 Paper17（`10.1002/adma.202502040`，可光固化/微波化学回收胶粘剂）
- **微波功率双值与能量—时间误判（`DEC-02`, `HR-P17-01`）**：Methods L131 报 `72 W`（`EV-000007`）、Fig. 3 图注 L53 报 `7 W`（`EV-000043`），总能量直报 `3000 J`（`EV-000045`）且未报累计有效微波辐照时间；早期 `v03` 曾把光固化时长 `30 s` 误用于计算 `72 W × 30 s = 2160 J` 并推算 `41.67 s`，构成典型“误用他步时长推算未报参数”错误。
- **疑似原文单位/排版错误（`HR-P17-02`）**：`TP-swell-water` 原文 L133（`EV-000017`）逐字印为 `'200 µ inch^2'`，高度疑似排版错误（易被误改写为 `200 µm`）。
- **同义试剂异拼（`DEC-03`）**：三乙醇胺在 L47 拼为 `TEOA`（`EV-000040`），在 L87/L109 拼为 `TOHA`（`EV-000044`）。
- **缺未提供 SI 导致条件未决（`HR-P17-03`）**：`PR-P17-07`（48 h）与 `PR-P17-08`（72 h）的水溶胀介质（TDW vs tap water）须查未提供的 `SI Figure S13 Table C`。
- **不完整三元关系（`HR-P17-04`）**：`PR-P17-10`（折射率 `1.62`）与 `PR-P17-12`（`4` 次循环）缺少原文测试协议 `protocol`。

### 2.4 Paper19（`10.1002/advs.75746`，超分子导电胶粘剂 SCA）
- **73 条单文件来源身份偏差**：模型在 `Rerun_v01` 中将全部 73 条初始证据（`EV-000001`–`EV-000073`）的 `source_file` 误写为论文短名 `Paper19_Supramolecular_Conductive_Adhesive.md`，而非真实输入文件名 `Paper19_full.md`，触发了官方程序 `single_input_identity; verbatim_quote_still_must_match` 规范化；另 `EV-000041`–`EV-000043` 曾存在 Unicode 剪切速率符号（`ɣ̇ = 0.1 s<sup>−</sup> ^1`）保真差异。
- **未报告分子式与投料克数（`DEC-04`, `HR-P19-04`）**：初版凭化学常识给 `MC-DOPA-HCl` 补造了原文未报告的分子式 `C8H12ClNO2`；`SCA_5`/`SCA_10` 缺少具体投料克数。
- **概念混同与暂定材料归属**：
  - `5 wt% AgNS`（质量分数，L43 开路现象 `EV-000120`）易与 `SCA_5`（5 mol% $\text{Fe}^{3+}$-to-DOPA + 10 wt% AgNS）混同（`HR-P19-02`）；
  - `PR-P19-32`（`Cu–Au@SEBS >200%`, `EV-000101`）与 `PR-P19-33`（`Au@SEBS–Ti 410%`, `EV-000102`）对应的 L51/L53 原文仅称 `"SCA"`，离线归档缺 `Fig. 3c`/`Fig. S15`，对 `MC-SCA-7.5` 的归属只能标为暂定待核验（`HR-P19-05`）。
- **不支持的工艺/条件挂接与不完整三元（`HR-P19-03`, `HR-P19-04`）**：`PR-P19-31`（`>400% strain`, `EV-000100`）曾被错误挂接 `process="PC-SCA-bonding"` 与 `test_conditions="80°C, 6–10 s, 5 kPa"`；解除后与 `PR-P19-08.process`、`PR-P19-39.protocol` 共构成 3 条 PR / 4 个缺失字段的合法 `SOURCE_LINK_NOT_PROVIDED`。
- **样本量口径、措辞差异、单位换算与覆盖分母偏差**：
  - 9 个测试通道为整体实验总通道数（`PR-P19-29`/`30`），不能拆给单配方 $n$（`HR-P19-06`）；
  - Abstract L15 `over 5 reuse cycles`（`PR-P19-41`）与 Conclusion L102 `five reuse cycles`（`PR-P19-42`）及 L90 分器件次数表述不同（`HR-P19-07`）；
  - 覆盖表 `FG-P19-30` 曾把原文 `∼1.5 kg`（L108）偷偷换算为 `1500 g` 并丢失 `∼` 符号（`v01.2` 修正）；
  - 无法穷举的图曲线与未提供 SI 集合（`FG-P19-38`）曾混入原子分母导致虚假全篇覆盖率（`DEC-06` 移出原子分母，明确区分主文 `34/34` 与全篇 `UNVERIFIABLE_WITHOUT_FIGURES_AND_SI`）。

---

## 3. 每类核心问题的具体处理方法

### 3.1 来源与证据（重点案例：Paper19 `EV-000001`–`EV-000073`）
1. **确保 `source_file` 与真实输入文件名一致**：以 `source_manifest.json` 登记的实际输入文件名为唯一标准；若模型回写了论文标题/目录短名（如 Paper19 全部 73 条将 `Paper19_full.md` 误写为 `Paper19_Supramolecular_Conductive_Adhesive.md`），必须在 `review.json["separated_annotations"]` 保留原始回写名、规范化名与修正原因，并逐条核查确认其并非冒充未提供的 SI 文件。
2. **逐字核对 `source_excerpt`**：禁止省略号截断、禁止改写标点/单位、禁止跨空行拼接标题与正文；保留原文 Markdown/HTML 标记与 Unicode 符号（如 `4-cm<sup>−1</sup>`、`ɣ̇ = 0.1 s<sup>−</sup> ^1`、`∼1.5 kg`、`200 µ inch^2`），以 NFKC 空白归一化 + 单行精确子串双重核对。
3. **核对 `source_loc` 准确性**：将每条摘录实际命中的 1-based 行号反查其所属 Markdown 标题层级（`##`/`###`），逐条确认 `source_loc` 的章节与行号与原文一致（Paper19 73/73 全部单行命中且 `0` 条章节/行号错位）。
4. **严格区分来源身份修正与科学证据核验**：**Paper19 的 `73/73` 来源身份及逐字摘录核验成功，仅证明这 73 段引文确实逐字出自 `Paper19_full.md` 的对应位置，绝不代表 73 条科学结论或关联归属均已完成科学审核**（例如 `PR-P19-32`/`33` 虽逐字命中 L51，其材料归属仍为暂定待核验）。

### 3.2 不完整三元关系（11 条 PR / 12 个缺失字段）
- **处理原则**：遵循五实体模型与 `SKILL.md` §2 / `CURRENT.md` §4，绝不新增第六实体，绝不为凑齐 `(material, process, protocol)` 三元而伪造“未知工艺/未知协议”占位节点：
  - **缺 `process`（7 条）**：Paper16 `PR-P16-22, 23, 25, 49, 50, 51`（对照胶与 DFT 计算表面模型无工艺描述）、Paper19 `PR-P19-08`（`SCA_5` 黏度缺独立工艺）、Paper19 `PR-P19-31`（L51 `>400%` 应变解除不支持的 `PC-SCA-bonding` 后缺 `process`）→ `process` 留空，保留真实数值与原文证据；
  - **缺 `protocol`（4 条）**：Paper17 `PR-P17-10`（折射率 `1.62`）、`PR-P17-12`（`4` 次循环）、Paper19 `PR-P19-31`（未明示拉伸模式）、`PR-P19-39`（接头厚度增厚 `10-30 µm` 未报测量协议）→ `protocol` 留空，不臆造仪器或标准。
- **区分结构错误与合法 `SOURCE_LINK_NOT_PROVIDED`**：`BROKEN_ENTITY_REFERENCE` / `INVALID_ID` / `TEXT_EXCERPT_NOT_IN_INPUT` 属必须清零的硬性错误（`severity: error`）；而原文确未报告 `process`/`protocol` 触发的 `SOURCE_LINK_NOT_PROVIDED` 属合法审查提醒（`severity: review`），正式入库时**单列隔离于 `INCOMPLETE_TERNARY_AND_PENDING_INDEX.csv`**，不自动并入完整三元图谱，且与 `PENDING_SCIENTIFIC_VERIFICATION`（`PR-P19-32`/`33`）严格分列不合并。

### 3.3 原文冲突与疑似错误
- **原文双值不取平均、不择一**：Paper16 `10.9`/`12.1 MPa`（`PR-P16-16`/`52`）、`58.4`/`63.5 °C`（`PR-P16-21`/`53`）、`1 h`/`30 min`（`PC-HMA-hot-press`），Paper17 `72 W`/`7 W`（`PC-TetraALA-microwave-recycling`），Paper19 `over 5`/`five`（`PR-P19-41`/`42`）全部独立建记录或独立字段保留，冲突说明统一入 `review.json`。
- **绝不混同不同分母、单位或相近概念**：Paper16 `1.8/1.4 mmol` 与标称 `10:7` 保留 `STOICHIOMETRY_BASIS_UNRESOLVED`；Paper19 `5 wt% AgNS` 留于 `MC-SCA-family` 绝不混同 `SCA_5`；总体 `9` 通道绝不拆分为单配方 $n$；`∼1.5 kg` 绝不静默换算 `1500 g`。
- **绝不把推算值冒充实测值**：Paper17 仅保留直报 `3000 J`，删除 `72 W × 30 s` 与 `3000 J / 72 W` 推算。
- **疑似错误保留字面原貌**：Paper17 `'200 µ inch^2'` 原样保留并在 `review.json` 显式标 `SUSPECTED_UNIT_OR_TYPO_ERROR`，绝不私改为 `200 µm`。
- **不确定关系与缺来源字段**：Paper17 溶胀介质、Paper19 `PR-P19-32`/`33` 暂定 `MC-SCA-7.5` 均维持未决/隔离；`MC-DOPA-HCl` 分子式 `C8H12ClNO2` 与 `SCA_5`/`10` 投料克数等无来源字段直接省略。

### 3.4 Retired Evidence（Paper15 `EV-000005` 与 Paper16 `EV-000019`）
- **保留历史不删除**：两条废弃记录均完整保留原始 `evidence_id` 与原摘录供审计溯源；
- **永不重激活与活跃层隔离**：`Paper15/EV-000005` 标 `status="RETIRED"`, `target_ref="RETIRED_SM_PBMA_monomer_cross_line_excerpt"`, `superseded_by=["EV-000089", "EV-000090"]`，并将 `SM-PBMA-monomer.evidence_refs` 切换至 `["EV-000089", "EV-000090"]`；`Paper16/EV-000019` 保持 `target_ref="RETIRED_PR_storage_modulus_unknown"`；
- **入库双条件判定**：汇总索引必须同时识别 `status == "RETIRED"` 与 `target_ref.startswith("RETIRED_")`，统一划入 `RETIRED_AUDIT_ONLY`（2 条）与 `ACTIVE_PROVENANCE`（374 条），确保活跃实体 0 引用已废弃证据。

### 3.5 数据验证、科学审核、上游测试差异与历史统计过时问题
1. **四层状态严格分离**：
   - **JSON 结构校验通过**（`validate_current.py` `0 errors`）：仅证明实体骨架与内部引用合法；
   - **Evidence 逐字核验通过**（`validate_text_evidence.py` `0 errors`）：仅证明摘录在指定文字语料中逐字存在且无图像来源；
   - **人工科学审核通过**（`scientifically_verified = true`）：须由人类研究者/负责人逐条复核科学语义、冲突与暂定归属；
   - **知识库正式批准**（`knowledge_base_approved = true`）：须经项目负责人基于完整门禁与隔离策略正式授权后方可入库。
2. **官方 `234/235` 测试结果分析**：锁定 Commit `a5852abc...` 上 `test_single_file_false_source_identity_rejected` 失败（`0 != 1`），系因官方 `extract_current.py` 单文件模式对误报 `source_file` 做了 `single_input_identity` 规范化而非返回错误码 `1`；合规做法是**绝不私改官方程序或测试**，而是如实披露该上游已知差异，并对触发该机制的全部 73 条记录执行独立逐条溯源审计（见 `02_PAPER19_SOURCE_IDENTITY_AUDIT.md`）。
3. **历史 `Audit_Report.md` 统计过时问题**：
   - `v01.3` 内保留的四篇历史 `Audit_Report.md` 记录的是早期快照统计（Paper15 `EV=88` vs 当前 `90`；Paper16 `EV=106` vs 当前 `107`；Paper17 `EV=45` vs 当前 `46`；Paper19 `TP=15, EV=121, rev=3, 39 groups` vs 当前 `TP=18, EV=133, rev=4, 43 atomic groups + 1 scope note`）。
   - **防误用措施**：冻结历史报告原样留作审计链，同时在根目录设 `LATEST_VERSION_GUIDE.md` 并以程序直接解析最新 `entities.json` / `evidence.jsonl` / `validation_report.json` / `IMPORT_MANIFEST.json` 生成统计，严禁直接抄录历史 Markdown 报告中的数字。

---

## 4. 可以跨论文复用的经验

1. **单文件 `source_file` 规范化后的强制二次溯源核查**（Paper19 `EV-000001`–`EV-000073`）：无论程序是否自动规范化，只要 `separated_annotations` 出现 `single_input_identity`，必须核查 `model_proposed_source_file` 是否冒充未提供 SI 并验证每条摘录精确行号。
2. **不完整三元与待科学核验双轨隔离索引**（Paper16/17/19 共 11 条不完整三元 PR + 2 条待核验 PR）：避免将 `SOURCE_LINK_NOT_PROVIDED` 与 `PENDING_SCIENTIFIC_VERIFICATION` 混为一谈。
3. **跨论文局部 ID 命名空间隔离**（Dry Run 实测 `TP-1H-NMR` 在 Paper15/17/19 三篇重名、`TP-lap-shear` 在 Paper17/19 两篇重名、`EV-000001..` 四篇重编）：保持单篇 5 文件原局部 ID 零改动，仅在跨篇外部索引层使用 `<PaperID>::<LocalID>` 全局主键。
4. **Retired Evidence 双条件识别与审计隔离**（Paper15 `EV-000005`、Paper16 `EV-000019`）：兼顾 `status=="RETIRED"` 与 `target_ref.startswith("RETIRED_")`。
5. **胶粘剂高频易错边界核查**：区分“对照聚合物合成工艺 vs 粘接固化工艺”（Paper15 `HR-P15-01`）、区分“光固化时长 vs 微波回收能量”（Paper17 `HR-P17-01`）、区分“填料质量分数 vs 配位摩尔比编号”（Paper19 `5 wt% AgNS` vs `SCA_5`）、保护原文近似符号与单位（Paper15 `~600 kPa`、Paper17 `'200 µ inch^2'`、Paper19 `∼1.5 kg`）。

---

## 5. 只适用于单篇论文的特殊经验

- **Paper15**：对照组无 `-NCO` 共聚物 `p(PMA-MEA)` 粘接性能关联其自由基聚合合成工艺 `PC-synthesis-pPMA-MEA` 属该篇特定方案 A 裁定；荧光单体 `SM-PBMA-monomer` 跨 L39/L73 分散命名。
- **Paper16**：L49 句法列表（`10:1, 10:2, 10:3, 10:5` 后紧接 `10:7 = 12.1 MPa`）导致的局部语法作用域歧义；`PET-JAT403` 与 `TCDAcAc` 投料 `1.8/1.4 mmol` 与标称 `10:7` 的特定计量差异。
- **Paper17**：`'200 µ inch^2'` 的特定排版异常与 `TEOA`/`TOHA` 的作者拼写混用。
- **Paper19**：`Apple A8X CPU (17×16 mm)`、`0805/1206` 元件与荔枝/猕猴桃/苹果/菠萝重量传感演示的定量覆盖归类（`FG-P19-30`），以及 `Fig. 3c`/`Fig. S15` 句内统称 `"SCA"` 导致的 `PR-P19-32`/`33` 暂定归属。

---

## 6. 已经由官方 Skill（`v1.0-rc2` / `a5852abc...`）完整覆盖的规则

以下实践已在官方 `SKILL.md` 与 `specification/CURRENT.md` 中有明确条款，**衍生 Skill 无需重复造轮子**：
- 只读实际提供的文字语料、严禁读图/OCR/曲线读数、严禁主动下载未提供 SI（`SKILL.md` 最高约束 & 第 10 轮）；
- 多文件逐文件 `source_file` 归属与 `source_kind`/`source_loc`/`source_excerpt` 门禁（`SKILL.md` 第 03、11 轮）；
- 未报告可选字段直接省略、不得凭名称补造分子式/SMILES/投料、禁用 `unknown` 占位（`SKILL.md` §1.3 & 第 04 轮）；
- 不完整三元记录禁止伪造占位 `ProcessCondition`/`TestProtocol`、不得自动入完整三元图谱（`SKILL.md` §2 & `CURRENT.md` §4）；
- 原文冲突双值分别保留、不取平均、区间不生成中点、单位不偷偷改变（`SKILL.md` §1.7 & `CURRENT.md` §4）；
- 五文件分层输出、程序校验不等于科学审核通过、不静默覆盖历史快照、化学回收归 `synthesis`（`SKILL.md` §1.5, §1.9–1.10, 第 04/12/13 轮）。

---

## 7. 官方 Skill 尚可作最小文字澄清的规则

仅对 Batch003 实证暴露、原 `SKILL.md` 尚未细化到操作口径的 **4 处最小边界** 建议文字澄清（详列于 `docs/SKILL_IMPROVEMENT_PROPOSAL.md`）：
1. **单文件 `source_file` 规范化审计边界**：明确当模型回写标题/目录短名触发 `single_input_identity` 规范化时，不得把规范化本身等同于证据核验通过，须在 `review` 层保留原始名并逐条核对摘录行号与真实来源。
2. **疑似原文排版/单位错误与逐字跨行摘录边界**：明确如 `'200 µ inch^2'` 类疑似排版错误须原样保留字面值并在 `review.json` 显式标记；逐字摘录严禁剥离标题前缀后跨空行拼接不连续段落（Paper15 `EV-000005` 反例）。
3. **Retired Evidence 生命周期与活跃层隔离**：明确废弃旧证据应保留历史 ID 与原摘录、标明替代关系，不得删除亦不得被活跃实体继续引用或重新激活（Paper15 `EV-000005`、Paper16 `EV-000019`）。
4. **跨论文汇总时的外部命名空间约束**：明确单篇五文件内的局部 ID（如 `TP-1H-NMR`、`TP-lap-shear`、`EV-000001`）保持原貌不改名，跨论文汇总仅在外部索引层采用 `<PaperID>::<LocalID>` 映射并同步隔离不完整三元与待核验记录。

---

## 8. 不应加入 Skill 的经验

- 特定论文的具体化学品缩写映射或数值门槛（如 `TEOA`/`TOHA`、Paper19 `SCA_7.5`、荔枝 `∼25 g` 等）——属个案记录而非通用规范；
- 尚未经跨子领域 A/B 对照验证的启发式规则——官方经验库 `active=0` 纪律不得破坏；
- 任何试图通过程序自动改写单位、自动推导缺失时长/克数、自动裁决原文矛盾或自动把 `scientifically_verified` 置 `true` 的规则；
- 本地磁盘同步路径细节或特定云盘 CLI 重试策略——属本地工程运维，不属于科学抽取 Skill。

---

## 9. 仍然存在的风险与局限

1. **主文纯文字覆盖边界**：四篇归档均未包含未提供的图曲线数值与未提供 SI（如 Paper16 `Table S3`/`fig. S9`、Paper17 `Fig. S13 Table C`、Paper19 `Fig. 3a/3c/S12/S15`），Paper19 全篇定量覆盖仍为 `UNVERIFIABLE_WITHOUT_FIGURES_AND_SI`；
2. **正式库中的隔离条目**：`Batch003_Failed4_Master_v1.0` 已按负责人自审批准归档，但其中 11 条不完整三元 PR 与 2 条待科学核验 PR（`PR-P19-32`/`PR-P19-33` 暂定 `MC-SCA-7.5`）仍属**隔离层**，下游建模不可无过滤直接并入已确证完整三元训练集；
3. **上游已知单测差异**：官方仓库锁定 Commit `a5852abc...` 存在 `234/235`（`test_single_file_false_source_identity_rejected`）上游单测失败，待导师官方仓库后续版本统一修复；
4. **历史不可核验基线**：`v04.2`（空目录）与独立 `A02` 缺乏历史 SHA-256 基线清单，保持 `NOT_VERIFIABLE_NO_AUTHENTIC_BASELINE` 诚实声明。
