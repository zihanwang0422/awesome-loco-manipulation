# 每周候选和正式清单

[全部文献](https://zihanwang0422.github.io/awesome-loco-manipulation/) · [每周 Paper](WEEKLY.md) · [每周开源项目](PROJECTS.md)

每周论文和开源项目展示截至昨天的七个完整自然日（北京时间），依据事件日期筛选，源记录按运行日归档。正式清单以原论文表格为准。每日抓到的候选不会自动入库。论文卡片右上角的收藏按钮旁显示分类编号和名称，编号与左侧研究方向一致。

## 统一日报

ChatGPT 云端的「机器人论文、开源项目与收藏日报」与 GitHub 的 Robotics daily 均设在北京时间每天 09:00。主报覆盖昨天 00:00（含）到今天 00:00（不含）。例如 12 月 27 日的日报报道 12 月 26 日，周报覆盖 12 月 20 日至 26 日。每天补查前七天，每周一在本次任务内回查 30 天的论文，补漏按原日期列出。检索失败或分页不全要标注缺口。

1. 日报使用仓库所有者身份在 main 单独更新 `automation/request.json`，传入 mode 为 daily、run 为北京运行日、target 为前一天。只有日期校验通过才执行 [Robotics daily](https://github.com/zihanwang0422/awesome-loco-manipulation/actions/workflows/daily.yml)。GitHub Actions 还会独立定时触发同一工作流。两种触发串行执行，当天已有成功发布的正式日报则跳过重复同步。预览和失败记录不阻止补跑。
2. 云端并行检查公开仓库和已收藏论文，再核对公告、补查链接、翻译每周摘要、生成 Markdown 和发布 Pages。一个来源失败时继续处理可用数据，失败项在运行日志中核查。清理收藏另需导入、发布成功且两边收录一致。
3. 同一份聊天日报分 Humanoid、RUA / Manipulation、Dex Hand 三部分。写入的候选、用户主动收藏和改分类仍可触发增量发布。构建依次排队，网页展示上次发布的数据范围。
4. 如果聊天日报未启动，GitHub 仍会执行仓库扫描、收藏同步和站点发布。可在当天手动运行 Robotics daily 补跑。默认 preview 只在临时目录核验，链接抽查五篇，不提交、发布或清理。正式补跑需取消 preview。聊天报告和候选文件由云端日报生成，缺失时重跑该日报。RobotLearning_Notes 保持手动同步。

## 每周开源项目

[全部仓库](https://zihanwang0422.github.io/awesome-loco-manipulation/?view=projects) · [RUA / Manipulation](https://zihanwang0422.github.io/awesome-loco-manipulation/?view=projects&topic=RUA%20%2F%20Manipulation) · [Dex Hand](https://zihanwang0422.github.io/awesome-loco-manipulation/?view=projects&topic=Dex%20Hand) · [Humanoid](https://zihanwang0422.github.io/awesome-loco-manipulation/?view=projects&topic=Humanoid)

切到「每周开源项目」时，左侧显示项目分类。RUA 和 Manipulation 在网页中合并展示，原始记录和论文分类保持不变。左侧数量随所选日期和搜索词更新。默认按 Star 数排序，也可切换到「最新创建」。点击仓库名打开 GitHub。

统一日报通过 GitHub API 查询前一日 00:00 至当日 00:00 之前首次创建的公开仓库，补查前六日新建的仓库。仅使用 GitHub 的 created 查询和 createdAt 字段，按北京时间归日。论文检索范围不变。

- 旧仓库的推送、提交、版本、权重、改名和转公开均不收录。排除 Fork、镜像、占位仓库、论文索引、纯文档和纯展示主页。项目需有实际代码、模型、数据或硬件设计。
- 每个项目只显示一次，按 Star 数降序，同星按创建时间倒序，保留零星项目。今天新建的仓库将在明天的日报中展示。
- 每个项目用一到两句简体中文说明用途、适用平台和任务。依据仓库简介、README 和源码核实，不引用提交日志。日报的项目介绍优先于自动扫描结果。用途不明的留待核实。

## 项目主页和代码

统一日报逐篇查找主页和代码。同一次运行优先补查昨天的论文和新到候选，分批轮查历史缺项，也可手动运行 Paper library。脚本从论文元数据、alphaXiv、Hugging Face、作者项目页及 GitHub 仓库和 README 中核对链接。只填写空缺的项目页或 GitHub 链接，同一编号在不同视图中共享。无法确认的留空，后续重新检查。人工已有链接、论文分类和收藏状态保持不变。

## 收藏入库

在每周 Paper 或月度候选中，点「收藏」写入推荐分类，点旁边的分类名可以先选其他分类。已收藏的论文在所有视图中显示实际归档分类，悬停可查看完整路径。点「已收藏」可修改分类。多分类论文会列出所有分类，直接点要替换的分类名即可选中它，其余分类保持原样。

网页按 Whole-Body Control、Motion Synthesis、Dexterous Hand、Manipulation、Locomotion、Supporting Methods 的顺序连续编号。Mobile Manipulation 和 Legged Loco-Manipulation 归入 Locomotion 下的两个二级分类，存储编号仍分别为 4 和 5。日报、Markdown 表格和工作流沿用下方的固定主题编号。网页会自动转换编号。

网页先在当前浏览器保存修改，并立即更新各视图、左侧分类计数和「仅看未收录」结果。无需打开 GitHub 或等待网页发布。已展开的摘要在原列表中保留，已收藏论文不会随候选过期而清空。

仓库所有者的电脑运行 `scripts/web_sync.py`，仅监听 `127.0.0.1:18771`。浏览器将每次修改的唯一标识、论文标识和分类编号交给本机。服务在 SQLite 中按顺序记录操作，用隔离副本核验并在后台合并写回正式表格和选择记录。写回触发网页发布。网页不接触 Git 凭据。离线时服务保留队列并重试。其他设备没有本机服务时，修改只保存在当前浏览器，页面提供「重试同步」。清除浏览器数据会移除未送出的更改。

## 论文筛选

顶部的「每周」显示截至昨天的七个完整自然日，「每月」显示截至昨天所在月份的候选。原 2026 年 12 月归档链接继续有效。「仅看未收录」与「有代码」可以同时启用。论文方向通过左侧研究方向筛选，每周开源项目保留独立方向与日期筛选。

## alphaXiv 收藏

收藏同步是统一任务的一步。alphaXiv 的收藏列表提供论文发表日期，未提供可靠的收藏时间，因此检查执行时可见的全部未入库记录，也包括刚收藏的旧论文。GitHub Actions 用 ALPHAXIV_API_KEY 读取收藏，按公开论文编号和规范化标题去重，经题名和摘要核对后按原表入库。普通日报不触发入库，取消收藏不删除已归档论文。收藏和项目扫描结束后，工作流统一构建网页。只提交四张正式文献表，不导出收藏夹名称、私人上传、笔记或账号信息。

发布成功后，清理步骤读取 main 的正式表和线上索引。仅对两边都已存在同一公开编号的论文取消收藏。此操作也影响分享文件夹，保留文件夹本身。私人上传、个人发表列表、未入库的候选和被排除的综述不清理。每个收藏夹接口一次最多返回 50 条，清理后重新读取。窗口之外的新论文可能要到下次任务才入库。核实失败、无公开摘要或分类不明确的记录留待重试或补查。时区为 Asia/Shanghai，云端调度可能延迟。

## 日报数据

论文和开源项目均排除以汽车自动驾驶或空中机器人为主的工作，包括无人机、飞行控制和空中操作。跨平台工作若对地面机器人、机械臂、灵巧手或人形机器人有独立贡献，可保留并归入对应方向。日报、历史补录与收藏同步使用同一范围。

仅收录原创研究、数据集、基准和实际开源项目。核对摘要，排除文献回顾、调研问卷、教程和资源汇编，即使题名未标明类型也应跳过。

每次运行更新下列两类文件，共四份，YYYY-MM-DD 为北京时间运行日，feed 为 dex 或 humanoid。重跑合并已有记录。各文件均为 JSON 数组，无已核实条目用空数组。只提交公开元数据，不得加入私人笔记、访问密钥或聊天内容。

- `daily/<feed>/YYYY-MM-DD.json` 保存已核实论文，每条含 title、paper、github 和 projects 两个 HTTPS 链接数组、section 字符串、month 原始年月 YYYY-MM、date 事件日期 YYYY-MM-DD、topic 方向、kind 类型。kind 使用 New、Cross、Replacement、Publication 之一。arXiv 链接优先使用 https://www.alphaxiv.org/abs/ 加无版本 ID。缺失链接保留空数组。只在原文核实后收录。参考 [论文数据](daily/humanoid/2026-12-26.json)。
- `projects/<feed>/YYYY-MM-DD.json` 只写已核实的新仓库，文件名为运行日。每条包含 repo（owner/repo）、createdAt（GitHub 返回的 UTC 时间，格式 YYYY-MM-DDTHH:MM:SSZ）、date（北京时间创建日）、stars（非负整数）、topic（方向）、summary（中文用途介绍）。`projects/scan/` 由扫描器按创建日归档，另含 node（GitHub 仓库 ID）。
- topic 可用 RUA、Manipulation、Dex Hand、Humanoid。人形范围包括全身控制、双足运动、导航、感知、硬件和仿真等原日报方向。

工作流按公告的原始日期保存 arXiv cs.RO 批次。当 /new 已换日时，先读取目标日期的完整存档，缺失时用 /recent 补查新稿和交叉，提示另查修订。其他日期的批次仅按原日暂存，不能当作昨天的论文。batches 是检索用的候选清单，不能代替独立检索。云端 MCP 使用仓库 Secret ALPHAXIV_API_KEY。Check cloud connections 可手动验证连接。

运行 `python3 scripts/test_library.py` 测试，`python3 scripts/library.py` 生成周报和 dist 网页。禁止让日报调用 save.py 或修改 selected。

## 主题编号

[Manipulation](manipulation.md) 按主要贡献分为八类。1.2、1.3、1.5 是分组，入库时使用下表中的三级编号。

- 1.1 Model 收录基于模型的规划、优化与控制。
- 1.2 Dataset 下按基准、数据集、数据生成和第一视角操作分别使用 1.2.1 至 1.2.4。
- 1.3 Learning-Based 下的强化学习用 1.3.1，模仿学习用 1.3.2。
- 1.4 Policy-Based 收录扩散策略、流匹配策略等。
- 1.5 VLA 下按动作专家、通用机器人基础策略和 VLM 到动作分别使用 1.5.1 至 1.5.3。
- 1.6 WAM 收录世界动作模型和用于操作的世界模型。
- 1.7 Real2Sim 收录从真实场景到仿真的工作。人形机器人 Real2Sim 沿用 6.3.4。
- 1.8 RUA 收录 Robot-Use Agents、智能体操作与 Code as Policy。

[Supporting Methods](README.md#8-supporting-methods) 下的 8.5 收录 Sim2Real 与域随机化，8.6 收录模拟器与机器人动力学。

3.2 视觉运动按原目录归入 6.3，6.2.3 为接触丰富的全身操作。

[Dexterous Hand](dexterous_manipulation.md) 仅保留六个二级标题。按论文的主要贡献选择编号，收藏和日报使用同一套分类。

- 2.1 Sensor Hardware 收录灵巧手本体、手指、驱动机构、传感器和手套等硬件。
- 2.2 TeleOp 收录遥操作与手部动作重定向（Retargeting）。
- 2.3 Dataset 统一收录 Ego 第一视角数据、数据采集与生成、各类数据集和基准。抓取、遥操作或触觉数据集也放在这里。
- 2.4 Grasping 和 2.5 In-Hand Manipulation 分别收录抓取和手内操作，直接使用二级编号，不再按学习方法细分。
- 2.6 Texture 只作分组。触觉感知与控制用 2.6.1 Tactile，可变形物体操作用 2.6.2 Deformable。

| section | 方向 | 主题 |
| --- | --- | --- |
| `1.1` | Manipulation | Model |
| `1.2.1` | Manipulation | Benchmark |
| `1.2.2` | Manipulation | Dataset |
| `1.2.3` | Manipulation | Data Generation |
| `1.2.4` | Manipulation | Ego-Centric Manipulation |
| `1.3.1` | Manipulation | Reinforcement Learning (RL) |
| `1.3.2` | Manipulation | Imitation Learning (IL) |
| `1.4` | Manipulation | Policy-Based |
| `1.5.1` | Manipulation | VLA + Action Expert |
| `1.5.2` | Manipulation | Generalist Robot Foundation Policy |
| `1.5.3` | Manipulation | VLM → Action |
| `1.6` | Manipulation | WAM |
| `1.7` | Manipulation | Real2Sim |
| `1.8` | Manipulation | RUA |
| `2.1` | Dexterous Hand | Sensor Hardware |
| `2.2` | Dexterous Hand | TeleOp |
| `2.3` | Dexterous Hand | Dataset |
| `2.4` | Dexterous Hand | Grasping |
| `2.5` | Dexterous Hand | In-Hand Manipulation |
| `2.6.1` | Dexterous Hand | Tactile |
| `2.6.2` | Dexterous Hand | Deformable |
| `3.1` | Locomotion | Blind Locomotion |
| `3.3` | Locomotion | Navigation Locomotion |
| `3.4` | Locomotion | Generalist Models / World Models Locomotion |
| `3.5` | Locomotion | Cross-Embodied Locomotion |
| `3.6` | Locomotion | Multi-Agent Locomotion |
| `4` | Mobile Manipulation | Mobile Manipulation |
| `5` | Legged Loco-Manipulation | Legged Loco-Manipulation |
| `6.1` | Whole-Body Control | Motion Tracking |
| `6.2.1` | Whole-Body Control | TeleOp |
| `6.2.2` | Whole-Body Control | Retargeting |
| `6.2.3` | Whole-Body Control | C-WBC |
| `6.2.4` | Whole-Body Control | Force-WBC |
| `6.2.5` | Whole-Body Control | VLA（Vision-Language-Action） |
| `6.2.6` | Whole-Body Control | WAM（World Action Models） |
| `6.3.1` | Whole-Body Control | Elevation Map Locomotion |
| `6.3.2` | Whole-Body Control | Depth Locomotion |
| `6.3.3` | Whole-Body Control | Parkour |
| `6.3.4` | Whole-Body Control | Real2Sim |
| `6.4` | Whole-Body Control | Behavior Foundation Models (BFM) |
| `6.5` | Whole-Body Control | VisionMimic / Sports |
| `6.5.1` | Whole-Body Control | Pingpong |
| `6.5.2` | Whole-Body Control | Tennis |
| `6.5.3` | Whole-Body Control | Badminton |
| `6.5.4` | Whole-Body Control | Football |
| `6.5.5` | Whole-Body Control | Basketball |
| `6.6` | Whole-Body Control | Humanoid Datasets & Benchmarks |
| `7.1` | Motion Synthesis | Mimic |
| `7.2` | Motion Synthesis | InterMimic |
| `7.3` | Motion Synthesis | MeshMimic |
| `7.4.1` | Motion Synthesis | Kinematic Motion Generation |
| `7.4.2` | Motion Synthesis | Latent Motion Generation |
| `7.4.3` | Motion Synthesis | Physics-Based Latent Skill / Generative Controller |
| `7.4.4` | Motion Synthesis | Physics-Based Tracking / Planning / Control |
| `7.4.5` | Motion Synthesis | Supporting Motion Models |
| `8.1` | Supporting Methods | Visual Perception & 3D Reconstruction |
| `8.2` | Supporting Methods | Vision-Language & Language Models |
| `8.3` | Supporting Methods | Generative Models |
| `8.4` | Supporting Methods | Dynamics, Planning & Control |
| `8.5` | Supporting Methods | Sim2Real & Domain Randomization |
| `8.6` | Supporting Methods | Simulators & Robot Dynamics |

## 12 月回溯

[2026 年 12 月候选](DECEMBER-2026.md) · [在网页中筛选](https://zihanwang0422.github.io/awesome-loco-manipulation/?view=papers&period=2026-12)

本次补录截至北京时间 2026 年 12 月 26 日。新增记录保存在 `archive/2026-12.json`，与原有日报合并展示。近七天按事件日期滚动，12 月汇总会保留，后续 12 月日报也会纳入汇总。两个入口使用同一个收藏标识。只有主动收藏的候选才进入正式清单。

- 以 [arXiv cs.RO 月表](https://arxiv.org/list/cs.RO/2026-12?show=2000) 和 [续页](https://arxiv.org/list/cs.RO/2026-12?skip=2000&show=2000) 为底稿，核对 1,820 篇主分类及 400 篇交叉投稿。用 arXiv API 补查修订、其他分类及题名和摘要，结合 alphaXiv、作者项目页和 GitHub 公开报告核对链接。月表总数是筛选前的记录数。
- 范围涵盖 RUA、Agentic Manipulation、普通操作、灵巧手和人形机器人。普通操作排除以 VLA、WAM 或世界模型为核心的工作，灵巧手及人形方向保留。排除综述，按主要任务或平台归类。跨方向论文只展示一张卡片。
- 公告日期来自可核对的 arXiv 列表。其余预印本标注提交或更新时间，按北京时间显示。[arXiv 规则](https://info.arxiv.org/help/availability.html)规定编号月份对应首次公告月。11 月 27 日美东时间 14 时之后提交的修订，最早进入北京时间 12 月 1 日的公告批次，表中保留实际更新时间。
- 期刊与会议用 OpenAlex 和 Crossref 交叉检索。能核对在线发表日期的标为「公开」，只有 DOI 登记日期的标为「DOI 登记」。技术报告以仓库中 PDF 首次提交日期为准。未能核验的代码链接留空。
- IEEE Xplore API 未能直连，部分会议、未编入索引的论文和跨站修订可能有遗漏。候选基于公开元数据筛选，可使用「仅看未收录」逐篇复核。
