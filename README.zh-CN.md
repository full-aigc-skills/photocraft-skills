# PhotoCraft 独立技能

## v0.1.0-dev.61

技能补充中文任务、输入检查、失败恢复、脱敏交接和可复核的示例。独立技能的安装、工具可用性与实际任务交付分别核实。

源dev.60收敛重复执行实现：13 个领域技能的重复执行载荷收敛为唯一内置 **photocraft-harness** 技能——共享脚本（12 个文档化入口与执行契约 JSON）只保留一份，领域技能变为薄文档技能并按名称（`HARNESS_DIR`）路由执行。本仓库测试与同步脚本按新布局更新；目标平台与宿主验收仍开放；当前为开发版。

源dev.59候选增加公开任务会话：连续计划共用所属实例，固定任务根、独立阶段输出、能力身份和失败停止。实际headless与签名桌面五阶段创建／修订／关闭／重开／保存各只用一个实例，旧工程字节保全。共享可变工程及完整V1仍开放。[合同](docs/PhotoCraft-Task-Session.zh_CN.md)。

技能源dev.58候选保留已校验serve数值文本与原生ID语义，按实际聚合ID计费，并在安装前校验MCP生命周期；健康stdio／TCP及MCP会话复用单进程，零GUI启动。固定安装与完整9.6分别验收。[合同](docs/PhotoCraft-Numeric-Wire-Lifecycle.zh_CN.md)。

源dev.57候选补齐固定MCP初始化类型、非法Unicode安装前拒绝及精确错误路径，并使用紧凑UTF-8转发。真实扩展／逐请求元数据模式和大中文ID每条流共用一个进程，零GUI启动。固定安装及完整9.6另行验收。[合同](docs/PhotoCraft-Wire-Boundary.zh_CN.md)。

源dev.56候选在读取输入、安装及会话前校验MCP／serve stdio启动配置；保留原生参数兼容，同会话保存测试不启动GUI。固定发行与完整9.6单独验收。[合同](docs/PhotoCraft-Stream-Launch-Preflight.zh_CN.md)。

dev.55候选：自有桌面聚合剩余timeout传入实际MCP会话，12个签名GUI案例通过；固定安装与PC-TX-005完整输入验收分开记录。[合同](docs/PhotoCraft-Desktop-Aggregate-Supervision.zh_CN.md)。

源dev.54接入MCP与命令计划聚合逐步确认、子回执保全及挂起回复严格核验。[合同](docs/PhotoCraft-MCP-Aggregate-Supervision.zh_CN.md)。固定安装及完整9.6单独验收。

源dev.53增加serve stdio／TCP批量逐步确认、累计响应限额及已保存工程保全。[合同](docs/PhotoCraft-Serve-Aggregate-Supervision.zh_CN.md)。固定发布及完整9.6另行验收。

技能源dev.52监督公开serve stdio／TCP，延迟安装、保留原生认证并共用一个会话。回复或交付异常隔离全部连接，不重放。[合同](docs/PhotoCraft-Serve-TCP-Supervision.zh_CN.md)。聚合内部及完整9.6仍开放。

技能源 dev.51 增加 MCP 流式回复监督及延迟预检；serve／TCP和聚合内部逐项确认继续开放。[合同](docs/PhotoCraft-MCP-Stream-Supervision.zh_CN.md)。

技能源 dev.50 在固定 craft.5 上启用公开 `run / batch / convert / droplet` 逐步监督。每步回复验证后才允许下一操作，未知结果不重放。流式与嵌套聚合验收继续开放。[合同](docs/PhotoCraft-Public-CLI-Supervision.zh_CN.md)。

技能源dev.49锁定维护版CLI craft.5。真实craft.1 → craft.5 → craft.1及独立自有桌面探测通过；源回归按全量305项通过加唯一失败项在发行可下载后、源码不变的复验通过核验，初始下载404记录保留。插件固定安装待完成，raw／流式监督接入与完整首版仍开放。[版本证据](docs/evidence/runtime-version/source-validation.json)。[合同](docs/PhotoCraft-Runtime-Version-Transition.zh_CN.md)。

技能源dev.44将PSD门禁引用写入公共schema允许的输出观察，保留必要特性拒绝及旧顶层引用只读兼容。[合同](docs/PhotoCraft-Exchange-Protocol-Contract.zh_CN.md)。

技能源dev.43在安装前拒绝超出原生有限数值范围的整数字面量，超过Python整数长度限制仍保留准确字段路径；覆盖全部13个独立公开入口。内部droplet监督作为候选打包，公开运行时仍为craft.1。[合同](docs/PhotoCraft-Integer-Overflow-Contract.zh_CN.md)。固定发行验收另记，完整首版仍开放。

源dev.43打包未启用的原引擎droplet逐步监督运行时候选，保留原生临时会话与JPEG质量语义。公开运行时仍为craft.1。[设计与复现](docs/PhotoCraft-Supervised-Droplet-Candidate.zh_CN.md)。流式、公开接入及候选固定验收仍开放。

技能源dev.42打包run／batch／convert监督候选和只读能力门禁。公开运行时craft.1及公开入口行为不变，候选craft.4未启用。[范围与复现](docs/PhotoCraft-Supervised-Convert-Candidate.zh_CN.md)。候选固定安装与完整首版仍开放。

技能源dev.41 为只读原生交付／失败检查点重开增加工具语义验证，并输出稳定恢复字段；不能凭可解析JSON确认重开。14个真实原生故障及两条健康路径通过，完整候选与固定发布验收分别记录。[合同](docs/PhotoCraft-Readonly-Reply-Contract.zh_CN.md)。完整9.6与V1仍开放。

技能源dev.40 增加原生run／batch／droplet／convert安装前参数和严格JSON预检，保留固定运行时合法旧格式。完整入口回复合同、Harness创建／修订及完整首版验收仍开放。

技能源dev.39 修复公开入口的非法别名／命令类型异常，统一预检字段位置与稳定恢复字段；保存／导出回复必须验证路径与警告结构后才登记成功，未知回复不绑定、不继续编辑。候选与固定安装的真实保存后故障和桌面验收分别记录，完整首版仍开放。

技能源 dev.38 将已验证的运行时版本／构建输出／平台及自有桌面版本／二进制摘要绑定能力快照。headless 与桌面发现回复漂移会在下一次编辑前停止，并保留已保存的原生检查点；dev.42 固定验收另行记录，完整升级／回退仍开放。

技能源 dev.37 增加实际平面导出的颜色／ICC／整幅透明门禁与供应方回执保全，生成用量和本地编辑分开记录。[合同与证据边界](skills/photocraft-use/references/flat-export.md)。dev.41 RGB8固定验收已记录在插件证据中。

源候选 dev.36 增加 PSD 必要特性门禁、绑定源版本和实际观察摘要的损失接受及新会话 PSD 重开。真实智能对象转 PSD 的损失会被拒绝，明确接受不升级为保真；固定发行与安装另行验收。[设计与使用](docs/PhotoCraft-PSD-Policy-Architecture.zh_CN.md)。

开发技能源 dev.36 包含：严格预检、显式路由、能力快照、递归对象保全、PSD 功能观察和滤镜目标合同。历史固定版本证据保留原范围；本版本验收与宿主模型、完整首版验收分别记录。
dev.36 技能源还新增严格参数与批次检查、保存后的蒙版归属／状态、原生文字行范围／字距／行距，以及显式接受的字体替换。精确溢出／缺字覆盖及完整首版验收仍开放。


PC-DM-004尺寸变体完整合同已通过固定安装首用：留白、裁切、重采样、可编辑原生／PSD图层、安全区／尺寸拒绝、源工程及失败暂存保全。[验收架构](docs/PhotoCraft-Complete-Variant-Contract-Architecture.zh_CN.md)。完整首版继续开放。

图像、文字与图层设计需求进入，交付 `.pcraft`，适用时附 PSD 与平面导出。

当前技能源候选：`0.1.0-dev.60`；目标插件候选：`0.1.0-dev.75`；14 个独立技能（13 领域技能 + 1 内置执行 harness）。

已验证首次使用平台：macOS arm64、Python 3.11+。固定运行时安装在用户数据目录，技能文件保留在宿主加载目录。当前为开发版本；完整首版验收及通用 Skills CLI 实际安装仍未完成。

## 首次使用

在宿主中调用 **`photocraft-use`**。所有执行经由内置的 **photocraft-harness** 技能：将 `HARNESS_DIR` 设为该技能实际加载的绝对目录，`SKILL_DIR` 设为领域技能（如 photocraft-use）实际加载的绝对目录。以下入口在调用前安装并核验固定运行时。

<!-- CRAFT_FIRST_USE_START -->
```bash
: "${HARNESS_DIR:?Set to the actually loaded photocraft-harness skill directory}"
python3 -I -B "$HARNESS_DIR/scripts/cli.py" -- --version
python3 -I -B "$HARNESS_DIR/scripts/cli.py" -- commands --json
```
<!-- CRAFT_FIRST_USE_END -->

实际制作、所需输入、原生工程和局部修改参见[可编辑工作流](skills/photocraft-use/references/workflow.md)。[安装与技能入口](skills/photocraft-use/SKILL.md) · [版本绑定历史](RELEASE-HISTORY.zh-CN.md)。版本与命令查询验证安装和发现，不代表创作完成。

[首次使用入口证据](docs/evidence/craft-readme-first-use-navigation-20261007.json)。

固定安装路径验收：独立技能及 Art 混合工作流在含中文和空格的路径下，通过原生创建与重开、定点返工及导出；Art 另验证移动交付包。技能与运行时身份保持不变。该结果仅覆盖 macOS arm64 的本次首次使用场景。 [路径验收证据](docs/evidence/craft-fixed-unicode-path-first-use-20261007.json).

固定发行前的历史源码候选：结构损坏的 runtime／Node 锁在写运行时目录或下载前返回本地恢复诊断。五项候选原生首次使用通过；发布插件快照保持不变，新不可变发行安装需另行验收。 [锁诊断候选](docs/PhotoCraft-Lock-Shape-Architecture.zh_CN.md).

持久选区源码候选：独立技能补齐全部 49 个归属选区／通道命令分类及创建／重开／返工计划。原生检查验证活动选区持久化、命名 alpha 覆盖、受保护 tile 和局部蒙版修订。固定发行及实际安装副本验收仍开放。[技术方案](docs/PhotoCraft-Saved-Selection-Architecture.zh_CN.md)。

---

固定原生首次安装与完整命令恢复验收通过：新版五插件58技能逐项独立冷安装，十个Art技能分别安装四领域；四个原生下载半包SSL EOF恢复、72个原生保存后故障、四个健康命令返工及混合HD返工／恢复／移动包通过，全部安装摘要保全。仅关闭领域2.10／8.11与Art4.10；2639条命令逐项、GUI、模型、通用Skills CLI及完整V1仍开放。 [版本及证据](docs/evidence/codex-native-download-first-use-20261007.json).

固定发布前的候选记录：原生下载恢复候选：最多三次只读重试并丢弃半包；此前固定版本冷安装遇到SSL EOF失败，修复后的固定安装验收仍开放。

历史发行记录：当前独立技能源：`0.1.0-dev.19`；包含调整层／蒙版计划，固定安装待验收，完整 V1 仍开放。

当前固定失败暂存验收：插件 dev.17、独立技能源 dev.15。全部58项独立CLI冷启动、24个原暂存原生故障案例及37原生场景＋6合同检查通过；Art77领域包升级仍开放。[证据](docs/evidence/codex-failed-stage-first-use-20261007.json)。

固定领域客户端首用复验：Film 插件 dev.16／技能源 dev.15，Effect／Photo／Vector 插件 dev.15／技能源 dev.14。隔离 Codex 发现58项零错误；实际安装副本24类保存后故障、四个健康公开工作流和已发布 Art 引擎＋安装后 Vector 客户端六类故障通过，全部58项安装摘要保全。Art dev.75 内置旧领域分发包尚需升级，全量命令／GUI／模型验收仍开放。[版本绑定证据](docs/evidence/codex-public-workflow-session-first-use-20261007.json)。
独立技能源元数据：`0.1.0-dev.14`。公开工作流 Session 结构检查已纳入此源码；固定插件／Art 分发及实际安装验收另行记录。
先前固定版本协议故障首用复验通过：48个独立技能源共288例，实际安装副本24例及四领域健康返工通过；58项安装摘要保持一致。验收范围与固定标签见 [协议故障验收记录](docs/evidence/codex-protocol-fault-first-use-20261007.json)。全量逐命令／GUI验收以及Art领域包升级仍开放。

协议故障修复候选：本领域12项技能逐个单独复制、空运行时公开安装后，原生保存成功再注入六种坏回复全部通过（72例，零跳过）。不重放、未知回执、工程重开与交付／技能保全均已检查。[证据](docs/evidence/protocol-fault-first-use-20261007.json)。固定安装副本与Art领域包升级仍为独立门禁。

固定插件 0.1.0-dev.13／技能源 0.1.0-dev.12 已通过安装后的返工门禁：隔离 Codex 发现全部58项技能零加载错误，本领域安装技能从空运行时直接执行文档创建／返工计划、保存重开与非目标保全。全部58项安装摘要不变，当前固定发行CI通过。[固定返工证据](docs/evidence/codex-complete-command-revision-first-use-20261007.json)。全量命令／GUI／模型验收保持开放。

本领域 12 个技能逐个单独复制、从各自空运行时公开安装后，配套返工计划全部通过（62.759 秒，零跳过）。[返工证据](docs/evidence/complete-command-revision-first-use-20261007.json)。更新快照的真实固定宿主安装另设门禁。

完整命令入口补充了配套的创建／返工 JSON 示例、重新打开后的显式选择前置条件，以及原生保存重开、非目标对象与像素检查。每个独立技能均包含两个可执行计划。[调用指南](skills/photocraft-use/references/command-usage.md#7-可执行局部返工--executable-targeted-revision)。全量逐命令及 GUI 验收保持开放。

先前固定 Codex 快照首用通过：五插件／58 技能发现、58 项安装技能分别空运行时公开安装、四领域完整命令代表样例、Art HD 返工／恢复／移动包、安装摘要保全与固定发行 CI。[证据](docs/evidence/codex-complete-command-first-use-20261007.json)。这是有范围的原生验收；通用 Skills CLI 安装和全命令／GUI 验收仍开放。

## 完整原生命令入口

全部 12 项独立技能分别从空运行时使用公开锁定 CLI 附件安装，随后完成创建、保存重开、领域参数及渲染检查（74.187 秒，零跳过）。[逐技能冷首用证据](docs/evidence/complete-commands-cold-first-use-20261007.json)。本轮覆盖每项技能的完整命令代表样例；全命令／GUI 和实际宿主安装另行验收。

已发布开发快照：skills dev.11 / plugin dev.12；固定宿主首用代表门禁通过。

748 条命令现在均有逐项参数说明、技能归属与同会话调用入口。运行 `commands.py list / describe / check / run`；原生状态按实时 enabled 校验。旧工作流的 32 项交付合同保留。GUI 命令需显式 bridge，命令目录覆盖不代表全量验收。

[架构与操作指南](docs/PhotoCraft-Complete-Commands-Architecture.zh_CN.md) · [逐项参考](skills/photocraft-use/references/command-reference.md) · [可运行示例](skills/photocraft-use/examples/commands-advanced.json)

当前正在实现，尚未完成插件发布验收。

`photocraft-use` 自带 Python 3.11+ 安装器，固定维护版 macOS arm64 CLI 制品（上游来源与维护补丁分别记录），校验压缩包和二进制，保留许可证，原子安装新版本，复用完整的已有版本。技能目录可独立复制，不依赖兄弟技能或插件私有路径。

运行测试：`python3 -m unittest discover -s tests -v`。完整创作流程和宿主验收仍待完成。

规范和任务：[PhotoCraft 插件 OpenSpec](https://github.com/full-aigc-plugins/photocraft-plugin/tree/main/openspec/changes/establish-v1-plugin)。

[English](README.md)

独立技能现已提供受限目录内的原生工作流助手，覆盖像素素材、可编辑文字、蒙版、原生/PSD 导出和独立尺寸变体。真实测试验证了保护区域，以及合成样例的 PSD 往返像素一致性。插件 Harness 与宿主验收仍待完成。

开发版本 `0.1.0-dev.1` 修复并行首次安装/复用时的安装锁竞争：等待最多 120 秒，再核验复用；超时不覆盖安装或重放编辑任务。

开发版本 dev.2 的原生交付包含摘要绑定的 exchange-loss.json，区分格式损失、结构观察与未验证字体/效果保真；导出派生物不替代原生工程。

## CLI 与场景技能体系

[PhotoCraft Skill Suite Architecture](docs/PhotoCraft-Skill-Suite-Architecture.zh_CN.md)

| 技能 | 用途 |
| :--- | :--- |
| `photocraft-use` | 组合多个本工具能力并保留可编辑原生交付 |
| `photocraft-harness` | 全部领域技能共用的内置执行 harness |
| `photocraft-cli` | 查询实际命令参数和能力，调用公开 CLI、MCP 与诊断 |
| `photocraft-cli-setup` | 首次安装、摘要校验、版本检查与缺失运行时排障 |
| `photocraft-cli-project` | 创建、打开和保存 pcraft，检查尺寸、深度和色彩模式 |
| `photocraft-cli-layers` | 组织产品、背景、文本与图层组，调整混合和层级 |
| `photocraft-cli-selection` | 创建选区、反选、羽化和局部选择 |
| `photocraft-cli-masks` | 建立图层蒙版、矢量蒙版与剪贴合成 |
| `photocraft-cli-adjustments` | 使用调整图层或指定局部颜色调整 |
| `photocraft-cli-retouch` | 对已授权图像做修复、克隆、画笔和局部修饰 |
| `photocraft-cli-text` | 创建和修改文字图层、字体、段落和布局 |
| `photocraft-cli-resize` | 调整画布和图像尺寸，制作海报封面变体 |
| `photocraft-cli-export` | 从原生图层工程输出 PSD、PNG 或其他交换文件 |

`npx skills add full-aigc-skills/photocraft-skills --skill <skill-name>`

执行资源只在 `photocraft-harness` 保存一份；领域技能是经其路由执行、仍可独立安装的薄文档技能。命令使用 `SKILL_DIR`（领域知识）与 `HARNESS_DIR`（共享执行），值为宿主实际加载的对应 `SKILL.md` 所在绝对目录。支持用户级、项目级 `.agents/skills` 及插件内部或缓存目录；CLI 运行时另外安装到用户数据目录。每个技能单独复制到三种含空格的布局后，文档中的脚本入口均可运行 `--help`。[路径验证](docs/evidence/installed-skill-paths.json)。既有宿主缓存需更新后才会收到修正文档。

dev.5 补齐局部调整的选区/蒙版前置、修图的目标图层选择及画笔/克隆/修复数值范围。九类场景均只复制当前技能并冷安装，完成真实原生编辑、结构和像素核验；完整回归 36 项、零跳过。[证据](docs/evidence/task-skill-first-use.json)。此证据不覆盖全部 748 命令、复杂纹理修复质量或 GUI/模型派发。

固定插件 dev.6／技能 dev.5 的实际安装单文字技能中文海报冷启动与标题修订通过（1 项，5.927 秒）。源文件和保护区域不变，PSD 保留文字且解码像素与 PNG 一致；未知图层和缺失字体被拒绝。人工接受仍为 NOT_RUN。[架构](docs/PhotoCraft-Chinese-Text-Architecture.zh_CN.md)、[证据](docs/evidence/chinese-text-first-use.json)。

源候选 dev.6 为源工程局部修改增加 protectedRegions。真实失败测试复现旧流程把保护区改动发布为成功；修复后发布前拒绝并保留源文件。全量 44 项通过、0 跳过，系统 Python 单技能在线验收通过；固定插件验收尚待完成。[架构](docs/PhotoCraft-Protected-Region-Architecture.zh_CN.md)、[证据](docs/evidence/protected-regions-first-use.json)。

固定 PhotoCraft 插件 dev.7／技能 dev.6 与 ArtCraft 插件 dev.30／技能 dev.26 的实际安装原生保护／交接复验通过；五插件全部 58 个技能摘要不变。只完成对应保护任务，整体实现和创作接受仍未完成。[证据](docs/evidence/codex-release30-protected-native-20261006.json)。

源码候选：PhotoCraft 公开工作流已接通笔刷、仿制图章和修复笔刷，并支持显式保护区域。单技能全新在线原生安装测试通过；固定发布、插件快照更新和安装后复验尚待完成。参见[有界源码证据](docs/evidence/retouch-workflow-first-use.json)。

固定 PhotoCraft 插件 dev.8／技能源 dev.7 与 ArtCraft 插件 dev.31／技能源 dev.27 通过安装后的原生修图和交接测试（13.260 秒／23.264 秒）。58 个安装后技能摘要全部保持不变。仅完成有界修图任务；完整目标仍未完成。[证据](docs/evidence/codex-release31-retouch-native-20261006.json)。

尺寸变体增量 / Layout variants: source-bound crop, padding and resampling records, editable role identities, and final-canvas safe-area gates. See `docs/PhotoCraft-Layout-Variant-Architecture.md` and `docs/PhotoCraft-Layout-Variant-Architecture.zh_CN.md`. Native runtime remains 0.2.0; skills development version is 0.1.0-dev.8.

固定已安装插件 dev.9／技能源 dev.8 的补充首次使用验收验证分层蒙版海报、改字与封面，并用 Pillow 独立核对三份不透明 PSD 合成图与 PNG 全部 RGB 像素；这与原生图层检查分开，不代表 Photoshop 实际编辑验收。[验收记录](docs/PhotoCraft-Independent-PSD-Acceptance.zh_CN.md)。

纯图片工作流字体前置条件：[架构](docs/PhotoCraft-Font-Preconditions-Architecture.zh_CN.md)。技能源 dev.9 候选通过公开冷启动原生创建／修订与独立 PNG／PSD 检查；固定插件实际安装复验仍待完成。

固定插件 dev.10／技能源 dev.9 通过实际 Codex 0.153.4 安装及单技能纯图片冷启动原生验收（5.601 秒）；58 个已发现安装技能摘要全部不变。升级后的 ArtCraft 固定混合验收单独执行。[证据](docs/evidence/codex-photo10-fontless-first-use-20261006.json)。

固定已安装矩阵 Film9／Effect8／Photo10／Vector11／Art61 通过登记 PNG／JPEG 的 Vector→Photo 替换复用（1 项）、四领域原生首用／恢复／打包（3 项），以及更新的 Photo／Art 全部 22 技能独立空缓存 CLI 检查（190.051 秒）；58 个安装技能摘要保持不变。SVG 混合输入、动态透明序列与完整创作验收仍开放。[证据](docs/evidence/codex-release61-vector-photo-first-use-20261006.json)。

技能源 `0.1.0-dev.10` 固定维护版 CLI `0.2.0-craft.1`，登记智能对象放置、替换与重新链接收集保持嵌入式可编辑内容、变换和蒙版。单技能公开下载冷首用通过；实际固定插件安装及 Art 混合验收待执行。[证据](docs/evidence/smart-public-source-first-use-20261006.json)。

固定 Photo 插件 dev.11／技能源 dev.10／维护版 CLI 0.2.0-craft.1 已通过安装副本单技能智能对象放置／替换／重新链接收集与移动修订（4.633 秒）、PSD 独立解码及纯图片回归两项、十二项独立冷启动（51.647 秒）、全部 58 安装摘要、公开附件及四项标签 CI。默认维护版安装与旧官方 0.2.0 并存，旧二进制不变。[版本证据](docs/evidence/codex-photocraft11-smart-first-use-20261006.json)。Art 混合升级已按下述版本验收；完整首版仍开放。

2026-10-06 固定智能对象混合验收：Art 插件 dev.70／技能源 dev.47／运行时 dev.68 与 Photo 插件 dev.11／技能源 dev.10／维护版 CLI 0.2.0-craft.1，通过安装后原生测试一项（64.957 秒）、十项 Art 独立冷启动、58 安装摘要保全、五固定包重建及四项对应提交 CI。Logo 替换保留海报智能对象变换、蒙版及非目标图层；受影响 Logo／海报／片头／影片更新，独立任务复用，成片十二帧独立解码、坏帧恢复及五子工程移动验包通过。[证据](docs/evidence/codex-artcraft70-smart-mixed-first-use-20261006.json)。完整首版、通用 Skills CLI、GUI／模型调度、持久外部链接及外部 PSD 保真仍开放。

公开工作流回复检查已同步领域技能源候选，并通过有界原生／Art 协议验证。新的固定领域和 Art 分发包仍待发行与实际安装验收。[候选架构](docs/PhotoCraft-Complete-Commands-Architecture.zh_CN.md) · [证据](docs/evidence/public-workflow-session-candidate-20261007.json)。

失败暂存候选：公开工作流保留原生暂存原路径、依赖摘要、最后提交请求与已完成回执，禁止重放；固定发行与安装副本验收仍开放。[架构](docs/PhotoCraft-Failed-Stage-Architecture.zh_CN.md)。

固定领域失败暂存首用门禁已通过：Film插件18／源16，其他领域插件17／源15；五插件58技能发现零错误，全部58项独立空运行时CLI冷启动通过（417.646秒），实际安装副本24个真实保存后故障直接重开产品保留的原工程及依赖，四个健康创作／返工通过。全部安装摘要和16项固定插件CI保持通过；源仓未提供CI运行，仅有本地回归。只关闭领域OpenSpec3.12；Art77内置旧领域源，4.9升级和完整V1仍开放。 [Evidence](docs/evidence/codex-failed-stage-first-use-20261007.json).

固定安装场景矩阵通过37个原生场景及6个合同检查，零跳过。Photo测试已从安装后的技能锁读取维护版原生版本，CLI与安装技能未修改。 [Evidence](docs/evidence/codex-failed-stage-first-use-20261007.json).


完整命令内层JSON修复候选：非有限值、溢出和重复键在绑定返回值前记录unknown，真实保存后九类故障与原工程重开通过。这是候选技能源证据，固定发布与实际安装复验尚未完成；逐命令／GUI门禁仍开放。

命令计划 JSON 源候选：重复键在安装和创建输出前被拒绝，全部 13 个领域技能的独立副本拒绝测试与有效计划校验通过，3 项专项测试通过。固定插件发布和安装后复验仍为 NOT_RUN。[证据](docs/evidence/command-plan-json-candidate-20261007.json)。

严格计划解析的固定安装复验通过：64 个 CLI 探测、54 个独立安装领域技能的 324 次重复键拒绝、54 次有效计划结构检查，以及四领域空缓存原生保存／重开／渲染实例通过；执行后全部 64 个安装技能摘要不变。仅关闭本次修复的发布门禁；通用 Skills CLI、Art 领域包升级、全部命令上下文和完整首版仍开放。[证据](docs/evidence/command-plan-json-fixed-first-use-20261007.json)。

四域共六个场景目录示例已修正；本包运行时身份与每个随附运行时锁一致。原生CLI制品保持原摘要。

新场景自身目录已通过固定安装复验；64项宿主身份匹配。完整V1仍开放。 [Evidence / 证据](https://github.com/full-aigc-plugins/photocraft-plugin/blob/main/docs/evidence/craft-scenario-paths-fixed-first-use-20261008.json).

固定 PhotoCraft 插件 dev.35／技能源 dev.33 通过 64 项安装身份与发现，以及 13 项独立 Photo 公开空缓存原生保存／重开／局部返工／错误保护及 CLI 命令参数查询。其余 51 项冷安装记录仅复用摘要一致的历史运行。完整首版仍开放。[固定持久选区证据](docs/evidence/photocraft-saved-selection-fixed-first-use-20261008.json)。

独立安装依赖边界：当前摘要一致的冷安装记录与 128 项新固定副本安装器／CLI 失败检查验收四领域 SK-002。Art 与通用 Skills CLI 安装继续开放。[设计与证据](docs/Craft-Independent-Setup-Boundary-Architecture.zh_CN.md)。

当前固定协议引用发行矩阵（Film／Effect dev.37、Photo dev.36、Vector dev.34、Art dev.107）已通过隔离 Codex 安装／发现 64 项技能、16 项实际安装所有者文件摘要核对，以及五个全新领域缓存下的 64 项独立公开 CLI 探测。原生场景证据仅对字节一致的技能复用，完整首版仍开放。[固定发行证据](docs/evidence/craft-protocol-authority-fixed-first-use-20261008.json)。

[只读交付校验](docs/PhotoCraft-Delivery-Integrity-Architecture.zh_CN.md) 在源返工前核对清单全部文件，同名替换使此前完整性结果失效；固定插件38验收另行记录。

未发行的逐条确认候选：维护版原生 CLI 增加显式确认边界，回复无效时停止后续命令并保留原受信本地会话。公开 `cli.py` 与运行时 `0.2.0-craft.1` 保持不变，固定安装、batch／droplet 与流式验收仍开放。[候选设计与复验](docs/PhotoCraft-Supervised-Run-Candidate.zh_CN.md)。

未发行的 batch 候选现已绑定原生输入／动作清单，并逐条确认每个文件的操作，健康批处理保留原 stdout。公开运行时接入与固定安装验收仍开放。[批处理候选](docs/PhotoCraft-Supervised-Batch-Candidate.zh_CN.md)。

检查点恢复候选：已实现摘要绑定的保存工程副本及显式Harness恢复修订；完整恢复验收保持开放。[合同](docs/PhotoCraft-Checkpoint-Recovery.zh_CN.md)。

## 场景技能开发候选

已增加 6 个领域场景技能及 1 个内嵌编辑器入口。详见 [场景目录](docs/scene-skills.md)。本地未发布候选，不代表全部场景的创作质量已验收。

## 场景操作手册

新增 `photocraft-scenario-playbooks`，包含 50 条具有实际命令、参数和结果检查的原创场景，覆盖修复、影调、人像、商品、版式和交付。入口见 [场景技能](skills/photocraft-scenario-playbooks/SKILL.md)。命令存在性已依据官方 Windows CLI 0.9.0 目录核对，完整场景效果仍需逐项运行与看图验收。

## main导出预设工作流 / main export presets

新增[预设到实际JPEG交付](skills/photocraft-scenario-playbooks/references/main-export-presets.md)：真实Codex宿主同会话执行四个预设方法，映射到320×240 JPEG并核对母版不变。仅适用于支持对应方法的main候选；持久化和中文字体分别验收。

The main-candidate guide maps named JPEG settings to the actual export command. Native Codex host calls, same-session editing and JPEG dimensions were checked; persistent reload and Chinese UI fonts have separate acceptance states.


## 老照片修复分阶段操作候选 / Staged restoration candidate

完善[老照片修复技能](skills/photocraft-restore-old-photo/SKILL.md)：独立包含具体CLI/MCP方法与参数、局部修补检查点、可选全局调色和原层核验；复用既有old-photo-conservative流程，不增加场景计数。合成损伤检查与真实照片质量、MCP业务及同画面同步分别记录，冻结基础技能版本不变。

批量图片交付技能新增联系表流程：通过真实PhotoCraft CLI保留嵌入图片层与可编辑文件名标签，按比例放置并分页。macOS合成输入已实测；Windows原生CLI及Codex同画面合成样例验收通过；真实照片和其他宿主仍待验收，不计入新增已验收场景数。
