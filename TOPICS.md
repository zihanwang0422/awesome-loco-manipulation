# Daily paper archive

[论文库](https://zihanwang0422.github.io/awesome-loco-manipulation/) · [自动构建](https://github.com/zihanwang0422/awesome-loco-manipulation/actions/workflows/library.yml)

仓库中的 Markdown 表格沿用已有目录。两份日报分别写入 `daily/dex/YYYY-MM-DD.json` 和 `daily/humanoid/YYYY-MM-DD.json`。路径日期为北京时间任务运行日，内容日期为实际公告或公开事件日。先核实原文、项目和仓库归属，未确认的链接留空。仓库只保存公开元数据。

每个文件为 JSON 数组，可参考 [首批数据](daily/2026-12-25.json)。每条含 `title`、`paper`、`github` 和 `projects` 两个网址数组、`section` 字符串、`month` 原始年月、`date` 事件日期以及 `kind`。New 为新稿，Cross 为交叉发布，Replacement 为修订，Publication 为正式发表，Code 用于补充已有论文的代码。空数组表示当次没有确认条目，不能据此推断所有来源都无更新。

北京时间 08:17 和 12:17 计划抓取 cs.RO 公告，按三类计数核对 ID，分批查询 arXiv API 并记录缺口。实际运行时间可能延迟。`batches/` 保存候选清单，`verified_repos` 仅说明仓库公开可访问。alphaXiv MCP 可通过 Actions Secret `ALPHAXIV_API_KEY` 启用，缺失时由已授权的本机补查。候选需经过日报筛选才进入主题表。手动重试可在 Actions 运行 Paper library。

运行 `python3 scripts/library.py` 会合并记录并将静态网页生成至 `dist/`。推送日报后自动提交表格并发布 GitHub Pages。历史清单中只有年月的项目不分配虚构的公告日期。

## 主题编号

3.2 视觉运动按原目录归入 6.3。2.3 为灵巧抓取，2.4 为手内操作，2.5 为触觉与可变形物体，6.2.3 为接触丰富的全身操作。综述表的编号带有 survey 后缀。

| section | 方向 | 主题 |
| --- | --- | --- |
| `1.1` | Manipulation | Model-Based Manipulation |
| `1.2.survey` | Manipulation | Data & Benchmarks · Surveys |
| `1.2.1` | Manipulation | Benchmark |
| `1.2.2` | Manipulation | Dataset |
| `1.2.3` | Manipulation | Data Generation |
| `1.2.4.survey` | Manipulation | Ego-Centric Manipulation · Surveys |
| `1.2.4` | Manipulation | Ego-Centric Manipulation |
| `1.3.survey` | Manipulation | Learning-Based Manipulation — RL / IL · Surveys |
| `1.3.1` | Manipulation | Reinforcement Learning (RL) |
| `1.3.2` | Manipulation | Imitation Learning (IL) |
| `1.4` | Manipulation | Real2Sim |
| `1.5.survey` | Manipulation | Policy-Based — Diffusion / Flow · Surveys |
| `1.5` | Manipulation | Policy-Based — Diffusion / Flow |
| `1.6.survey` | Manipulation | Foundation Models — VLA · Surveys |
| `1.6.1` | Manipulation | VLA + Action Expert |
| `1.6.2` | Manipulation | Generalist Robot Foundation Policy |
| `1.6.3` | Manipulation | VLM → Action |
| `1.7.survey` | Manipulation | World Action Models (WAM) · Surveys |
| `1.7` | Manipulation | World Action Models (WAM) |
| `1.8` | Manipulation | Agentic / Code as Policy |
| `2.1` | Dexterous Hand | Dexterous Hand Hardware |
| `2.2.1` | Dexterous Hand | TeleOp |
| `2.2.2` | Dexterous Hand | Datasets & Benchmarks |
| `2.2.3` | Dexterous Hand | Egocentric Data Generation & Datasets |
| `2.3.1` | Dexterous Hand | Planning / Optimization |
| `2.3.2` | Dexterous Hand | Reinforcement Learning |
| `2.3.3` | Dexterous Hand | Imitation Learning / Human Demonstration Learning |
| `2.3.4` | Dexterous Hand | Diffusion / Generative |
| `2.3.5` | Dexterous Hand | VLA |
| `2.3.6` | Dexterous Hand | World Model |
| `2.4.survey` | Dexterous Hand | In-Hand Manipulation · Surveys |
| `2.4.1` | Dexterous Hand | Planning / Optimization |
| `2.4.2` | Dexterous Hand | Reinforcement Learning |
| `2.4.3` | Dexterous Hand | Imitation Learning / Human Demonstration Learning |
| `2.4.4` | Dexterous Hand | Diffusion Policy |
| `2.4.5` | Dexterous Hand | VLA |
| `2.4.6` | Dexterous Hand | World Model |
| `2.5.survey` | Dexterous Hand | Dexterous Tactile/Deformable Manipulation · Surveys |
| `2.5.1` | Dexterous Hand | Tactile |
| `2.5.2` | Dexterous Hand | Deformable |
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
| `7.1` | Motion Synthesis | Mimic |
| `7.2` | Motion Synthesis | InterMimic |
| `7.3` | Motion Synthesis | MeshMimic |
| `7.4.1` | Motion Synthesis | Kinematic Motion Generation |
| `7.4.2` | Motion Synthesis | Latent Motion Generation |
| `7.4.3` | Motion Synthesis | Physics-Based Latent Skill / Generative Controller |
| `7.4.4` | Motion Synthesis | Physics-Based Tracking / Planning / Control |
| `7.4.5` | Motion Synthesis | Supporting Motion Models |
| `surveys` | Surveys | Surveys |
