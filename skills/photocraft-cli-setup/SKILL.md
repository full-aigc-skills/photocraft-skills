---
name: photocraft-cli-setup
description: 当需要首次安装、摘要校验、版本检查与缺失运行时排障时使用 PhotoCraft。配套执行技能提供首次安装和公开 CLI 入口。适合核对平台架构、Python 版本和本地制品位置，尤其要避免绕过摘要错误继续执行。
license: Apache-2.0
---

# PhotoCraft CLI 安装诊断

## 快速开始

- “检查修图命令能否在这台 Mac 按固定版本运行，先别下载。”
- “只检查修图工具诊断所需的平台架构、Python 版本和本地制品位置，先给我缺项清单。”
- “帮我复核修图工具诊断，重点排查是否绕过摘要错误继续执行，按证据逐项说明。”

## 能力边界说明

修图人员什么时候用本技能？需要修图工具诊断时，个人直接说目标。团队可补充偏好（是否仅离线核验）、保留项和复核人代号。

- **擅长**　检查平台架构、制定修图工具诊断步骤、复核本地制品位置。
- **需补材料**　平台架构不明时给样本或说明；Python 版本有歧义时给范围；本地制品位置未定时先给方案。
- **不适用**　猜测人物身份或重建缺失的真实细节，请请素材提供方给出授权参考图。不绕过版本校验，改查来源；不替换未知旧目录，改用独立目录。

**禁止行为与隐私**　最小权限。面部、定位信息和原图文件名用代号替换。不上传日志原文，去掉本机绝对路径、凭据和私有文件名。禁止猜测数据或编造成功。

## 工作流

### Step 1　确认意图
核对宿主加载路径和锁定版本，先给可执行项与待确认项。
### Step 2　检查输入
核对源图、图层标识与像素坐标。信息不足先按只读假设列方案，再问会改变结果的缺项。
### Step 3　安排顺序
多项任务先保全原始层和未选区，再处理影响判断的输入，最后调整偏好。
### Step 4　按下文操作
先只读核实运行位置和状态，获准后仅处理已确定的缺项。
### Step 5　验证结果
只读请求只汇报观测。实际执行后，逐项回读状态，区分工具可用、实际调用和产物验收。说明判断依据，缺证据标待核。

## 具体操作

本技能负责首次安装、摘要校验、版本检查与缺失运行时排障。与同包技能按名称交接，单独安装可查阅本技能，执行时还需要 `photocraft-harness`，按名称加载，不读取兄弟目录。调用固定维护版 photocraft-cli，保留原生编辑工程。

## 输入与交付

输入为用户已确认的任务、素材、工程或对象、输出目录与修改范围；需要现有工程时先核对摘要。返回实际 CLI 结果、保存后的原生工程、需要的派生输出与核验记录。安装成功、命令目录存在与创作任务完成分别报告。

## 首次使用与公共入口

执行实现收敛在内置的 **photocraft-harness** 技能（随插件捆绑安装；单独安装用 `npx skills add full-aigc-skills/photocraft-skills --skill photocraft-harness`）。将 `HARNESS_DIR` 设置为该技能实际加载目录（绝对路径）；本技能的 `SKILL_DIR` 只用于读取自身的 `examples/` 与 `references/`。

定位当前 SKILL.md 的真实目录。当前支持 macOS arm64、Python 3.11+；固定 CLI 安装到用户数据目录。已有任务授权覆盖必要依赖时通过实际加载的 Harness 执行安装器，不另造批准流程。

将 `SKILL_DIR` 设置为宿主实际加载的本 `SKILL.md` 所在目录（绝对路径）。用户级安装可能位于 `~/.agents/skills/photocraft-cli-setup`，项目级可能位于 `.agents/skills/photocraft-cli-setup`，插件可能位于其 `skills/photocraft-cli-setup` 或宿主缓存目录；以实际加载路径为准，不按当前工作目录猜测，也不搜索后随意选择重复版本。技能目录与 CLI 的用户数据安装目录是两个独立位置。

```bash
: "${SKILL_DIR:?请先设置为本 SKILL.md 的实际所在目录}"
: "${HARNESS_DIR:?请先定位已加载的 photocraft-harness 目录}"
python3 -I -B "$HARNESS_DIR/scripts/bootstrap.py"
python3 -I -B "$HARNESS_DIR/scripts/cli.py" -- --version
python3 -I -B "$HARNESS_DIR/scripts/cli.py" -- commands --json
```

CLI argv 在 `--` 后，原生子命令必须放首位。安装参数放分隔符前；`--runtime-home` 可隔离缓存。锁定制品摘要失败、损坏安装或不支持平台时停止；不改 PATH、不执行浮动升级。原生帮助入口是 `help`；launcher 自身 `--help` 只说明启动参数。

## 场景操作

先读取系统/架构、Python 版本及用户已有授权；运行本技能 bootstrap.py。核对 JSON 回执中的可执行路径、摘要与版本；不依赖 shell PATH。重复调用复用固定安装，失败停止并记录具体错误。

从 `commands --json --filter <关键词>` 读取 params；`run <工程> --cmd <id> --params <JSON> ... --out <新工程.pcraft>`，每个 --params 属于前一个 --cmd；serve/MCP 可保持单会话。

不修改 PATH、不使用 sudo；版本损坏保留并报错，不自动升级。

原生组合与源工程修订使用内置 **photocraft-harness** 技能的 `scripts/workflow.py`；读取 [工作流合同](references/workflow.md)，模板在本技能 examples 内。只修改授权对象，原生工程和依赖素材保留，派生格式损失读取 [交换报告](references/exchange-loss.md)。

## 核验与恢复

命令非零退出不算完成；需要查看真实保存工程、导出、尺寸及媒体解码。超时结果标 unknown，先检查原任务/工程，不能自动重放编辑。现有原生工作流支持另存修订；对应项目摘要不符时拒绝覆盖。

## 按需参考与交接

- [实际命令证据](references/commands.json)：固定版本观察，仅作为路由与参数参考；实时结果优先，禁用项不执行。
- [工作流合同](references/workflow.md)：组合操作、原生保存、依赖收集与修订。
- 安装/诊断需要时交给 **photocraft-cli-setup**，完整任务路由交给 **photocraft-use**；缺少技能时使用 `npx skills add full-aigc-skills/photocraft-skills --skill <skill-name>`。不通过相邻文件路径加载其他技能。

本技能不提供虚构的登录接口；本地 headless 不要求云账户。PhotoCraft bridge 的 control-token 是本地应用访问控制，与云登录不同。完整 GUI、跨编辑器保真与创作质量按实际证据陈述。

## 完整原生命令使用

当前技能自带完整目录的参数说明与同会话入口，不受创作模板白名单限制。读取 [完整使用指南](references/command-usage.md)，按需查询 [命令参考](references/command-reference.md)；每条指令有技能路由、前置观察及验收状态。

```bash
python3 -I -B "$HARNESS_DIR/scripts/commands.py" list --filter QUERY
python3 -I -B "$HARNESS_DIR/scripts/commands.py" describe COMMAND_ID
python3 -I -B "$HARNESS_DIR/scripts/commands.py" run "$SKILL_DIR/examples/commands-advanced.json" --output /absolute/new-command-result
```

新入口执行前检查真实注册表与当前可执行状态，保留返回值引用和逐步回执；语义错误或超时不冒充成功。目录覆盖与直接原生使用不等于所有指令、GUI、交付或 Art 编排已验收。

完整工作流命令网关见 [使用说明](references/native-workflow.md)。固定 CLI 的版本与制品摘要以内置 **photocraft-harness** 技能的 `scripts/runtime.lock.json` 为准；技能包版本以对应发布标签为准。独立安装复验与全量逐命令验收分别记录，不以发布替代验收。

可编辑局部调整与源返工见 [蒙版调整使用说明](references/adjustment-mask.md)；成对计划在本技能 examples 中，源候选与固定安装证据分开。

GUI任务可先使用本技能中的 [固定桌面安装](references/desktop-install.md)；安装、启动与实际GUI编辑分别核验。

业务任务从 [场景操作手册](references/business-scenes.md) 开始，按输入检查、模板适配、原生交付、局部返工和结果核验执行。

安装失败时读取 [首次使用诊断](references/first-use-failures.md)，按回执定位当前技能自身的 setup 入口；安装失败与原生调用失败分别处理。

产品局部滤镜、背景虚化与输出锐化任务，读取 [滤镜场景](references/filter-scene.md)，区分可编辑滤镜与烘焙像素，并核验选区、图层和非目标内容。

## 同目标执行保护

调用公开工作流前阅读本技能的 [执行登记与中断处理](references/output-execution.md)。竞争或未知状态不得删除登记、自动重放或换目标绕过核对。

交付、移动包或源工程返工前，按 [交付完整性](references/delivery-integrity.md) 校验清单全部文件与交换身份；只读检查无需安装运行时。

## 场景契约与路由

按 [场景合同](references/scenario-contract.md) 核对输入、目标与保护范围、恢复和验收。完整任务按名称选择最短技能链；已知结果不明时先核对原任务，不重放。显式意图可用内置 **photocraft-harness** 技能的 `scripts/route.py INTENT` 查询入口；这是合同查询，不证明宿主模型派发已通过。

PSD 交付需要明确必要特性；已观察丢失／降级及必要项未知会阻止成功。用户明确接受时按同一源版本和实际观察摘要记录，不自动接受；见本技能[PSD 交换与接受门禁](references/exchange-loss.md#psd-必要功能门禁--required-psd-features)。

平面导出需要明确颜色／ICC／透明要求或保留外部生成素材来源时，读取本技能 [平面导出与来源合同](references/flat-export.md)。

运行时／后端身份与能力漂移问题，读取本技能 [能力快照与拒绝合同](references/capabilities.md)。

## 连续任务与实例复用

同一用户任务连续检查、编辑、保存、重开和返工时，使用本技能 [任务级会话](references/task-session.md) 与内置 **photocraft-harness** 技能的 `scripts/task_session.py`，保持同一前台进程及输入句柄。失败／unknown 后先核对原回执和工程，不启动替代实例重放。

## Gotchas（常见误区）

1. **范围不清**　先答“暂按只读处理，缺少平台架构，请给脱敏样本或可访问位置”。不要只贴报错。
2. **绕过摘要错误继续执行**　停止安装并保留原件，按锁文件核实制品来源。
3. **在缩略图里判断细小瑕疵**　按原倍率比对目标边缘和保护区像素。
4. **中途断开**　保留现场，先核对安装目录、版本与回执，无法定位时标记未知。
5. **只看成功提示**　先核实本地制品位置，再给环境、已核操作和未决步骤。

## FAQ

**哪些信息必须先定？** 先确认平台架构、Python 版本和本地制品位置。只要建议时可用虚构例子。
**能改默认值吗？** 可以指定是否仅离线核验，和原要求冲突时先并列差异。
**最容易错在哪？** 绕过摘要错误继续执行。停止安装并保留原件，按锁文件核实制品来源。
**如何独立检查？** 按原倍率比对目标边缘和保护区像素。
**超时能再来一次吗？** 保留现场，先核对安装目录、版本与回执，无法定位时标记未知。
**团队交接看什么？** 交付环境、已核操作和未决步骤。本例逐项核对是否满足“当前安装路径、版本和摘要可核，诊断未升级软件”。

遇到误用读[反例与修正](references/anti-patterns.md)，遇到缺项、冲突或交接读[进阶问答](references/faq-deep.md)。
