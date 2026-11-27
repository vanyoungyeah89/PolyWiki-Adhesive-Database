---
name: polywiki-five-scientific-entities
description: 依照统一的五类科学实体和递归材料组成，忠实抽取、校验并审查高分子材料论文。
version: 1.0-rc2-Batch003-Proposal
status: PROPOSED_NOT_APPROVED
upstream_repo: https://github.com/PolyFT/PolyWiki-Extraction-Skill
upstream_commit: a5852abc7457fa745e732d5116ff9274fdf849ba
---

# PolyWiki 科学信息提取与审查 Skill

**当前唯一工作入口**：[release/current/README.md](release/current/README.md)  
**当前科学模型**：[specification/CURRENT.md](specification/CURRENT.md)  
**初始科学依据**：[五核心科学实体定义](references/五核心科学实体定义.md)及[跨子领域示例手册](references/跨子领域示例手册.md)（原文保留）。

**核心研究目标**：用**一套科学实体**将热塑、热固、弹性体、均/共聚物、共混物、复合材料、功能材料、阻燃和可降解体系纳入可追溯、可比较、可推理的科学知识关联网络。

## 最高优先级硬约束：只依据用户提供的文字语料（SUPPLIED-CORPUS TEXT ONLY）

**2026-11-12最新裁定（覆盖之前的“只读主文/禁止SI”决定）：给什么文本，就只依据什么文本抽取。** 用户提供论文主文时仅读主文；提供主文和Supporting Information/补充材料时两者均可抽取；单独提供SI时亦可按实际文字提取。**未提供的文件一律不主动检索、下载、追查或补齐**，不得因此判定抽取错误。允许来源须对应实际提供的文件、具体位置和逐字摘录；不同文件不得混同。始终不读图、不OCR、不根据常识虚构来源未写出的事实。

- **PDF**：只读取PDF文本层，包括正文、可读取的文字表格、标题、脚注、图注与明确写成文字的结果。不得渲染图片、调用图像理解/OCR、查看图内曲线或示意图。
- **HTML**：只解析当前提供文档中的可见文字与HTML表格；忽略 `img`、`picture`、`svg`、`canvas` 及嵌入媒体。不得下载图片或追踪图片URL。
- **Markdown**：只读取正文、文字表格、代码中明确的文本；忽略图片引用（包括 `![alt](path)`）、HTML图片标签和嵌入的Base64图像。
- **图注是文本**：图注/正文已经明确写出的事实可以抽取，必须标为“图注文字”或“正文文字”；不把图注未写出的形貌、化学键、曲线趋势、峰位、定量数值从图中补出。
- **图像一律不解析**：示意图、化学结构图、反应路线图、SEM/TEM照片、XRD/FTIR/Raman/XPS谱图、曲线、柱状图及插图内的文字/坐标均不作为直接抽取来源；不得目测读数、读峰、推断趋势、识别结构或解释机理。
- **文字没有提供时直接不记录**：不能根据材料名称、配方常识、图片占位符、图注之外的画面或领域常识补全内容。无明确文字证据的候选项不进入五实体。
- **不额外找图**：不得为了补齐材料、图谱或机理自动访问图像链接、SI图片、第三方图片、OCR工具或视觉模型；只有用户以后明确更改本规则才允许改变。
- **数据溯源**：每一条新抽取事实必须指向具体的原文文字段落、文字表格单元、文本脚注或文本图注；缺少可定位文字证据时不可标为已核实。
- **来源差异**：输入是可读取文本不足的扫描PDF时，不自动OCR；报告“文本层不足，无法核验”，不猜测图片中的内容。

- **输入边界**：只读取用户实际提供或明确指定的文档文字，不自行检索百科、化学数据库、外部文献或图像补全该论文内容。
- **来源核验字段**：每条新实体至少有一条`evidence_refs`，对应证据必须含`source_kind`、`source_loc`及逐字摘录`source_excerpt`。只允许正文、方法、文字表格、文字脚注、文字图注等文字类别。图像类别或不在输入中的摘录必须导致校验错误，不能入库。

此约束优先于历史审查文档中“读图、谱图逐峰、曲线目测、图像回补”等旧任务要求。历史报告保留，但图像来源的发现不作为本规则下的有效科学事实。

## 一、必须遵守的科学准则

1. **五实体固定，具体组成开放**。只使用`MaterialComposition`、`ProcessCondition`、`TestProtocol`、`PropertyRecord`、`MechanismEvidence`；不用不同材料体系各自专用的核心Schema。
2. **递归 Composition**。上层材料`components.ref`引用下层已登记材料，不将组成展开为无链接字符串。具体的序列、交联、接枝、IPN、核壳等拓扑只有原文提供才记录，不用组成引用推断化学键或相态。
3. **严格遵从论文**。论文给什么记录什么；没有给出的可选字段直接省略。不得自行补画聚合物结构、端基数量、分子量、配比、化学式、仪器参数、机理；不得用`unknown`、`not_reported`、`unresolved`填满字段，也不写“论文缺少××结构”等无科学增量备注。
4. **组成、投料、测量结果分工**。Composition回答最终材料由什么构成；ProcessCondition保存实际投料和工艺历史；NMR实测单体组成、分子量、交联密度等实验结果归PropertyRecord。wt%、mol%、phr、名义配方及实测比例绝不自动混算。
5. **合成包含化学转化**。原料既可为单体，也可为聚合物；当聚合物解聚、醇解、水解、反应回收并形成新化学身份时，按合成（`synthesis`）记录。过滤、蒸馏、分离和纯化是工艺路线中的物理操作，不能冒称化学反应；不新增第六实体或第四工艺阶段。
6. **测试与工艺分界**。材料合成、混炼、成型、固化、退火、老化等归ProcessCondition；测试仪器、测试程序、试样规格和标准化测试前准备归TestProtocol。不能把3D打印演示或供应商规格包装成测试方法。
7. **一条性质一个值**。PropertyRecord不能合并不同性质/条件；原文报告的是范围就记录范围，不生成冒充来源的中点；非原文实验值不得冒充作者实测。材料—工艺—测试三元关系必须有实际来源支持，缺证据不得伪造占位节点。
8. **机理不冒充事实**。MechanismEvidence表述作者明确提出的驱动力、响应、效应方向、范围，链接支持与反对的性质记录；模型推测、表格相关性不等于经过独立验证的因果关系。
9. **科学事实与审查分离**。原文出处、源列/单位、审查意见、程序检查和知识入库状态不得与五实体主体混为一谈。
10. **结果状态清楚**。模型输出仅是候选，不是科学审查通过。357条主表预期单元的来源一致性验证不代表全文文本、机理或任何图片内容完成审查。

## 二、五实体的最小统一结构

- `MaterialComposition`：`id`, `name`, `material_type`, 可选`components`及原文提供的结构字段。每个`components`元素有`ref`，其他`role`、`amount`、`unit`、`basis`按来源填写；不强制终端聚合物拥有虚构的重复单元。
- `ProcessCondition`：`id`、原文可确认的`material`、`stage`、`preparation_inputs`/`products`、顺序操作及温度/时间/压力/气氛、产出形态。多步和多产物需保留正确物料方向。
- `TestProtocol`：`id`, `technique`, 可选标准、仪器、环境、试样规格、扫描或加载程序。
- `PropertyRecord`：`id`, `material`, `property`, 来源报告的`value`或`value_range`及单位；只有有科学依据时关联`process`、`protocol`。不完整记录不得自动入完整三元知识图谱。
- `MechanismEvidence`：`id`, `driver`, `response_property`, `direction`, `material_family`, `scope_features`及有证据时的`support_list`、`contradict_list`。不存测量数值。

具体Schema尚处于跨领域验证阶段，不能把这里的示例字段等同于所有体系的穷举字段表。

## 三、当前文献处理流程

1. **来源准备**：确认DOI、PDF/HTML/Markdown/TXT格式及文件版本，记录SHA-256、页码/文字表格/图注文字定位、解析质量。不得默默截断论文。
2. **材料和递归组成**：登记每个明确出现的材料、样品、原料及组成关系；区分最终材料Composition与真实投料；没有报告结构的材料只登记作者提供的名称等内容。
3. **工艺关系**：逐项识别合成、加工、后处理，分别记录真实原料、产物、操作、条件和历史承接。化学回收以聚合物为原料时按上述分类，避免产物作为自身工艺输入。
4. **测试协议**：逐方法记录来源给出的测试条件和试样准备；检查工艺成膜/热解残炭状态是否被完整链接到真实测试样品。
5. **性质记录**：从主表形成独立`table × sample × property × condition`事实清单；逐值核对原文表头、脚注、单位、数量级和来源；正文中的其他明确文字事实另行检查；图只读图题和图注文本；若用户提供SI文字，则同样核查其文字事实，不额外追索未提供的SI。
6. **机理证据**：只提取作者已陈述的机理，检查适用材料族、测试条件、支持/反对事实及是否存在原文内部冲突。
7. **结构校验**：运行`scripts/validate_current.py`，核对编号、递归引用、工艺物料关系、性质链接、机理引用；这些检查不替代人工科学审查。
8. **原文科学复核**：独立核对论文原文与提取候选；有冲突保留原文两种记录并将争议放入review层，绝不静默改写。
9. **版本与记录**：每轮在GitHub创建独立Markdown，追加`docs/ITERATION_LOG.md`，不覆盖原始版本或未经核对的来源数据。

## 第03轮文字证据校验

新增`scripts/validate_text_evidence.py`，对新输出实施硬性门禁：新实体的每条直接原文依据必须附带文字类别、原文定位和可在输入文本中找到的逐字摘录；图片、曲线、示意图和谱图不属于允许来源。模型若返回图像来源、凭空编造的摘录或断开的证据引用，程序报告错误并拒绝把候选视为通过；不偷偷删除原有候选事实。

**需要注意**：PDF文本层可能包含图内可选中文字，文字来源检查无法自动保证它们全部被版面识别并排除，仍须依据原始文字段落/文字表格/文字图注判断；不得声称做过图像核验。

## 四、当前程序（不调用接口也可校验）

```bash
# 当前单篇文献抽取，调用DeepSeek需在运行环境设置DEEPSEEK_API_KEY
python scripts/extract_current.py paper.md --doi 10.xxxx/xxxxx --output runs/paper

# 当前候选数据检查
python scripts/validate_current.py runs/paper/entities.json

# 历史主表审查快照的兼容检查；旧字段只列科学复核提醒
python scripts/validate_current.py release/current/papers/23/entities.json --legacy-snapshot

# 回归和主表来源一致性检查；无需大模型API
python -m unittest discover -s tests -v
python scripts/audit_core3_table_fidelity_v07.py
```

默认不加载经验规则：`--experience-profile none`。如需实验性启用审查提示，须明确选择`--experience-profile current`并记录提示词/模型/文献版本；当前经验**46条登记，active=0**。

抽取生成五个分层输出：
`entities.json`、`evidence.jsonl`、`review.json`、`source_manifest.json`、`validation_report.json`。抽取入口会保存候选和确定性校验结果，**不能据此自动发布知识库**。

旧`scripts/extract_deepseek.py`、`scripts/validate_entities.py`和旧builder仅用于历史实验复现；不得用旧的`chemical_identity_v04`必填或缺失参数占位规则指导新的抽取任务。

## 五、经验与科学裁定

- 完整经验库：`experience/registry.json`、`experience/cases/`；当前汇总：`experience/profiles/current.md`。
- 跨材料表示计划：`docs/POLYWIKI_UNIFIED_SCIENTIFIC_KNOWLEDGE_REPRESENTATION_DESIGN_2026-11-12.md`。
- 待裁定问题：`docs/SCIENTIFIC_MODEL_DECISION_REGISTER.md`，只在有真实来源与跨体系证据时调整科学规范。
- 论文23的最新化学回收科学判断：`docs/PROCESS_CONDITION_DEFINITION_AMENDMENT_DRAFT_2026-11-12.md`、`benchmarks/representation_validation/23/ROUND_06_PROCESS_CONDITION_DEFINITION_AMENDMENT_2026-11-12.md`。
- 每轮改动须记录原文定位、原数据和修改证据，不将程序结构通过率冒充科学事实准确率。


## 第04轮：经过来源裁定的异常防护规则（2026-11-12）

[逐项科学核查报告](docs/SKILL_ITERATION_ROUND_2026-11-12_ANOMALY_ADJUDICATION.md)核对了三篇Demo的20项文字来源异常：**14项确认当前记录问题、6项仍需具体原文/样品关联复核**。这是有限定范围的实体归属核对，非全文准确率，冻结JSON尚未据此重写。

- **原料及供应商规格不等于测试/工艺**：作者仅报告“as received”“without further purification”、牌号黏度或软化温度时，不为满足三元链接创建ProcessCondition或TestProtocol；但应保留确实报告的规格及来源。
- **事实优先、结构后置**：作者直接给出试剂完整名称时保留名称；仅凭通用化学名称不得补造论文没有以文字写出的SMILES、分子式、重复单元结构或具体组分比例；检查递归节点是否有可逐字定位的文字依据。
- **源报告值与计算量严格分开**：400–500°C区间不是450°C测量点；“70 wt% PA in H2O”不自动等同于作者单独报告30 wt%水。原文抽取层只存来源事实。
- **加工/转化与测试边界**：3D打印加工演示归ProcessCondition；化学醇解/解聚归合成（含化学转化）；作者直接报告的合成收率不意味着存在独立收率测量TestProtocol。
- **保留原文差异**：正文Tm与表格Tm不一致时分别保留出处与条件，不能以虚构“未知测试方法”补全；真实测量方法必须有文字来源。
- **条件性事实不升级为确定记录**：只有用户提供的文字中明确记载“random copolyesters”才记录其适用样品；PALS膜样品制备历史须有用户提供文本的真实文字依据，不能仅凭材料相同或测试规格推定工艺；背景化学单体不得无来源地冒充实际实验投料。
- **关联修订先追踪依赖**：撤销伪节点前列出其PropertyRecord/ProcessCondition/MaterialComposition引用，确保保留真实数值、原料身份和工艺事实；修订候选、原值及逐字来源在review/evidence层记录，禁止静默覆盖冻结历史快照。

## 六、统一版本与清理纪律

**日常开发只用`main`和`release/current/`。** 具体数据来源和审核边界见`release/current/manifest.json`。

历史实验分支已合并独有测试并在主分支保留提交可追溯关系；历史重复工作流、临时触发文件可清理。若历史审查快照仍被科学反例测试引用，暂保留作负向回归夹具，不作为另一个正式版本；删除前须先确保最新回归仍成立。

**只有用户另行明确要求改变科学范围、三元关联准则或允许推断时，才变更相应科学规则。**


## 第08轮主文复审（2026-11-12）

历史20项检测异常中，5项仅要求补查SI，因当前“仅限主文”范围调整而退出任务，不能说它们已被数据修复。剩余15项已有数据修订候选，原冻结JSON并未覆盖；第08轮再发现论文25的植酸无来源SMILES/分子式和木粉普遍成分误用作真实材料组成，已加入修订候选。主文范围的其他审查事项仍需独立验收。经验登记`ECORE-019`规定主文文字的唯一来源及评价分母，作为来源硬规则执行，不通过经验自动激活。


## 第10轮来源政策更正（2026-11-12）

之前第07–09轮采用的“主文唯一来源、拒绝SI文件名”已被用户纠正并废止。真正的规则为“输入文件集合决定抽取与评价范围”：可包含主文、SI或其他提供的文本，不主动获取额外文件；只读文字、逐字溯源、绝不读图/推断。此前5项SI相关问题**仅在SI未提供时不构成缺漏**；如当前任务明确提供相关SI文字，可进入本次输入范围进行抽取及证据核对。历史修订候选保持不变，重新评价时按实际输入文件集合判定。


## 第11轮：提供多份语料的逐文件证据门禁

单文件调用保持兼容；多文件可重复使用`--additional-source`指定实际提供的主文、SI或其他文本附件。每条证据新增`source_file`，必须准确对应输入文件名，逐字摘录只能在该文件内校验；不接受从合并文本其他文件“借用”证据。源清单记录每个文件哈希、格式、页数。详见`docs/SKILL_ITERATION_ROUND_2026-11-12_MULTIFILE_PROVENANCE.md`与`ECORE-020`。

```bash
python scripts/extract_current.py paper.md --additional-source paper_SI.md --doi 10.xxxx/xxxxx --output runs/paper
```

现阶段每篇语料总长度仍受`--max-input-chars`约束，超长将显式报错；新测试提交不等于已获得CI通过或证明端到端科学准确率。


## 第12轮：科学事实核对与简洁JSON分层（2026-11-13）

正式抽取默认输出`entities.json`（五实体科学字段及必要关联）、`evidence.jsonl`（文件身份、位置、逐字引文、原文表头/单位）、`review.json`（原文冲突、审查状态）、`validation_report.json`（程序校验）、`source_manifest.json`（语料/哈希）。不把来源、校验或历史工程对象堆叠到五实体里。源值、单位、递归组成、工艺流向和关联必须保留。原文未给的参数不能靠推断添加，旧`unknown`占位不作为科学事实。

旧冻结JSON保留不变：三篇已生成`benchmarks/science_only_candidate/20|23|25/`并行分层候选，按此前已裁定数据修订后共有545实体及369条性质。字段可逆性已经在本轮连接器环境核对；**历史定位证据不等于已核对逐字原文，不可作为新版来源门禁通过的证明**。论文23测试协议中列出FTIR特征峰属于性质观察错置，必须另行科学审查，不能把峰位当仪器采集条件。具体见`docs/SKILL_ITERATION_ROUND_2026-11-13_SCIENTIFIC_FIDELITY_AND_JSON_LAYERING.md`。


## 第13轮：测试条件与作者观测结果严格分离

已核查论文23正文中的ATR-FTIR、WAXS和rFDCA-FTIR文字峰位。**峰位置、化学位移、纯度、试验测得的响应等属于结果，不得作为TestProtocol的仪器采集参数**。只在作者文字足够支持具体样品—性质—条件时形成PropertyRecord；不能为增加记录数而臆造性质值或来源。对应16条历史`TestProtocol.parameters`字段已形成独立候选修订，原字段逐字保存于patch及`protocol_result_field_review.json`，正式冻结数据不覆盖。主文已核实的短文本锚点仅能证明限定来源文字存在，不能冒充全篇准确率。参见`docs/SKILL_ITERATION_ROUND_2026-11-13_PROTOCOL_RESULT_BOUNDARY.md`和`ECORE-022`。


## 第14轮：新增未见环氧论文测试（2026-11-15）

独立输入论文DOI `10.3390/polym15061455`，纯文字主文及四张表冻结于`benchmarks/unseen_demo_2026-11-15_26_epoxy_imogolite/`。在五实体结构上形成7材料、3工艺、5测试、41性质、2机理的**GPT-6辅助候选**，39条表格性质单元逐值对照所保存的文字表格。注意：该结果并非本仓库DeepSeek API真实运行，不是模型泛化性能数值。

**新增表格边界规则**：在将文字表格建为PropertyRecord之前，先确认多层表头的列宽、样品与性质的行列方向及原始数据分母。列数不一致或样品在列的转置表格应在`review.json`给出警报，不能直接按统一“样品为行”猜测；对照组的“Pure/Neat”标签也不能覆盖表中真实固化剂和填料用量。只记录已给的值、单位、方法；指标相互矛盾或作者归纳性机理较强时独立审查而不改写原表。相应经验`ECORE-023`为未见论文来源核对实例，未自动激活。
## 胶粘剂批次实证澄清补充（`v1.0-rc2-Batch003-Proposal`｜`PROPOSED_NOT_APPROVED`）

> 本小节仅对 Batch003 四篇胶粘剂文献主文文字抽取与格式规范化中反复出现的五处边界作最小文字澄清，**不新增第六实体、不改变五实体核心骨架或五文件输出集合、不修改 Validator/测试、不激活经验库（`active=0`）、不放宽纯文字/禁读图/禁抓 SI 红线**。

1. **单文件 `source_file` 规范化审计边界**：单文件输入下若模型回写论文标题或目录短名并触发 `single_input_identity` 规范化，必须在 `review.json` 保留模型原始回写名与规范化原因，并逐条核查 `source_excerpt` 在实际输入文件中的精确行号与章节；**来源身份规范化绝不等同于科学证据核验通过**（实证：Paper19 `EV-000001`–`EV-000073`）。
2. **逐字摘录连续性、疑似排版/单位错误与禁止反算边界**：
   - `source_excerpt` 须为原文连续逐字子串，不得剥离标题标记后跨空行拼接不连续段落（反例：Paper15 `EV-000005`）；
   - 遇到高度疑似作者或排版导致的异常单位/尺寸表达（如 Paper17 `'200 µ inch^2'`），必须保留原文字面值并在 `review.json` 显式标为疑似单位/排版错误，严禁私自改写单位或换算近似值（如 `∼1.5 kg` 不得改写为 `1500 g`）；
   - 严禁由总能量与功率反算未报告的辐照时长（如 Paper17 `3000 J`），亦不得将实验总样本量擅自拆分赋给单配方（如 Paper19 总体 `9` 通道）。
3. **Retired Evidence 生命周期与活跃层隔离**：当历史证据因摘录不合规或错绑被替代时，须保留原 `evidence_id`、原摘录、废弃原因及替代关系（如 `status="RETIRED"` / `superseded_by`），严禁静默删除；同时确保活跃实体不再引用已废弃证据，且永不重新激活（实证：Paper15 `EV-000005`、Paper16 `EV-000019`）。
4. **跨论文主库汇总的外部命名空间与双轨隔离**：单篇五文件内的原始局部 ID（如 `TP-1H-NMR`、`TP-lap-shear`、`EV-000001`）保持原貌不改名；跨论文入库汇总仅在外部索引层使用 `<PaperID>::<LocalID>` 全局主键消除重名碰撞，并将合法缺链的不完整三元记录（`SOURCE_LINK_NOT_PROVIDED`）与暂定待科学核验记录（`PENDING_SCIENTIFIC_VERIFICATION`）分列隔离，禁止自动并入已确证完整三元知识图谱。
5. **跨论文 `v0.8.1` 字段一致性与科学层零审计泄漏约定**（严格遵循官方 `docs/FIVE_ENTITY_FIELD_SCHEMA_REDESIGN_V081.md`、`docs/JSON_DATA_LAYER_DESIGN_V08.md` 及 `benchmarks/unseen_demo_2026-11-15_26_epoxy_imogolite/`，不新增第六实体、不引入旧版 `chemical_identity_v04` 或 `unknown` 占位）：
   - `entities.json` 顶层统一使用 `schema`、`source_doi`、`entities`；单篇目录 `papers/<PaperID>/` 严格仅保留五层标准文件（`entities.json`、`evidence.jsonl`、`review.json`、`source_manifest.json`、`validation_report.json`），覆盖率统计等衍生报告外置于 `reports/`；
   - `ProcessCondition` 统一使用 `id`、`name`、`material`（原文明确单一目标材料时填写）、`stage`、`description`、`inputs`、`operations`（结构化 `{order, operation}`，避免混用 `ordered_operations`）、`conditions`、`evidence_refs`；
   - `TestProtocol` 统一使用 `id`、`name`、`technique`（必填，取自原文）、`standard`、`instrument`、`specimen`、`reported_repetitions`、`conditions`（将测试专属参数统一收拢进 `conditions`，避免在顶层散落大量自创键名）、`description`、`evidence_refs`；
   - `PropertyRecord` 顶层仅保留核心科学骨架与统一 `conditions` 字典，不散落自定义上下文键名；
   - `MechanismEvidence` 在存在对应定量 `PropertyRecord` 时按原文逐条填写 `support_list`（及有反例时填写 `contradict_list`），纯定性谱学/显微机理诚实保留 `support_list: []`，绝不强行凑链；
   - 严禁将行号后缀（如 `_L53`、`_L101`）、“reported in L53 / qualifier preserved”等抽取过程注释、SI 指针或拼写异体行号备注写入 `entities.json` 字段名或字段值；原文多值冲突在 `conditions` 内以纯科学数组并列保留，完整行号与裁定说明写入 `review.json` 与 `evidence.jsonl`。
