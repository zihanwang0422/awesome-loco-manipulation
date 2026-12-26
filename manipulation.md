# 1. Manipulation

## Table of Contents

- [1.1 Model-Based Manipulation](#11-model-based-manipulation)
- [1.2 Data & Benchmarks](#12-data--benchmarks)
  - [1.2.1 Benchmark](#121-benchmark)
  - [1.2.2 Dataset](#122-dataset)
  - [1.2.3 Data Generation](#123-data-generation)
  - [1.2.4 Ego-Centric Manipulation](#124-ego-centric-manipulation)
- [1.3 Learning-Based Manipulation — RL / IL](#13-learning-based-manipulation--rl--il)
  - [1.3.1 Reinforcement Learning (RL)](#131-reinforcement-learning-rl)
  - [1.3.2 Imitation Learning (IL)](#132-imitation-learning-il)
- [1.4 Real2Sim](#14-real2sim)
- [1.5 Policy-Based — Diffusion / Flow](#15-policy-based--diffusion--flow)
- [1.6 Foundation Models — VLA](#16-foundation-models--vla)
  - [1.6.1 VLA + Action Expert](#161-vla--action-expert)
  - [1.6.2 Generalist Robot Foundation Policy](#162-generalist-robot-foundation-policy)
  - [1.6.3 VLM → Action](#163-vlm--action)
- [1.7 World Action Models (WAM)](#17-world-action-models-wam)
- [1.8 Agentic / Code as Policy](#18-agentic--code-as-policy)
- [1.9 Sim2Real & Domain Randomization](#19-sim2real--domain-randomization)
- [1.10 Simulators & Robot Dynamics](#110-simulators--robot-dynamics)

## 1.1 Model-Based Manipulation

| Year | Title | Paper | github |
|:----:|-------|-------|--------|
| 2026 | **Long-Horizon Multi-Object Rearrangement via Distilled Tree Search over Continuous Actions** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.25785) | [Project](https://distilled-search.github.io)<br>[GitHub](https://github.com/kallol-saha/DISCO) |
| 2026 | **cuRoboV2: Faster and More Generalizable GPU Motion Generation** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.05493) | [GitHub](https://github.com/NVlabs/curobo) |
| 2024– | **Tesseract Robotics** | [arXiv 2024](https://www.alphaxiv.org/search?q=Tesseract+Robotics) | [Project](https://tesseract-robotics.github.io/tesseract/)<br>[GitHub](https://github.com/tesseract-robotics/tesseract) |
| 2023 | **cuRobo: Parallelized Collision-Free Robot Motion Generation** | [arXiv 2023.10](https://www.alphaxiv.org/abs/2310.17274) | [Project](https://nvlabs.github.io/curobo/latest/)<br>[GitHub](https://github.com/NVlabs/curobo) |
| 2021 | **MoveIt 2: Manipulation Planning Framework for ROS 2** | [arXiv 2021](https://www.alphaxiv.org/search?q=MoveIt+2%3A+Manipulation+Planning+Framework+for+ROS+2) | [Project](https://moveit.ai/)<br>[GitHub](https://github.com/moveit/moveit2) |
| 2021 | **Pinocchio: Fast Forward and Inverse Dynamics for Poly-Articulated Systems** | [arXiv 2021](https://www.alphaxiv.org/search?q=Pinocchio%3A+Fast+Forward+and+Inverse+Dynamics+for+Poly-Articulated+Systems) | [Project](https://stack-of-tasks.github.io/pinocchio/)<br>[GitHub](https://github.com/stack-of-tasks/pinocchio) |
| 2020 | **Crocoddyl: An Efficient and Versatile Framework for Multi-Contact Optimal Control** | [arXiv 2020](https://www.alphaxiv.org/search?q=Crocoddyl%3A+An+Efficient+and+Versatile+Framework+for+Multi-Contact+Optimal+Control) | [GitHub](https://github.com/loco-3d/crocoddyl) |
| 2020 | **PDDLStream: Integrating Symbolic Planners and Blackbox Samplers via Optimistic Adaptive Planning** | [arXiv 2018.02](https://www.alphaxiv.org/abs/1802.08705) | [GitHub](https://github.com/caelan/pddlstream) |
| 2018 | **RMPflow: A Computational Graph for Automatic Motion Policy Generation** | [arXiv 2020.07](https://www.alphaxiv.org/abs/2007.14256) | — |
| 2017 | **TSID: Efficient Inverse Dynamics Under Flexible Constraints** | [arXiv 2017](https://www.alphaxiv.org/search?q=TSID%3A+Efficient+Inverse+Dynamics+Under+Flexible+Constraints) | [GitHub](https://github.com/stack-of-tasks/tsid) |
| 2016 | **Drake: Model-Based Design and Verification for Robotics** | [arXiv 2016](https://www.alphaxiv.org/search?q=Drake%3A+Model-Based+Design+and+Verification+for+Robotics) | [Project](https://drake.mit.edu)<br>[GitHub](https://github.com/RobotLocomotion/drake) |
| 2013 | **TrajOpt: Sequential Convex Optimization for Efficient Robot Motion Planning** | [arXiv 2013](https://www.alphaxiv.org/search?q=TrajOpt%3A+Sequential+Convex+Optimization+for+Efficient+Robot+Motion+Planning) | [GitHub](https://github.com/tesseract-robotics/trajopt) |
| 2011 | **STOMP: Stochastic Trajectory Optimization for Motion Planning** | [arXiv 2011](https://www.alphaxiv.org/search?q=STOMP%3A+Stochastic+Trajectory+Optimization+for+Motion+Planning) | [GitHub](https://github.com/moveit/stomp_moveit) |
| 2009 | **CHOMP: Covariant Hamiltonian Optimization for Motion Planning** | [arXiv 2009](https://www.alphaxiv.org/search?q=CHOMP%3A+Covariant+Hamiltonian+Optimization+for+Motion+Planning) | [GitHub](https://github.com/moveit/moveit2) |
| 1987 | **A Unified Approach for Motion and Force Control of Robot Manipulators: The Operational Space Formulation** | [arXiv 1987](https://www.alphaxiv.org/search?q=A+Unified+Approach+for+Motion+and+Force+Control+of+Robot+Manipulators%3A+The+Operational+Space+Formulation) | — |
|  |  |  | [Back to top ↑](#table-of-contents) |

## 1.2 Data & Benchmarks

### 1.2.1 Benchmark

| Year | Title | Paper | github |
|:----:|-------|-------|--------|
| 2026 | **RUABench: A Real-Time Dynamic Manipulation Benchmark for Robot-Use Agents** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.25287) | [Project](https://ruabench.github.io)<br>[GitHub](https://github.com/RLinf/RUABench) |
| 2026 | **FINEST: A Benchmark for Submillimeter Robotic Insertion with Exploratory Demonstrations and Force Feedback** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.04960) | [Project](https://awilekong.github.io/FINEST-Paper/)<br>[GitHub](https://github.com/Awilekong/FINEST) |
| 2026 | **VABAR: A Variational Automation Benchmark for Agentic Robotics** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.06881) | — |
| 2026 | **RoboValue: A Fine-Grained Sim-and-Real Benchmark for Unified Evaluation of Robotic Value Models** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.26663) | [Project](https://robovalue-benchmark.github.io)<br>[GitHub](https://github.com/RoboValue-Benchmark/RoboValue) |
| 2026 | **ForceBench: Benchmarking Force Integration for Robotic Manipulation** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.19604) | [Project](https://forcebench-platform.github.io)<br>[GitHub](https://github.com/forcebench-platform/ForceBench) |
| 2026 | **WorldOracle: Benchmarking Action-Conditioned World Models against Real-World Executions** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.18826) | [Project](https://worldoracle-benchmark.github.io)<br>[GitHub](https://github.com/WorldOracle-benchmark/WorldOracle) |
| 2026 | **Are Frontier VLM Agents Ready to Be Robot Generalists? An Empirical Study with the Embodied Agent Arena** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.00854) | [Project](https://embodied-agent-arena.github.io/embodied-agent-arena/)<br>[GitHub](https://github.com/embodied-agent-arena/embodied-agent-arena) |
| 2026 | **Monkey See, Can Monkey Do? A Benchmark for Evaluating Robot Skill Learning by Observation** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.08209) | [Project](https://roboreel.github.io)<br>[GitHub](https://github.com/gupta-anmol99/roboreel) |
| 2026 | **ZETA: A Controlled Study of Zero-Shot Cross-Embodiment VLA Transfer for Tabletop Manipulation** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.02546) | — |
| 2026 | **The Imitator Game: Benchmarking Robot Imitative Ability Beyond Action Prediction** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.22301) | [Project](https://imitator-game.github.io)<br>[GitHub](https://github.com/imitator-game/The-Imitator-Game) |
| 2026 | **HarnessEval-W: Agentifying the Evaluation of Visual Worlds** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.16859) | [Project](https://mirros-lab.github.io/HarnessEval-W/)<br>[GitHub](https://github.com/MirroS-Lab/HarnessEval-W) |
| 2026 | **XPolicyLab: A Unified Standard and Open Ecosystem for Robot Policy Evaluation and Deployment** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.09892) | [Project](https://xpolicylab.github.io)<br>[GitHub](https://github.com/XPolicyLab/XPolicyLab) |
| 2026 | **RoboVista: Evaluating Vision Language Models for Diverse Robot Applications** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.04610) | [Project](https://berkeleyautomation.github.io/robovista/) |
| 2026 | **RoboDojo: A Unified Sim-and-Real Benchmark for Comprehensive Evaluation of Generalist Robot Manipulation Policies** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.04434) | [Project](https://robodojo-benchmark.com/)<br>[GitHub](https://github.com/RoboDojo-Benchmark/RoboDojo) |
| 2026 | **EVA-Client: A Unified Framework for Deployment, Evaluation, and Data Collection on Real Robots** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.02646) | [Project](https://noietch.github.io/projects/eva-client/)<br>[GitHub](https://github.com/Noietch/EVA-CLIENT) |
| 2026 | **RoboLab: A High-Fidelity Simulation Benchmark for Analysis of Task Generalist Policies** | [arXiv 2026.04](https://www.alphaxiv.org/abs/2604.09860) | [Project](https://research.nvidia.com/labs/srl/projects/robolab/)<br>[GitHub](https://github.com/NVlabs/RoboLab) |
| 2026 | **WorldArena: A Unified Benchmark for Evaluating Perception and Functional Utility of Embodied World Models** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.08971) | [Project](https://world-arena.ai)<br>[GitHub](https://github.com/worldarena/WorldArena) |
| 2026 | **MolmoSpaces: A Large-Scale Open Ecosystem for Robot Navigation and Manipulation** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.11337) | [Project](https://allenai.github.io/molmospaces/)<br>[GitHub](https://github.com/allenai/molmospaces) |
| 2025 | **REALM: A Real-to-Sim Validated Benchmark for Generalization in Robotic Manipulation** | [arXiv 2025.12](https://www.alphaxiv.org/abs/2512.19562) | [Project](https://martin-sedlacek.com/realm/)<br>[GitHub](https://github.com/martin-sedlacek/REALM) |
| 2025 | **RoboChallenge: Large-scale Real-robot Evaluation of Embodied Policies** | [arXiv 2025.10](https://www.alphaxiv.org/abs/2510.17950) | [Project](https://robochallenge.cn/)<br>[GitHub](https://github.com/RoboChallenge/RoboChallengeInference) |
| 2025 | 🌟️ **RoboVerse: Towards a Unified Platform, Dataset and Benchmark for Scalable and Generalizable Robot Learning** | [arXiv 2025.04](https://www.alphaxiv.org/abs/2504.18904) | [Project](https://roboverse.wiki/)<br>[GitHub](https://github.com/RoboVerseOrg/RoboVerse) |
| 2025 | 🌟️ **AgiBot World Colosseo: A Large-scale Manipulation Platform for Scalable and Intelligent Embodied Systems** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.06669) | [Project](https://opendrivelab.com/AgiBot-World/)<br>[GitHub](https://github.com/OpenDriveLab/AgiBot-World) |
| 2024 | **VLABench: A Large-Scale Benchmark for Language-Conditioned Robotics Manipulation with Long-Horizon Reasoning Tasks** | [arXiv 2024.12](https://www.alphaxiv.org/abs/2412.18194) | [Project](https://vlabench.github.io/)<br>[GitHub](https://github.com/OpenMOSS/VLABench) |
| 2024 | 🌟️ **RoboCasa: Large-Scale Simulation of Everyday Tasks for Generalist Robots** | [arXiv 2024.06](https://www.alphaxiv.org/abs/2406.02523) | [Project](https://robocasa.ai/)<br>[GitHub](https://github.com/robocasa/robocasa) |
| 2024 | 🌟️ **Evaluating Real-World Robot Manipulation Policies in Simulation (SimplerEnv)** | [arXiv 2024.05](https://www.alphaxiv.org/abs/2405.05941) | [Project](https://simpler-env.github.io)<br>[GitHub](https://github.com/simpler-env/SimplerEnv) |
| 2024 | 🌟️ **BEHAVIOR-1K: A Human-Centered, Embodied AI Benchmark with 1,000 Everyday Activities and Realistic Simulation** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.09227) | [Project](https://behavior.stanford.edu)<br>[GitHub](https://github.com/StanfordVL/BEHAVIOR-1K) |
| 2023 | 🌟️ **LIBERO: Benchmarking Knowledge Transfer for Lifelong Robot Learning** | [arXiv 2023.06](https://www.alphaxiv.org/abs/2306.03310) | [GitHub](https://github.com/Lifelong-Robot-Learning/LIBERO) |
| 2021 | 🌟️ **CALVIN - A benchmark for Language-Conditioned Policy Learning for Long-Horizon Robot Manipulation Tasks** | [arXiv 2021.12](https://www.alphaxiv.org/abs/2112.03227) | [GitHub](https://github.com/mees/calvin) |
| 2021 | 🌟️ **ManiSkill: Generalizable Manipulation Skill Benchmark with Large-Scale Demonstrations** | [arXiv 2021.07](https://www.alphaxiv.org/abs/2107.14483) | [Project](https://www.maniskill.ai/)<br>[GitHub](https://github.com/mani-skill/ManiSkill) |
| 2020 | 🌟️ **iGibson 1.0: A Simulation Environment for Interactive Tasks in Large Realistic Scenes** | [arXiv 2020.12](https://www.alphaxiv.org/abs/2012.02924) | [GitHub](https://github.com/StanfordVL/iGibson) |
| 2020 | 🌟️ **robosuite: A Modular Simulation Framework and Benchmark for Robot Learning** | [arXiv 2020.09](https://www.alphaxiv.org/abs/2009.12293) | [Project](https://robosuite.ai)<br>[GitHub](https://github.com/ARISE-Initiative/robosuite) |
| 2020 | 🌟️ **SAPIEN: A SimulAted Part-based Interactive ENvironment** | [arXiv 2020.03](https://www.alphaxiv.org/abs/2003.08515) | [Project](https://sapien-sim.github.io/docs/)<br>[GitHub](https://github.com/haosulab/SAPIEN) |
| 2019 | 🌟️ **Meta-World: A Benchmark and Evaluation for Multi-Task and Meta Reinforcement Learning** | [arXiv 2019.10](https://www.alphaxiv.org/abs/1910.10897) | [Project](https://metaworld.farama.org/)<br>[GitHub](https://github.com/Farama-Foundation/Metaworld) |
| 2019 | 🌟️ **RLBench: The Robot Learning Benchmark & Learning Environment** | [arXiv 2019.09](https://www.alphaxiv.org/abs/1909.12271) | [GitHub](https://github.com/stepjam/RLBench) |
| 2019 | 🌟️ **Habitat: A Platform for Embodied AI Research** | [arXiv 2019.04](https://www.alphaxiv.org/abs/1904.01201) | [Project](https://aihabitat.org/)<br>[GitHub](https://github.com/facebookresearch/habitat-lab)<br>[GitHub](https://github.com/facebookresearch/habitat-sim) |
|  |  |  | [Back to top ↑](#table-of-contents) |

### 1.2.2 Dataset

| Year | Title | Paper | github |
|:----:|-------|-------|--------|
| 2026 | **Scaling Bimanual Household Manipulation from 1,500 hours of Demonstrations to On-Policy Corrections** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.03591) | — |
| 2026 | **TableVerse: A Large-scale Tabletop Dataset with Real-world Grounded Layouts for Generalizable Manipulation** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.21017) | [Project](https://bytedance.github.io/TableVerse/)<br>[GitHub](https://github.com/bytedance/TableVerse) |
| 2026 | **RoboMIND 2.0** | [arXiv 2025.12](https://www.alphaxiv.org/abs/2512.24653) | [GitHub](https://github.com/x-humanoid-robomind/RoboMIND-dataset-utils) |
| 2025 | **What Matters in Learning from Large-Scale Datasets for Robot Manipulation** | [arXiv 2025.07](https://www.alphaxiv.org/abs/2506.13536) | [Project](https://robo-mimiclabs.github.io/)<br>[GitHub](https://github.com/GaTech-RL2/mimiclabs) |
| 2025 | **RoboInter** | [arXiv 2025](https://www.alphaxiv.org/search?q=RoboInter) | [Project](https://lihaohn.github.io/RoboInter.github.io/)<br>[GitHub](https://github.com/InternRobotics/RoboInter) |
| 2024 | **RoboMIND: A Dataset for Large-Scale Multi-Embodiment Robot Manipulation** | [arXiv 2024.12](https://www.alphaxiv.org/abs/2412.13877) | [Project](https://x-humanoid-robomind.github.io/)<br>[GitHub](https://github.com/x-humanoid-robomind/RoboMIND-dataset-utils) |
| 2024 | **DROID: A Large-Scale In-The-Wild Robot Manipulation Dataset** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.12945) | [Project](https://droid-dataset.github.io/)<br>[GitHub](https://github.com/droid-dataset/droid)<br>[GitHub](https://github.com/droid-dataset/droid_policy_learning) |
| 2023 | 🌟️ **Open X-Embodiment: Robotic Learning Datasets and RT-X Models** | [arXiv 2023.10](https://www.alphaxiv.org/abs/2310.08864) | [Project](https://robotics-transformer-x.github.io)<br>[GitHub](https://github.com/google-deepmind/open_x_embodiment)<br>[GitHub](https://github.com/kyegomez/RT-X) |
| 2023 | **RH20T: A Comprehensive Robotic Dataset for Learning Diverse Skills in One-Shot** | [arXiv 2023](https://www.alphaxiv.org/search?q=RH20T%3A+A+Comprehensive+Robotic+Dataset+for+Learning+Diverse+Skills+in+One-Shot) | [GitHub](https://github.com/rh20t/rh20t_api) |
| 2023 | **RoboSet: A Diverse Dataset for Robot Learning** | [arXiv 2023](https://www.alphaxiv.org/search?q=RoboSet%3A+A+Diverse+Dataset+for+Robot+Learning) | — |
| 2021 | 🌟️🌟️ **What Matters in Learning from Offline Human Demonstrations for Robot Manipulation** | [arXiv 2021.08](https://www.alphaxiv.org/abs/2108.03298) | [Project](https://robomimic.github.io/study/)<br>[GitHub](https://github.com/ARISE-Initiative/robomimic) |
| 2021 | **BridgeData / BridgeData V2** | [arXiv 2021](https://www.alphaxiv.org/search?q=BridgeData+%2F+BridgeData+V2) | [GitHub](https://github.com/rail-berkeley/bridge_data_v2) |
|   |   |   | [Back to top ↑](#table-of-contents) |

### 1.2.3 Data Generation

| Year | Title | Paper | github |
|:----:|-------|-------|--------|
| 2026 | **SimScale: Agentic Simulation Data Scaling for Sim-to-Real Policy Learning** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.41502) | [Project](https://simscale-agentic.github.io)<br>[GitHub](https://github.com/ARISE-Initiative/simscale) |
| 2026 | **ScheduleGen: Demonstration Generation via Skill Scheduling for Multi-Arm Imitation Learning** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.39429) | [Project](https://njawale42.github.io/ScheduleGen/) |
| 2026 | **Robotic Data Inoculation** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.39054) | — |
| 2026 | **USDCraft: Geometrically Grounded Programmatic Modeling of Articulated 3D Assets for Simulation** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.11322) | [Project](https://xingyoujun.github.io/usdcraft/) |
| 2026 | **IM-ENGINE: Image Editing for Embodied Data Generation** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.06279) | — |
| 2026 | **AXIS: A Growable Community-Driven Data Engine for Scalable Robot Manipulation** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.21588) | [Project](https://axisaiorg.github.io/AXIS-V1/) |
| Ongoing | **InternDataEngine: Pioneering High-Fidelity Synthetic Data Generator for Robotic Manipulation** | — | [GitHub](https://github.com/InternRobotics/InternDataEngine) |
| 2026 | **Worlds in One Demo: A Synthetic Data Engine for Learning Open-World Mobile Manipulation** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.13154) | [Project](https://wanda.lecar-lab.org/) |
| 2026 | **PRISM: Personalized Robotic Dataset Generation via Image-based Scene and Motion Synthesis** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.04880) | — |
| 2026 | 🌟️ **SimFoundry: Modular and Automated Scene Generation for Policy Learning and Evaluation** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.28276) | [Project](https://research.nvidia.com/labs/gear/simfoundry/)<br>[GitHub](https://github.com/NVlabs/SimFoundry) |
| 2026 | **PGDG: Physically Grounded Data Generation for Robust Bimanual Policy Learning from a Single Demonstration** | [arXiv 2026.05](https://www.alphaxiv.org/abs/2605.21710) | [Project](https://cunxid.github.io/PGDG/) |
| 2026 | 🌟️ **SoftMimicGen: A Data Generation System for Scalable Robot Learning in Deformable Object Manipulation** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.25725) | [Project](https://softmimicgen.github.io)<br>[GitHub](https://github.com/NVlabs/SoftMimicGen) |
| 2025 | 🌟️ **GraspGen: A Diffusion-based Framework for 6-DOF Grasping with On-Generator Training** | [arXiv 2025.07](https://www.alphaxiv.org/abs/2507.13097) | [Project](https://graspgen.github.io/)<br>[GitHub](https://github.com/NVlabs/GraspGen)<br>[GitHub](https://github.com/NVlabs/GraspGenX) |
| 2025 | 🌟️ **RoboTwin 2.0: A Scalable Data Generator and Benchmark with Strong Domain Randomization for Robust Bimanual Robotic Manipulation** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.18088) | [Project](https://robotwin-platform.github.io/)<br>[GitHub](https://github.com/RoboTwin-Platform/RoboTwin) |
| 2025 | **GENMANIP: LLM-driven Simulation for Generalizable Instruction-Following Manipulation** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.10966) | [Project](https://genmanip.com/)<br>[GitHub](https://github.com/InternRobotics/GenManip) |
| 2025 | **Steerable Scene Generation with Post Training and Inference-Time Search** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.04831) | [Project](https://steerable-scene-generation.github.io/)<br>[GitHub](https://github.com/nepfaff/steerable-scene-generation) |
| 2025 | **Novel Demonstration Generation with Gaussian Splatting Enables Robust One-Shot Manipulation** | [arXiv 2025.04](https://www.alphaxiv.org/abs/2504.13175) | [Project](https://yangsizhe.github.io/robosplat/)<br>[GitHub](https://github.com/InternRobotics/RoboSplat) |
| 2025 | **Physics-Driven Data Generation for Contact-Rich Manipulation via Trajectory Optimization** | [arXiv 2025.02](https://www.alphaxiv.org/abs/2502.20382) | [Project](https://lujieyang.github.io/physicsgen/) |
| 2025 | **VideoMimic: Visual Imitation Enables Contextual Humanoid Control** | [arXiv 2025](https://www.alphaxiv.org/search?q=VideoMimic%3A+Visual+Imitation+Enables+Contextual+Humanoid+Control) | [GitHub](https://github.com/hongsukchoi/VideoMimic) |
| 2024 | 🌟️ **DexMimicGen: Automated Data Generation for Bimanual Dexterous Manipulation** | [arXiv 2024.10](https://www.alphaxiv.org/abs/2410.24185) | [Project](https://dexmimicgen.github.io/)<br>[GitHub](https://github.com/NVlabs/dexmimicgen) |
| 2024 | **SkillMimicGen: Automated Demonstration Generation for Efficient Skill Learning and Deployment** | [arXiv 2024.10](https://www.alphaxiv.org/abs/2410.18907) | [Project](https://skillgen.github.io) |
| 2024 | **Automated Creation of Digital Cousins for Robust Policy Learning** | [arXiv 2024.10](https://www.alphaxiv.org/abs/2410.07408) | [Project](https://digital-cousins.github.io/)<br>[GitHub](https://github.com/cremebrule/digital-cousins) |
| 2024 | 🌟️ **MimicGen: A Data Generation System for Scalable Robot Learning using Human Demonstrations** | [arXiv 2023.10](https://www.alphaxiv.org/abs/2310.17596) | [Project](https://mimicgen.github.io)<br>[GitHub](https://github.com/NVlabs/mimicgen) |
| 2023 | **RoboGen: Towards Unleashing Infinite Data for Automated Robot Learning via Generative Simulation** | [arXiv 2023.11](https://www.alphaxiv.org/abs/2311.01455) | [Project](https://robogen-ai.github.io/)<br>[GitHub](https://github.com/Genesis-Embodied-AI/RoboGen) |
| 2023 | **RoboGen: Towards Unleashing Infinite Data for Automated Robot Learning** | [arXiv 2023](https://www.alphaxiv.org/search?q=RoboGen%3A+Towards+Unleashing+Infinite+Data+for+Automated+Robot+Learning) | [Project](https://robogen-ai.github.io/)<br>[GitHub](https://github.com/Genesis-Embodied-AI/RoboGen) |
|   |   |   | [Back to top ↑](#table-of-contents) |

### 1.2.4 Ego-Centric Manipulation

| Year | Title | Paper | github |
|:----:|-------|-------|--------|
| 2026 | **EgoREACH: A Real-World Egocentric Dataset of Actions, Camera Trajectories, and 3D Hand Poses at Work** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.17667) | [Project](https://irvlutd.github.io/EgoREACH/)<br>[GitHub](https://github.com/IRVLUTD/egoreach-toolkit) |
| 2026 | **EgoX: Egocentric Cross-Embodiment Manipulation with Embodiment Dreaming** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.16728) | [Project](https://egox-dream.github.io/)<br>[GitHub](https://github.com/egox-dream/egox) |
| 2026 | **RoboTok: A Scalable Data Engine for Internet Demonstration Video Retrieval and Dexterous Manipulation Learning** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.03199) | [Project](https://rice-robotpi-lab.github.io/RoboTok/)<br>[GitHub](https://github.com/Rice-RobotPI-Lab/RoboTok-Code) |
| 2026 | **ACE-Ego-0: Unifying Egocentric Human and Robotic Data for VLA Pretraining** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.17200) | [Project](https://acerobotics2025.github.io/ACE-Ego-0/)<br>[GitHub](https://github.com/ACERobotics-VLA/ACE-Ego-0) |
| Ongoing | **Hand Tracking Streamer: Meta Quest Hand and Wrist Telemetry for Robotics** | — | [GitHub](https://github.com/wengmister/hand-tracking-streamer) |
| 2026 | **Open-AoE: An Open Egocentric Manipulation Dataset and Toolchain for Embodied Learning** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.14183) | [GitHub](https://github.com/ant-research/Open-AoE) |
| 2026 | **EgoWAM: World Action Models Beyond Pixels with In-the-Wild Egocentric Human Data** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.08436) | [Project](https://gatech-rl2.github.io/egowam.github.io/)<br>[GitHub](https://github.com/GaTech-RL2/EgoWAM) |
| 2026 | **EgoInfinity: A Web-Scale 4D Hand-Object Interaction Data Engine for Any-View Robot Retargeting and Video-to-Action Robot Learning** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.17385) | [GitHub](https://github.com/Rice-RobotPI-Lab/EgoInfinity) |
| 2026 | **EgoEngine: From Egocentric Human Videos to High-Fidelity Dexterous Robot Demonstrations** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.12604) | [Project](https://egoengine.github.io)<br>[GitHub](https://github.com/GaTech-RL2/EgoEngine-CoRL2026) |
| 2026 | 🌟️ **HumanEgo: Zero-Shot Robot Learning from Minutes of Human Egocentric Videos** | [arXiv 2026.05](https://www.alphaxiv.org/abs/2605.24934) | [Project](https://humanego-ai.github.io)<br>[GitHub](https://github.com/TX-Leo/HumanEgo) |
| 2026 | **HumanNet: Scaling Human-centric Video Learning to One Million Hours** | [arXiv 2026.05](https://www.alphaxiv.org/abs/2605.06747) | [Project](https://dagroup-pku.github.io/HumanNet/)<br>[GitHub](https://github.com/DAGroup-PKU/HumanNet) |
| 2026 | 🌟️ **EgoVerse: An Egocentric Human Dataset for Robot Learning from Around the World** | [arXiv 2026.04](https://www.alphaxiv.org/abs/2604.07607) | [Project](https://egoverse.ai/)<br>[GitHub](https://github.com/GaTech-RL2/EgoVerse) |
| 2026 | **AoE: Always-on Egocentric Human Video Collection for Embodied AI** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.23893) | — |
| 2026 | **WHOLE: World-Grounded Hand-Object Lifted from Egocentric Videos** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.22209) | [Project](https://judyye.github.io/whole-www/) |
| 2026 | 🌟️ **EgoScale: Scaling Dexterous Manipulation with Diverse Egocentric Human Data** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.16710) | — |
| 2026 | **Being-H0.5: Scaling Human-Centric Robot Learning for Cross-Embodiment Generalization** | [arXiv 2026.01](https://www.alphaxiv.org/abs/2601.12993) | [Project](https://beingbeyond.com/research/being-h05/)<br>[GitHub](https://github.com/BeingBeyond/Being-H) |
| 2025–2026 | **Being-H0 / H0.5** | [arXiv 2025](https://www.alphaxiv.org/search?q=Being-H0+%2F+H0.5) | [Project](https://beingbeyond.com/en/products/being-h/)<br>[GitHub](https://github.com/BeingBeyond/Being-H) |
| 2026 | 🌟️ **EgoHumanoid** | [arXiv 2026](https://www.alphaxiv.org/search?q=EgoHumanoid) | [Project](https://opendrivelab.com/EgoHumanoid/)<br>[GitHub](https://github.com/OpenDriveLab/EgoHumanoid) |
| 2025 | **World In Your Hands: A Large-Scale and Open-Source Ecosystem for Learning Human-Centric Manipulation in the Wild** | [arXiv 2025.12](https://www.alphaxiv.org/abs/2512.24310) | [GitHub](https://github.com/tars-robotics/World-In-Your-Hands) |
| 2025 | **EgoX: Egocentric Video Generation from a Single Exocentric Video** | [arXiv 2025.12](https://www.alphaxiv.org/abs/2512.08269) | [Project](https://keh0t0.github.io/EgoX/)<br>[GitHub](https://github.com/DAVIAN-Robotics/EgoX) |
| 2025 | 🌟️ **EgoVLA: Learning Vision-Language-Action Models from Egocentric Human Videos** | [arXiv 2025.07](https://www.alphaxiv.org/abs/2507.12440) | [Project](https://rchalyang.github.io/EgoVLA/)<br>[GitHub](https://github.com/RchalYang/EgoVLA_Release)<br>[GitHub](https://github.com/quincy-u/Ego_Humanoid_Manipulation_Benchmark) |
| 2025 | 🌟️ **EgoDex: Learning Dexterous Manipulation from Large-Scale Egocentric Video** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.11709) | [GitHub](https://github.com/apple/ml-egodex) |
| 2025 | **VideoMimic** | [arXiv 2025](https://www.alphaxiv.org/search?q=VideoMimic) | [Project](https://www.videomimic.net/)<br>[GitHub](https://github.com/hongsukchoi/VideoMimic) |
| 2025 | **EMMA: Egocentric Multi-Modal Mobile Manipulation** | [arXiv 2025](https://www.alphaxiv.org/search?q=EMMA%3A+Egocentric+Multi-Modal+Mobile+Manipulation) | — |
| 2025 | **Gen2Act** | [arXiv 2025](https://www.alphaxiv.org/search?q=Gen2Act) | — |
| 2025 | **Track2Act** | [arXiv 2025](https://www.alphaxiv.org/search?q=Track2Act) | — |
| 2024 | **EgoMimic: Scaling Imitation Learning via Egocentric Video** | [arXiv 2024.10](https://www.alphaxiv.org/abs/2410.24221) | [Project](https://egomimic.github.io/)<br>[GitHub](https://github.com/SimarKareer/EgoMimic) |
| 2024 | **Estimating Body and Hand Motion in an Ego-sensed World (egoallo)** | [arXiv 2024.10](https://www.alphaxiv.org/abs/2410.03665) | [Project](https://egoallo.github.io/)<br>[GitHub](https://github.com/brentyi/egoallo) |
| 2024 | **DexCap** | [arXiv 2024](https://www.alphaxiv.org/search?q=DexCap) | [Project](https://dex-cap.github.io/)<br>[GitHub](https://github.com/j96w/DexCap) |
| 2024 | **Ego-Exo4D** | [arXiv 2024](https://www.alphaxiv.org/search?q=Ego-Exo4D) | [GitHub](https://github.com/facebookresearch/Ego-Exo4D) |
| 2024 | **HOT3D** | [arXiv 2024](https://www.alphaxiv.org/search?q=HOT3D) | [Project](https://www.projectaria.com/datasets/hot3D/)<br>[GitHub](https://github.com/facebookresearch/hot3d) |
| 2021 | **Ego4D: Around the World in 3,000 Hours of Egocentric Video** | [arXiv 2021.10](https://www.alphaxiv.org/abs/2110.07058) | [Project](https://ego4d-data.org/)<br>[GitHub](https://github.com/facebookresearch/Ego4d) |
|  |  |  | [Back to top ↑](#table-of-contents) |

## 1.3 Learning-Based Manipulation — RL / IL

### 1.3.1 Reinforcement Learning (RL)

| Year | Title | Paper | github |
|:----:|-------|-------|--------|
| 2026 | **Semi-Privileged Critics for Real-World RL** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.23433) | [Project](https://spc-rl.github.io) |
| 2026 | **GSBR: Geometric Support Behavior Regularization for Online RL** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.05295) | [Project](https://charlesxu0124.github.io/gsbr/)<br>[GitHub](https://github.com/charlesxu0124/gsbr) |
| 2026 | **Learning from Fleet Experience: Collective Experience Learning Across 96 Robots** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.25736) | [Project](https://cel-robot-learning.github.io)<br>[GitHub](https://github.com/RLinf/RLinf) |
| 2026 | **Scaling Online Exploration for Robot Agents** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.22496) | [Project](https://robot-agent-exploration.com)<br>[GitHub](https://github.com/robot-agent-exploration/rax) |
| 2026 | **ACCRUE: Continual Off-Policy Reinforcement Learning for Robot Foundation Models** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.18596) | [Project](https://accrue-rl.github.io) |
| 2026 | **AlphaNIST: Emergent Assembly Skills from Binary Task Rewards** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.13354) | [Project](https://alpha-nist.github.io)<br>[GitHub](https://github.com/helx-20/AlphaNIST) |
| 2026 | **A Balanced Data Diet: Addressing the Exploration Bottleneck in Mega-Scale RL for Robot Control** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.12465) | [Project](https://sgs-rl.github.io) |
| 2026 | **QF3: Fast Flow RL with Filtered Q-Gradients** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.08789) | [Project](https://qf3-rl.github.io) |
| 2026 | **Mulligan: Performance-Guided Data Collection for Efficient On-Robot Learning** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.05882) | [Project](https://mulligan.page)<br>[GitHub](https://github.com/ankile/mulligan) |
| 2026 | **SmoothRL: Online Reinforcement Learning During Asynchronous Execution** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.29768) | — |
| 2026 | **Efficient Real-World Online Reinforcement Learning for Robot Manipulation via Centralized Training and Critic Decomposition** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.09762) | [Project](https://hil-harc.github.io) |
| 2026 | **RL$^2$-VLA: Adaptive RL Latent Compositional Steering with Test-Time Scaling for Vision-Language-Action Models** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.26991) | [Project](https://rl2-vla.github.io)<br>[GitHub](https://github.com/marmotlab/RL2-VLA) |
| 2026 | **FlowDPG: Deterministic Policy Gradient on Flow Matching Policies for Real-World Manipulation** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.22303) | [Project](https://flowdpg.github.io) |
| 2026 | **RL Token: Bootstrapping Online RL with Vision-Language-Action Models** | [arXiv 2026.04](https://www.alphaxiv.org/abs/2604.23073) | [Implementation](https://github.com/yknxh/rlt-openpi) |
| 2026 | **FASTER: Value-Guided Sampling for Fast RL** | [arXiv 2026.04](https://www.alphaxiv.org/abs/2604.19730) | [Project](https://pd-perry.github.io/faster/)<br>[GitHub](https://github.com/alexanderswerdlow/faster) |
| 2025 | 🌟️ **RL-100: Performant Robotic Manipulation with Real-World Reinforcement Learning** | [arXiv 2025.10](https://www.alphaxiv.org/abs/2510.14830) | [Project](https://lei-kun.github.io/RL-100/)<br>[GitHub](https://github.com/Lei-Kun/RL-100) |
| 2025 | **Residual Off-Policy RL for Finetuning** | [arXiv 2025.09](https://www.alphaxiv.org/abs/2509.19301) | [Project](https://residual-offpolicy-rl.github.io)<br>[GitHub](https://github.com/amazon-far/residual-offpolicy-rl) |
| 2025 | 🌟️ **Crossing the Human-Robot Embodiment Gap with Sim-to-Real RL using One Human Demonstration** | [arXiv 2025.04](https://www.alphaxiv.org/abs/2504.12609) | [Project](https://human2sim2robot.github.io)<br>[GitHub](https://github.com/tylerlum/human2sim2robot) |
| 2025 | **SRSA: Skill Retrieval and Adaptation for Robotic Assembly Tasks** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.04538) | [Project](https://srsa2024.github.io/)<br>[GitHub](https://github.com/NVlabs/SRSA) |
| 2025 | **A comparison of visual representations for real-world reinforcement learning in the context of vacuum gripping** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.02405) | [Project](https://nisutte.github.io/)<br>[GitHub](https://github.com/nisutte/voxel-serl) |
| 2025 | **(TDMPC)Multi-Stage Manipulation with Demonstration-Augmented Reward, Policy, and World Model Learning** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.01837) | [Project](https://adrialopezescoriza.github.io/demo3/) |
| 2025 | 🌟️🌟️ **HIL-SERL: Precise and Dexterous Robotic Manipulation via Human-in-the-Loop Reinforcement Learning** | [arXiv 2025](https://www.alphaxiv.org/abs/2410.21845) | [Project](https://hil-serl.github.io/)<br>[GitHub](https://github.com/rail-berkeley/hil-serl) |
| 2024 | **Precise and Dexterous Robotic Manipulation via Human-in-the-Loop Reinforcement Learning** | [arXiv 2024.10](https://www.alphaxiv.org/abs/2410.21845) | [Project](https://hil-serl.github.io/)<br>[GitHub](https://github.com/rail-berkeley/hil-serl) |
| 2024 | **AutoMate: Specialist and Generalist Assembly Policies over Diverse Geometries** | [arXiv 2024.07](https://www.alphaxiv.org/abs/2407.08028) | [Project](https://bingjietang718.github.io/automate/)<br>[GitHub](https://github.com/isaac-sim/IsaacGymEnvs) |
| 2024 | **Plan-Seq-Learn: Language Model Guided RL for Solving Long Horizon Robotics Tasks** | [arXiv 2024.05](https://www.alphaxiv.org/abs/2405.01534) | [Project](https://mihdalal.github.io/planseqlearn/)<br>[GitHub](https://github.com/mihdalal/planseqlearn) |
| 2024 | 🌟️🌟️ **SERL: A Software Suite for Sample-Efficient Robotic Reinforcement Learning** | [arXiv 2024.01](https://www.alphaxiv.org/abs/2401.16013) | [Project](https://serl-robot.github.io/)<br>[GitHub](https://github.com/rail-berkeley/serl) |
| 2023 | **On the Efficacy of 3D Point Cloud Reinforcement Learning** | [arXiv 2023.06](https://www.alphaxiv.org/abs/2306.06799) | [GitHub](https://github.com/lz1oceani/pointcloud_rl) |
| 2023 | 🌟️ **IndustReal** | [arXiv 2023.05](https://www.alphaxiv.org/abs/2305.17110) | [GitHub](https://github.com/NVLabs/industreallib) |
| 2022 | **End-to-End Affordance Learning for Robotic Manipulation** | [arXiv 2022.09](https://www.alphaxiv.org/abs/2209.12941) | [GitHub](https://github.com/hyperplane-lab/RLAfford) |
| 2022 | **Factory: Fast Contact for Robotic Assembly** | [arXiv 2022.05](https://www.alphaxiv.org/abs/2205.03532) | [GitHub](https://research.nvidia.com/publication/2022-05_factory-fast-contact-robotic-assembly) |
| 2022 | **VIP: Towards Universal Visual Reward and Representation via Value-Implicit Pre-Training** | [arXiv 2022](https://www.alphaxiv.org/search?q=VIP%3A+Towards+Universal+Visual+Reward+and+Representation+via+Value-Implicit+Pre-Training) | [GitHub](https://github.com/facebookresearch/vip) |
| 2021 | **OSCAR: Data-Driven Operational Space Control for Adaptive and Robust Robot Manipulation** | [arXiv 2021.10](https://www.alphaxiv.org/abs/2110.00704) | [Project](https://cremebrule.github.io/oscar-web/)<br>[GitHub](https://github.com/NVlabs/oscar) |
| 2021 | **Learning One Representation to Optimize All Rewards** | [arXiv 2021.03](https://www.alphaxiv.org/abs/2103.07945) | [GitHub](https://github.com/facebookresearch/controllable_agent) |
| 2020 | **Goal-Auxiliary Actor-Critic for 6D Robotic Grasping with Point Clouds** | [arXiv 2020.10](https://www.alphaxiv.org/abs/2010.00824) | — |
| 2020 | **Accelerating Reinforcement Learning with Learned Skill Priors** | [arXiv 2020.10](https://www.alphaxiv.org/abs/2010.11944) | [Project](https://clvrai.github.io/spirl/)<br>[GitHub](https://github.com/clvrai/spirl) |
| 2019 | **Grasping in the Wild:Learning 6DoF Closed-Loop Grasping from Low-Cost Demonstrations** | [arXiv 2019.12](https://www.alphaxiv.org/abs/1912.04344) | [GitHub](https://github.com/vienngo/GiW) |
| 2019 | **IKEA Furniture Assembly Environment for Long-Horizon Complex Manipulation Tasks** | [arXiv 2019.11](https://www.alphaxiv.org/abs/1911.07246) | [GitHub](https://github.com/clvrai/furniture) |
| 2019 | **DoorGym: A Scalable Door Opening Environment and Baseline Agent** | [arXiv 2019.11](https://www.alphaxiv.org/abs/1908.01887) | [GitHub](https://github.com/PSVL/DoorGym) |
| 2019 | **TossingBot: Learning to Throw Arbitrary Objects with Residual Physics** | [arXiv 2019.03](https://www.alphaxiv.org/abs/1911.07246) | [GitHub](https://github.com/clvrai/furniture) |
| 2018 | **Visual Foresight: Model-Based Deep Reinforcement Learning for Vision-Based Robotic Control** | [arXiv 2018.12](https://www.alphaxiv.org/abs/1812.00568) | [GitHub](https://github.com/SudeepDasari/visual_foresight) |
| 2018 | **Supervised Policy Update for Deep Reinforcement Learning** | [arXiv 2018.05](https://www.alphaxiv.org/abs/1805.11706) | — |
| 2018 | **Simple random search provides a competitive approach to reinforcement learning** | [arXiv 2018.03](https://www.alphaxiv.org/abs/1803.07055) | [Implementation](https://github.com/ashutoshtiwari13/Simple-Random-Search) |
| 2018 | **Learning Synergies between Pushing and Grasping with Self-supervised Deep Reinforcement Learning** | [arXiv 2018.03](https://www.alphaxiv.org/abs/1803.09956) | [Project](https://vpg.cs.princeton.edu)<br>[GitHub](https://github.com/andyzeng/visual-pushing-grasping) |
| 2018 | **Soft Actor-Critic: Off-Policy Maximum Entropy Deep Reinforcement Learning with a Stochastic Actor** | [arXiv 2018.01](https://www.alphaxiv.org/abs/1801.01290) | [Implementation](https://github.com/akazemipour/SAC) |
| 2018 | **QT-Opt: Scalable Deep Reinforcement Learning for Vision-Based Robotic Manipulation** | [arXiv 2018](https://www.alphaxiv.org/search?q=QT-Opt%3A+Scalable+Deep+Reinforcement+Learning+for+Vision-Based+Robotic+Manipulation) | — |
| 2018 | **SAC-X: Scheduled Auxiliary Control for Many-Task Deep Reinforcement Learning** | [arXiv 2018](https://www.alphaxiv.org/search?q=SAC-X%3A+Scheduled+Auxiliary+Control+for+Many-Task+Deep+Reinforcement+Learning) | — |
| 2017 | **Proximal Policy Optimization Algorithms** | [arXiv 2017.07](https://www.alphaxiv.org/abs/1707.06347) | [Implementation](https://github.com/openai/baselines) |
| 2016 | **RL$^2$: Fast Reinforcement Learning via Slow Reinforcement Learning** | [arXiv 2016.11](https://www.alphaxiv.org/abs/1611.02779) | [Implementation](https://github.com/lucaslingle/pytorch_rl2) |
| 2016 | **Deep Reinforcement Learning for Robotic Manipulation with Asynchronous Off-Policy Updates** | [arXiv 2016.10](https://www.alphaxiv.org/abs/1610.00633) | — |
| 2015 | **End-to-End Training of Deep Visuomotor Policies (Guided Policy Search)** | [arXiv 2015.04](https://www.alphaxiv.org/abs/1504.00702) | [Project](https://rll.berkeley.edu/gps/)<br>[GitHub](https://github.com/cbfinn/gps) |
| 2015 | **Trust Region Policy Optimization** | [arXiv 2015.02](https://www.alphaxiv.org/abs/1502.05477) | [Implementation](https://github.com/ikostrikov/pytorch-trpo) |
|   |   |   | [Back to top ↑](#table-of-contents) |

### 1.3.2 Imitation Learning (IL)

| Year | Title | Paper | github |
|:----:|-------|-------|--------|
| 2026 | **Cross-Controller Transfer via In-Context Behavior Adaptation** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.39280) | [Project](https://controller-transfer.github.io) |
| 2026 | **When Do Discrete Actions Make Good Continuous Controllers?** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.20429) | [Project](https://iscoyizj.github.io/discrete-action-website/) |
| 2026 | **Memory Without Curation: Learning Multi-Stream Latent Memory for Robot Policies** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.14406) | [Project](https://yilin-wu98.github.io/imprint_website/)<br>[GitHub](https://github.com/amazon-far/imprint) |
| 2026 | **Chronos Policy: Learning Robot Policies on Physical Time** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.13929) | [Project](https://changhaowang.github.io/chronospolicy/)<br>[GitHub](https://github.com/changhaowang/chronos_policy) |
| 2026 | **Robot Learning with Visual Predicted Force** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.04741) | [Project](https://visual-force.github.io)<br>[GitHub](https://github.com/visual-force/visual-force) |
| 2026 | **EyeRobot 2.0: Active Gaze for Precise Manipulation without Wrist Cameras** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.03710) | [Project](https://eyerobot2.github.io)<br>[GitHub](https://github.com/kerrj/eyerobot2) |
| 2026 | **3DWay: Generalizing Robot Manipulation via 3D Consistent Waypoints** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.08224) | [Project](https://ziqin-h.github.io/3DWay/)<br>[GitHub](https://github.com/ziqin-h/3DWay) |
| 2026 | **One Demonstration, Many Objects: Generalizing Manipulation via Local Contact Geometry** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.01938) | — |
| 2026 | **What Matters for Latent Actions in Robot Learning** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.19613) | [Project](https://carldegio.github.io/latent_action.github.io/)<br>[GitHub](https://github.com/XizoB/LAM) |
| 2026 | **Revisiting Open-Loop Execution in Robotics: Toward Reactive, Higher-Performing Policies** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.15938) | — |
| 2026 | **SpeedTuning: Speeding Up Policy Execution with Lightweight Reinforcement Learning** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.09138) | [Project](https://davidyuan.space/speed-tuning/)<br>[GitHub](https://github.com/DaivdYuan/SpeedTuning) |
| 2026 | **Decoupling Intention from Trajectory: A Representational Deduction Framework for World Action Models** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.06994) | — |
| 2026 | **ARGUS: Aligning Robot Scene Geometry Under Shifting Views with Large 3D Vision Models** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.05579) | [Project](https://rsathua.github.io/ARGUS/) |
| 2026 | **INTACT: Isomorphic Intent-to-Action Learning for Search-Free World Models** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.26056) | [Project](https://zju3dv.github.io/INTACT-JEPA/)<br>[GitHub](https://github.com/zju3dv/INTACT-JEPA) |
| 2026 | **KAI: A Kinematic-Aware Interface for Data-Efficient Articulated Object Manipulation** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.24493) | [Project](https://li-yaping.github.io/KAI/) |
| 2026 | **Robots Acquire Manipulation Skills in Seconds from a Single Human Video** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.20033) | — |
| 2026 | **NeuralActuator: Neural Actuation Modeling for Robot Dynamics and External Force Perception** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.11734) | [Project](https://frank-zy-dou.github.io/projects/NeuralActuator/index.html)<br>[GitHub](https://github.com/Frank-ZY-Dou/Dynamics-Modeling) |
| 2026 | **Behavior Uncloning: Distilling Mode Redirection into Policy Weights without Inference-Time Steering** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.29201) | — |
| 2026 | **Human2Any: Human-to-Robot Transfer via Constraint-Aware Compositional Planning** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.28813) | [Project](https://human2any.github.io) |
| 2026 | **Cloak: Zero-Shot Cross-Embodiment Manipulation by Masking the End-Effector from the VLA** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.22836) | — |
| 2026 | 🌟️ **SIM1: Physics-Aligned Simulator as Zero-Shot Data Scaler in Deformable Worlds** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2604.08544) | [GitHub](https://github.com/InternRobotics/SIM1) |
| 2026 | 🌟️ **Scalable Behavior Cloning with Open Data, Training, and Evaluation** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.27375) | [Project](https://abc.bot)<br>[GitHub](https://github.com/amazon-far/abc) |
| 2026 | **Learning Dynamic Rope Manipulation Using Task-Level Iterative Learning Control** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.21302) | [Project](https://flying-knots.github.io)<br>[GitHub](https://github.com/krish-suresh/flying_knots_public) |
| 2026 | **DexImit: Learning Bimanual Dexterous Manipulation from Monocular Human Videos** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.10105) | [Project](https://mujc2021.github.io/deximit/)<br>[GitHub](https://github.com/mujc2021/DexImit-Open) |
| 2025 | **LeJEPA: Provable and Scalable Self-Supervised Learning Without the Heuristics** | [arXiv 2025.11](https://www.alphaxiv.org/abs/2511.08544) | [GitHub](https://github.com/galilai-group/lejepa) |
| 2025 | **Robot Learning from Any Images** | [arXiv 2025.09](https://www.alphaxiv.org/abs/2509.22970) | [Project](https://sihengz02.github.io/RoLA/)<br>[GitHub](https://github.com/sihengz02/RoLA) |
| 2025 | **mindmap: Spatial Memory in Deep Feature Maps for 3D Action Policies** | [arXiv 2025.09](https://www.alphaxiv.org/abs/2509.20297) | — |
| 2025 | **HERMES: Human-to-Robot Embodied Learning from Multi-Source Motion Data for Mobile Dexterous Manipulation** | [arXiv 2025.08](https://www.alphaxiv.org/abs/2508.20085) | [Project](https://gemcollector.github.io/HERMES/) |
| 2025 | 🌟️ **Mobi-$π$: Mobilizing Your Robot Learning Policy** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.23692) | [Project](https://mobipi.github.io/)<br>[GitHub](https://github.com/yjy0625/mobipi) |
| 2025 | 🌟️ **BEHAVIOR Robot Suite: Streamlining Real-World Whole-Body Manipulation for Everyday Household Activities** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.05652) | [Project](https://behavior-robot-suite.github.io/)<br>[GitHub](https://github.com/behavior-robot-suite/brs-algo)<br>[GitHub](https://github.com/behavior-robot-suite/brs-ctrl) |
| 2025 | **Sim-and-Real Co-Training: A Simple Recipe for Vision-Based Robotic Manipulation** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.24361) | [Project](https://co-training.github.io/) |
| 2025 | **FACTR: Force-Attending Curriculum Training for Contact-Rich Policy Learning** | [arXiv 2025](https://www.alphaxiv.org/search?q=FACTR%3A+Force-Attending+Curriculum+Training+for+Contact-Rich+Policy+Learning) | — |
| 2024 | **AnyBimanual: Transferring Unimanual Policy for General Bimanual Manipulation** | [arXiv 2024.12](https://www.alphaxiv.org/abs/2412.06779) | [Project](https://anybimanual.github.io/)<br>[GitHub](https://github.com/Tengbo-Yu/AnyBimanual) |
| 2024 | **RISE: 3D Perception Makes Real-World Robot Imitation Simple and Effective** | [arXiv 2024.12](https://www.alphaxiv.org/abs/2404.12281) | [Project](https://rise-policy.github.io/)<br>[GitHub](https://github.com/rise-policy/RISE) |
| 2024 | **Inference-Time Policy Steering through Human Interactions** | [arXiv 2024.11](https://www.alphaxiv.org/abs/2411.16627) | [Project](https://yanweiw.github.io/itps/)<br>[GitHub](https://github.com/yanweiw/itps) |
| 2024 | **LEGATO: Cross-Embodiment Imitation Using a Grasping Tool** | [arXiv 2024.11](https://www.alphaxiv.org/abs/2411.03682) | [Project](https://ut-hcrl.github.io/LEGATO/)<br>[GitHub](https://github.com/UT-HCRL/LEGATO) |
| 2024 | **ARCap: Collecting High-quality Human Demonstrations for Robot Learning with Augmented Reality Feedback** | [arXiv 2024.10](https://www.alphaxiv.org/abs/2410.08464) | [Project](https://tml.stanford.edu/ARCap/)<br>[GitHub](https://github.com/Ericcsr/ARCap) |
| 2024 | 🌟️ **Scaling Proprioceptive-Visual Learning with Heterogeneous Pre-trained Transformers** | [arXiv 2024.09](https://www.alphaxiv.org/abs/2409.20537) | [GitHub](https://github.com/liruiw/HPT) |
| 2024 | 🌟️ **Neural MP: A Generalist Neural Motion Planner** | [arXiv 2024.09](https://www.alphaxiv.org/abs/2409.05864) | [Project](https://mihdalal.github.io/neuralmotionplanner/)<br>[GitHub](https://github.com/mihdalal/neuralmotionplanner) |
| 2024 | 🌟️ **Scaling Cross-Embodied Learning: One Policy for Manipulation, Navigation, Locomotion and Aviation** | [arXiv 2024.08](https://www.alphaxiv.org/abs/2408.11812) | [GitHub](https://github.com/rail-berkeley/crossformer) |
| 2024 | **A Comparison of Imitation Learning Algorithms for Bimanual Manipulation** | [arXiv 2024.08](https://www.alphaxiv.org/abs/2408.06536) | [Project](https://bimanual-imitation.github.io/)<br>[GitHub](https://github.com/ir-lab/bimanual-imitation) |
| 2024 | **PerAct2: Benchmarking and Learning for Robotic Bimanual Manipulation Tasks** | [arXiv 2024.07](https://www.alphaxiv.org/abs/2407.00278) | [Project](https://bimanual.github.io)<br>[GitHub](https://github.com/markusgrotz/peract_bimanual) |
| 2024 | 🌟️🌟️ **ALOHA 2: An Enhanced Low-Cost Hardware for Bimanual Teleoperation** | [arXiv 2024.05](https://www.alphaxiv.org/abs/2405.02292) | [GitHub](https://github.com/google-deepmind/aloha_sim) |
| 2024 | **Vid2Robot: End-to-end Video-conditioned Policy Learning with Cross-Attention Transformers** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.12943) | [Project](https://vid2robot.github.io) |
| 2024 | 🌟️🌟️ **Mobile ALOHA: Learning Bimanual Mobile Manipulation with Low-Cost Whole-Body Teleoperation** | [arXiv 2024.01](https://www.alphaxiv.org/abs/2401.02117) | [Project](https://mobile-aloha.github.io)<br>[GitHub](https://github.com/MarkFzp/mobile-aloha)<br>[GitHub](https://github.com/MarkFzp/act-plus-plus) |
| 2024 | **RVT: Robotic View Transformer for 3D Object Manipulation** | [arXiv 2024](https://www.alphaxiv.org/search?q=RVT%3A+Robotic+View+Transformer+for+3D+Object+Manipulation) | [Project](https://robotic-view-transformer.github.io/)<br>[GitHub](https://github.com/NVlabs/RVT) |
| 2024 | **RoboAgent: Generalization and Efficiency in Robot Manipulation via Semantic Augmentations and Action Chunking** | [arXiv 2024](https://www.alphaxiv.org/search?q=RoboAgent%3A+Generalization+and+Efficiency+in+Robot+Manipulation+via+Semantic+Augmentations+and+Action+Chunking) | [Project](https://robopen.github.io)<br>[GitHub](https://github.com/robopen/roboagent) |
| 2024 | **BAKU: An Efficient Transformer for Multi-Task Policy Learning** | [arXiv 2024](https://www.alphaxiv.org/search?q=BAKU%3A+An+Efficient+Transformer+for+Multi-Task+Policy+Learning) | [Project](https://baku-robot.github.io/)<br>[GitHub](https://github.com/siddhanthaldar/BAKU) |
| 2023 | 🌟️ **On Bringing Robots Home** | [arXiv 2023.11](https://www.alphaxiv.org/abs/2311.16098) | [Project](https://dobb-e.com)<br>[GitHub](https://github.com/notmahi/dobb-e) |
| 2023 | **Finite Scalar Quantization: VQ-VAE Made Simple** | [arXiv 2023.09](https://www.alphaxiv.org/abs/2309.15505) | [GitHub](https://github.com/google-research/google-research/tree/master/fsq) |
| 2023 | **GNFactor: Multi-Task Real Robot Learning with Generalizable Neural Feature Fields** | [arXiv 2023.08](https://www.alphaxiv.org/abs/2308.16891) | [Project](https://yanjieze.com/GNFactor/)<br>[GitHub](https://github.com/YanjieZe/GNFactor) |
| 2023 | 🌟️🌟️ **Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware** | [arXiv 2023.04](https://www.alphaxiv.org/abs/2304.13705) | [Project](https://tonyzhaozh.github.io/aloha/)<br>[GitHub](https://github.com/tonyzhaozh/act) |
| 2023 | 🌟️ **MimicPlay: Long-Horizon Imitation Learning by Watching Human Play** | [arXiv 2023.02](https://www.alphaxiv.org/abs/2302.12422) | [Project](https://mimic-play.github.io)<br>[GitHub](https://github.com/j96w/MimicPlay) |
| 2023 | **Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware (ACT)** | [arXiv 2023](https://www.alphaxiv.org/search?q=Learning+Fine-Grained+Bimanual+Manipulation+with+Low-Cost+Hardware+(ACT)) | [Project](https://tonyzhaozh.github.io/aloha/)<br>[GitHub](https://github.com/tonyzhaozh/act) |
| 2023 | 🌟️🌟️ **ALOHA: A Low-Cost Hardware System for Bimanual Teleoperation** | [arXiv 2023](https://www.alphaxiv.org/abs/2304.13705) | [Project](https://tonyzhaozh.github.io/aloha/)<br>[GitHub](https://github.com/tonyzhaozh/aloha) |
| 2022 | 🌟️ **Perceiver-Actor: A Multi-Task Transformer for Robotic Manipulation** | [arXiv 2022.09](https://www.alphaxiv.org/abs/2209.05451) | [Project](https://peract.github.io/)<br>[GitHub](https://github.com/peract/peract) |
| 2022 | **Closed-Loop Next-Best-View Planning for Target-Driven Grasping** | [arXiv 2022.07](https://www.alphaxiv.org/abs/2207.10543) | [GitHub](https://github.com/ethz-asl/active_grasp) |
| 2022 | 🌟️ **Behavior Transformers: Cloning $k$ modes with one stone** | [arXiv 2022.06](https://www.alphaxiv.org/abs/2206.11251) | [Project](https://mahis.life/bet/)<br>[GitHub](https://github.com/notmahi/bet) |
| 2022 | **R3M: A Universal Visual Representation for Robot Manipulation** | [arXiv 2022](https://www.alphaxiv.org/abs/2203.12601) | [GitHub](https://github.com/facebookresearch/r3m) |
| 2021 | 🌟️ **Implicit Behavioral Cloning** | [arXiv 2021.09](https://www.alphaxiv.org/abs/2109.00137) | [Project](https://implicitbc.github.io/)<br>[GitHub](https://github.com/google-research/ibc)<br>[GitHub](https://github.com/kevinzakka/ibc) |
| 2021 | 🌟️🌟️ **What Matters in Learning from Offline Human Demonstrations for Robot Manipulation** | [arXiv 2021.08](https://www.alphaxiv.org/abs/2108.03298) | [Project](https://robomimic.github.io/study/)<br>[GitHub](https://github.com/ARISE-Initiative/robomimic) |
| 2021 | **BC-Z: Zero-Shot Task Generalization with Robotic Imitation Learning** | [arXiv 2021](https://www.alphaxiv.org/search?q=BC-Z%3A+Zero-Shot+Task+Generalization+with+Robotic+Imitation+Learning) | — |
| 2020 | **Transporter Networks: Rearranging the Visual World for Robotic Manipulation** | [arXiv 2020.10](https://www.alphaxiv.org/abs/2010.14406) | [Project](https://transporternets.github.io)<br>[GitHub](https://github.com/google-research/ravens) |
| 2017 | **Neural Discrete Representation Learning** | [arXiv 2017.11](https://www.alphaxiv.org/abs/1711.00937) | [Implementation](https://github.com/1Konny/VQ-VAE) |
| 2011 | **DAgger: A Reduction of Imitation Learning and Structured Prediction to No-Regret Online Learning** | [arXiv 2011](https://www.alphaxiv.org/search?q=DAgger%3A+A+Reduction+of+Imitation+Learning+and+Structured+Prediction+to+No-Regret+Online+Learning) | — |
|  |  |  | [Back to top ↑](#table-of-contents) |

## 1.4 Real2Sim

| Year | Title | Paper | github |
|:----:|-------|-------|--------|
| 2026 | **RoboExpand: A Real2Sim2Real Data Engine with Agentic Reconstruction and Multi-View Video Generation** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.36418) | [Project](https://roboexpand.github.io)<br>[GitHub](https://github.com/RoboExpand/RoboExpand) |
| 2026 | **Real2SimLab: A Unified Platform for Real-to-Simulation Transfer** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.34849) | [Project](https://real2simhub.github.io)<br>[GitHub](https://github.com/Real2SimHub/Real2SimLab) |
| 2026 | **Real2Worlds2Real: Scaling Self-Improving Agentic Real2Sim2Real for Robot Manipulation** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.31098) | [Project](https://real2worlds2real.github.io)<br>[GitHub](https://github.com/real2worlds2real/real2worlds2real) |
| 2026 | **RoboSimStudio: An Interactive Toolkit for Human and Agent Rapid Real2Sim of Robot Manipulation Tasks** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.18835) | [Project](https://robosimstudio.github.io)<br>[GitHub](https://github.com/robosimstudio/robosimstudio) |
| 2026 | **YUBI-Real2Sim: 3DGS Scene Verification for Reliable Policy Evaluation** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.17521) | [Project](https://research.airoa.io/publications/yubi-real2sim/)<br>[GitHub](https://github.com/airoa-org/yubi-real2sim) |
| 2026 | **ActiveAlign: Aligning Egocentric Manipulation via Active Perception** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.36859) | — |
| 2026 | **RoboRender: Robot-Oriented Video Generation for Visual Sim-to-Real Transfer** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.09254) | [Project](https://robo-render.github.io)<br>[GitHub](https://github.com/robo-render/RoboRender-Video-Model) |
| 2026 | **Reconstruct, Practice, Go Real: Guided Self-Improvement for Embodied Agents** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.02204) | [Project](https://rpg-robot.github.io) |
| 2026 | **Agentic Real2Sim: Physics-based World Modeling with Vision-Language Agents** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.19190) | [Project](https://agentic-real2sim.github.io)<br>[GitHub](https://github.com/agentic-real2sim/agentic_real2sim) |
| 2026 | **RoboSnap: One-Shot Real-to-Sim Scene Generation for Generalizable Robot Learning and Evaluation** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.06699) | [Project](https://robosnap.github.io)<br>[GitHub](https://github.com/robosnap/robosnap) |
| 2026 | **Zero-Shot Sim-to-Real Robot Learning: A Dexterous Manipulation Study on Reactive Catching** | [arXiv 2026.05](https://www.alphaxiv.org/abs/2605.09789) | — |
| 2026 | **GaussianDream: A Feed-Forward 3D Gaussian World Model for Robotic Manipulation** | [arXiv 2026.05](https://www.alphaxiv.org/abs/2605.20752) | [GitHub](https://github.com/TuojingAI/GaussianDream) |
| 2026 | **GS-Playground: A High-Throughput Photorealistic Simulator for Vision-Informed Robot Learning** | [arXiv 2026.04](https://www.alphaxiv.org/abs/2604.25459) | [Project](https://gsplayground.github.io)<br>[GitHub](https://github.com/TuojingAI/GaussianDream) |
| 2026 | **GaussTwin: Unified Simulation and Correction with Gaussian Splatting for Robotic Digital Twins** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.05108) | [Project](https://6cyc6.github.io/gstwin/)<br>[GitHub](https://github.com/6cyc6/gausstwin) |
| 2026 | **D-REX: Differentiable Real-to-Sim-to-Real Engine for Learning Dexterous Grasping** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.01151) | [Project](https://louhz.github.io/drex.github.io/)<br>[GitHub](https://github.com/louhz/D-rex) |
| 2026 | **Squint: Fast Visual Reinforcement Learning for Sim-to-Real Robotics** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.21203) | [Project](https://aalmuzairee.github.io/squint/)<br>[GitHub](https://github.com/aalmuzairee/squint) |
| 2026 | **SoMA: A Real-to-Sim Neural Simulator for Robotic Soft-body Manipulation** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.02402) | [Project](https://city-super.github.io/SoMA/)<br>[GitHub](https://github.com/Wrioste/SoMA) |
| 2025 | 🌟️ **PolaRiS: Scalable Real-to-Sim Evaluations for Generalist Robot Policies** | [arXiv 2025.12](https://www.alphaxiv.org/abs/2512.16881) | [Project](https://polaris-evals.github.io/)<br>[GitHub](https://github.com/arhanjain/polaris)<br>[GitHub](https://github.com/arhanjain/sim-evals) |
| 2025 | 🌟️ **Real-to-Sim Robot Policy Evaluation with Gaussian Splatting Simulation of Soft-Body Interactions** | [arXiv 2025.11](https://www.alphaxiv.org/abs/2511.04665) | [Project](https://real2sim-eval.github.io/)<br>[GitHub](https://github.com/kywind/real2sim-eval) |
| 2025 | 🌟️ **GSWorld: Closed-Loop Photo-Realistic Simulation Suite for Robotic Manipulation** | [arXiv 2025.10](https://www.alphaxiv.org/abs/2510.20813) | [Project](https://3dgsworld.github.io/)<br>[GitHub](https://github.com/luccachiang/GSWorld) |
| 2025 | 🌟️ **Manipulation as in Simulation: Enabling Accurate Geometry Perception in Robots** | [arXiv 2025.09](https://www.alphaxiv.org/abs/2509.02530) | [Project](https://manipulation-as-in-simulation.github.io/)<br>[GitHub](https://github.com/ByteDance-Seed/manip-as-in-sim-suite) |
| 2025 | 🌟️ **Real2Render2Real: Scaling Robot Data Without Dynamics Simulation or Robot Hardware** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.09601) | [Project](https://real2render2real.com)<br>[GitHub](https://github.com/uynitsuj/real2render2real) |
| 2025 | **Real-is-Sim: Bridging the Sim-to-Real Gap with a Dynamic Digital Twin** | [arXiv 2025.04](https://www.alphaxiv.org/abs/2504.03597) | [Project](https://real-is-sim.github.io) |
| 2025 | **DRAWER: Digital Reconstruction and Articulation With Environment Realism** | [arXiv 2025.04](https://www.alphaxiv.org/abs/2504.15278) | [Project](https://drawer-art.github.io/)<br>[GitHub](https://github.com/xiahongchi/DRAWER) |
| 2025 | 🌟️ **PhysTwin: Physics-Informed Reconstruction and Simulation of Deformable Objects from Videos** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.17973) | [Project](https://jianghanxiao.github.io/phystwin-web/)<br>[GitHub](https://github.com/Jianghanxiao/PhysTwin) |
| 2025 | **ReBot: Scaling Robot Learning with Real-to-Sim-to-Real Robotic Video Synthesis** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.14526) | [Project](https://yuffish.github.io/rebot/)<br>[GitHub](https://github.com/yuffish/rebot) |
| 2025 | **Persistent Object Gaussian Splat (POGS) for Tracking Human and Robot Manipulation of Irregularly Shaped Objects** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.05189) | [Project](https://berkeleyautomation.github.io/POGS/)<br>[GitHub](https://github.com/uynitsuj/POGS) |
| 2025 | 🌟️ **Scalable Real2Sim: Physics-Aware Asset Generation Via Robotic Pick-and-Place Setups** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.00370) | [Project](https://scalable-real2sim.github.io/)<br>[GitHub](https://github.com/nepfaff/scalable-real2sim) |
| 2025 | **Re$^3$Sim: Generating High-Fidelity Simulation Data via 3D-Photorealistic Real-to-Sim for Robotic Manipulation** | [arXiv 2025.02](https://www.alphaxiv.org/abs/2502.08645) | [Project](https://re3sim.github.io/)<br>[GitHub](https://github.com/InternRobotics/Re3Sim) |
| 2024 | **One-Shot Real-to-Sim via End-to-End Differentiable Simulation and Rendering** | [arXiv 2024.12](https://www.alphaxiv.org/abs/2412.00259) | [Project](https://tianyi20.github.io/rigid-world-model.github.io/)<br>[GitHub](https://github.com/yifanzhu95/RigidWorldModel) |
| 2024 | **RoboGSim: A Real2Sim2Real Robotic Gaussian Splatting Simulator** | [arXiv 2024.11](https://www.alphaxiv.org/abs/2411.11839) | [Project](https://robogsim.github.io/) |
| 2024 | 🌟️ **Differentiable Robot Rendering** | [arXiv 2024.10](https://www.alphaxiv.org/abs/2410.13851) | [Project](https://drrobot.cs.columbia.edu/)<br>[GitHub](https://github.com/cvlab-columbia/drrobot) |
| 2024 | **SplatSim: Zero-Shot Sim2Real Transfer of RGB Manipulation Policies Using Gaussian Splatting** | [arXiv 2024.09](https://www.alphaxiv.org/abs/2409.10161) | [Project](https://splatsim.github.io)<br>[GitHub](https://github.com/qureshinomaan/SplatSim) |
| 2024 | **GraspSplats: Efficient Manipulation with 3D Feature Splatting** | [arXiv 2024.09](https://www.alphaxiv.org/abs/2409.02084) | [Project](https://graspsplats.github.io/)<br>[GitHub](https://github.com/jimazeyu/GraspSplats) |
| 2024 | **IRASim: A Fine-Grained World Model for Robot Manipulation** | [arXiv 2024.06](https://www.alphaxiv.org/abs/2406.14540) | [Project](https://gen-irasim.github.io)<br>[GitHub](https://github.com/bytedance/IRASim) |
| 2024 | 🌟️ **Physically Embodied Gaussian Splatting: A Visually Learnt and Physically Grounded 3D Representation for Robotics** | [arXiv 2024.06](https://www.alphaxiv.org/abs/2406.10788v1) | [Project](https://embodied-gaussians.github.io/)<br>[GitHub](https://github.com/rai-opensource/embodied_gaussians) |
| 2024 | **Splat-MOVER: Multi-Stage, Open-Vocabulary Robotic Manipulation via Editable Gaussian Splatting** | [arXiv 2024.05](https://www.alphaxiv.org/abs/2405.04378) | [Project](https://splatmover.github.io)<br>[GitHub](https://github.com/StanfordMSL/Splat-MOVER) |
| 2024 | 🌟️ **ManiGaussian: Dynamic Gaussian Splatting for Multi-task Robotic Manipulation** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.08321) | [Project](https://guanxinglu.github.io/ManiGaussian/)<br>[GitHub](https://github.com/GuanxingLu/ManiGaussian) |
| 2024 | 🌟️ **RialTo: Reconciling Reality Through Simulation** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.03949) | [Project](https://real-to-sim-to-real.github.io/RialTo/)<br>[GitHub](https://github.com/real-to-sim-to-real/RialToPolicyLearning) |
| 2023 | **D$^3$Fields: Dynamic 3D Descriptor Fields for Zero-Shot Generalizable Rearrangement** | [arXiv 2023.09](https://www.alphaxiv.org/abs/2309.16118) | [Project](https://robopil.github.io/d3fields/)<br>[GitHub](https://github.com/WangYixuan12/d3fields) |
| 2023 | **IndustReal: Transferring Contact-Rich Assembly Tasks from Simulation to Reality** | [arXiv 2023.05](https://www.alphaxiv.org/abs/2305.17110) | [GitHub](https://github.com/NVLabs/industreallib) |
| 2023 | **Sim2Real$^2$: Actively Building Explicit Physics Model for Precise Articulated Object Manipulation** | [arXiv 2023.02](https://www.alphaxiv.org/abs/2302.10693) | [Project](https://ttimelord.github.io/Sim2Real2-site/)<br>[GitHub](https://github.com/TTimelord/Sim2Real2) |
| 2022 | **A Real2Sim2Real Method for Robust Object Grasping with Neural Surface Reconstruction** | [arXiv 2022.10](https://www.alphaxiv.org/abs/2210.02685) | — |
|  |  |  | [Back to top ↑](#table-of-contents) |

## 1.5 Policy-Based — Diffusion / Flow

| Year | Title | Paper | github |
|:----:|-------|-------|--------|
| 2026 | **World Motion Models: Flexible Sequence Modeling of SE(3) Trajectories** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.01742) | [Project](https://jiahuilei.com/projects/wmm/)<br>[GitHub](https://github.com/JiahuiLei/WorldMotionModels) |
| 2026 | **B-spline Policy: Accelerating Manipulation Policies via B-spline Action Representations** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.09648) | [Project](https://b-spline-policy.github.io)<br>[GitHub](https://github.com/B-spline-policy/bspline-policy) |
| 2026 | **Behavior Prompting Policy Demonstrations as Prompts for Manipulation** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2606.30457) | [Project](https://behavior-prompting.github.io/)<br>[GitHub](https://github.com/real-stanford/behavior_prompting) |
| 2026 | 🌟️ **StarVLA: A Lego-like Codebase for Vision-Language-Action Model Developing** | [arXiv 2026.04](https://www.alphaxiv.org/abs/2604.05014) | [Project](https://starvla.github.io/)<br>[GitHub](https://github.com/starVLA/starVLA) |
| 2026 | **HoMMI: Learning Whole-Body Mobile Manipulation from Human Demonstrations** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.03243) | [Project](https://hommi-robot.github.io)<br>[GitHub](https://github.com/xxm19/hommi) |
| 2026 | **Abstracting Robot Manipulation Skills via Mixture-of-Experts Diffusion Policies** | [arXiv 2026.01](https://www.alphaxiv.org/abs/2601.21251) | — |
| 2025 | **Much Ado About Noising: Dispelling the Myths of Generative Robotic Control** | [arXiv 2025.12](https://www.alphaxiv.org/abs/2512.01809) | [Project](https://simchowitzlabpublic.github.io/much-ado-about-noising-project/)<br>[GitHub](https://github.com/simchowitzlabpublic/much-ado-about-noising) |
| 2025 | **ACG: Action Coherence Guidance for Flow-Based VLA Models** | [arXiv 2025.10](https://www.alphaxiv.org/abs/2510.22201) | [Project](https://davian-robotics.github.io/ACG/)<br>[GitHub](https://github.com/DAVIAN-Robotics/ACG) |
| 2025 | **NovaFlow: Zero-Shot Manipulation via Actionable Flow from Generated Videos** | [arXiv 2025.10](https://www.alphaxiv.org/abs/2510.08568) | [Project](https://novaflow.lhy.xyz/)<br>[GitHub](https://github.com/rai-opensource/NovaFlow) |
| 2025 | **ManiFlow: A General Robot Manipulation Policy via Consistency Flow Training** | [arXiv 2025.09](https://www.alphaxiv.org/abs/2509.01819) | [Project](https://maniflow-policy.github.io/)<br>[GitHub](https://github.com/geyan21/ManiFlow_Policy) |
| 2025 | **VFP: Variational Flow-Matching Policy for Multi-Modal Robot Manipulation** | [arXiv 2025.08](https://www.alphaxiv.org/abs/2508.01622) | — |
| 2025 | **Flow Matching Policy Gradients** | [arXiv 2025.07](https://www.alphaxiv.org/abs/2507.21053) | [Project](https://flowreinforce.github.io)<br>[GitHub](https://github.com/akanazawa/fpo) |
| 2025 | 🌟️ **Reinforcement Learning with Action Chunking** | [arXiv 2025.07](https://www.alphaxiv.org/abs/2507.07969) | [Project](https://colinqiyangli.github.io/qc/)<br>[GitHub](https://github.com/ColinQiyangLi/qc) |
| 2025 | 🌟️ **A Careful Examination of Large Behavior Models for Multitask Dexterous Manipulation** | [arXiv 2025.07](https://www.alphaxiv.org/abs/2507.05331) | [Project](https://toyotaresearchinstitute.github.io/lbm1/)<br>[GitHub](https://github.com/lucidrains/TRI-LBM)<br>[GitHub](https://github.com/ToyotaResearchInstitute/lbm_eval) |
| 2025 | **Steering Your Diffusion Policy with Latent Space Reinforcement Learning** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.15799) | [Project](https://diffusion-steering.github.io)<br>[GitHub](https://github.com/nakamotoo/dsrl_pi0) |
| 2025 | **Vision in Action: Learning Active Perception from Human Demonstrations** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.15666) | [GitHub](https://github.com/haoyu-x/vision-in-action) |
| 2025 | **ReinFlow: Fine-tuning Flow Matching Policy with Online Reinforcement Learning** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.22094) | [Project](https://reinflow.github.io/)<br>[GitHub](https://github.com/ReinFlow/ReinFlow) |
| 2025 | **Streaming Flow Policy: Simplifying diffusion/flow-matching policies by treating action trajectories as flow trajectories** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.21851) | [Project](https://streaming-flow-policy.github.io/)<br>[GitHub](https://github.com/siddancha/streaming-flow-policy) |
| 2025 | **Reactive Diffusion Policy: Slow-Fast Visual-Tactile Policy Learning for Contact-Rich Manipulation** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.02881) | [Project](https://reactive-diffusion-policy.github.io)<br>[GitHub](https://github.com/xiaoxiaoxh/reactive_diffusion_policy) |
| 2025 | **DemoGen: Synthetic Demonstration Generation for Data-Efficient Visuomotor Policy Learning** | [arXiv 2025.02](https://www.alphaxiv.org/abs/2502.16932) | [Project](https://demo-generation.github.io)<br>[GitHub](https://github.com/TEA-Lab/DemoGen) |
| 2025 | **Flow Q-Learning** | [arXiv 2025.02](https://www.alphaxiv.org/abs/2502.02538) | [Project](https://seohong.me/projects/fql/)<br>[GitHub](https://github.com/seohongpark/fql) |
| 2025 | **FlowPolicy: Fast and Robust 3D Flow-Based Policy via Consistency Flow Matching** | [arXiv 2025](https://www.alphaxiv.org/search?q=FlowPolicy%3A+Fast+and+Robust+3D+Flow-Based+Policy+via+Consistency+Flow+Matching) | [GitHub](https://github.com/zql-kk/FlowPolicy) |
| 2025 | **Spherical Diffusion Policy** | [arXiv 2025](https://www.alphaxiv.org/search?q=Spherical+Diffusion+Policy) | [GitHub](https://github.com/amazon-science/Spherical_Diffusion_Policy) |
| 2025 | 🌟️ **Improved 3D Diffusion Policy (iDP3)** | [arXiv 2025](https://www.alphaxiv.org/search?q=Improved+3D+Diffusion+Policy+(iDP3)) | [GitHub](https://github.com/YanjieZe/Improved-3D-Diffusion-Policy) |
| 2024–2025 | **π0 / π0-FAST / π0.5** | [arXiv 2024](https://www.alphaxiv.org/search?q=%CF%800+%2F+%CF%800-FAST+%2F+%CF%800.5) | [GitHub](https://github.com/Physical-Intelligence/openpi) |
| 2024 | **Efficient Diffusion Transformer Policies with Mixture of Expert Denoisers for Multitask Learning** | [arXiv 2024.12](https://www.alphaxiv.org/abs/2412.12953) | [GitHub](https://github.com/Fanqi-Lin/Data-Scaling-Laws) |
| 2024 | 🌟️ **RDT-1B: A Diffusion Foundation Model for Bimanual Manipulation** | [arXiv 2024.10](https://www.alphaxiv.org/abs/2410.07864) | [Project](https://rdt-robotics.github.io/rdt-robotics/)<br>[GitHub](https://github.com/thu-ml/RoboticsDiffusionTransformer) |
| 2024 | 🌟️ **Data Scaling Laws in Imitation Learning for Robotic Manipulation** | [arXiv 2024.10](https://www.alphaxiv.org/abs/2410.18647) | [Project](https://data-scaling-laws.github.io/)<br>[GitHub](https://github.com/thu-ml/RoboticsDiffusionTransformer) |
| 2024 | **Affordance-based Robot Manipulation with Flow Matching** | [arXiv 2024.09](https://www.alphaxiv.org/abs/2409.01083) | [GitHub](https://github.com/HRI-EU/flow-matching-policy) |
| 2024 | 🌟️ **Diffusion Policy Policy Optimization** | [arXiv 2024.09](https://www.alphaxiv.org/abs/2409.00588) | [Project](https://diffusion-ppo.github.io)<br>[GitHub](https://github.com/irom-princeton/dppo) |
| 2024 | **Equivariant Diffusion Policy** | [arXiv 2024.07](https://www.alphaxiv.org/abs/2407.01812) | [Project](https://equidiff.github.io)<br>[GitHub](https://github.com/pointW/equidiff) |
| 2024 | 🌟️ **Diffusion Forcing: Next-token Prediction Meets Full-Sequence Diffusion** | [arXiv 2024.07](https://www.alphaxiv.org/abs/2407.01392) | [Project](https://www.boyuan.space/diffusion-forcing/)<br>[GitHub](https://github.com/buoyancy99/diffusion-forcing) |
| 2024 | **CleanDiffuser: An Easy-to-use Modularized Library for Diffusion Models in Decision Making** | [arXiv 2024.06](https://www.alphaxiv.org/abs/2406.09509) | [Project](https://cleandiffuserteam.github.io/CleanDiffuserDocs/)<br>[GitHub](https://github.com/CleanDiffuserTeam/CleanDiffuser) |
| 2024 | 🌟️ **3D Diffusion Policy: Generalizable Visuomotor Policy Learning via Simple 3D Representations** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.03954) | [Project](https://3d-diffusion-policy.github.io)<br>[GitHub](https://github.com/YanjieZe/3D-Diffusion-Policy) |
| 2024 | 🌟️ **VQ-BeT: Behavior Generation with Latent Actions** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.03181) | [Project](https://sjlee.cc/vq-bet/)<br>[GitHub](https://github.com/jayLEE0301/vq_bet_official) |
| 2024 | **Behavior Generation with Latent Actions** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.03181) | [Project](https://sjlee.cc/vq-bet/)<br>[GitHub](https://github.com/jayLEE0301/vq_bet_official) |
| 2024 | 🌟️ **Universal Manipulation Interface: In-The-Wild Robot Teaching Without In-The-Wild Robots** | [arXiv 2024.02](https://www.alphaxiv.org/abs/2402.10329) | [Project](https://umi-gripper.github.io)<br>[GitHub](https://github.com/real-stanford/universal_manipulation_interface) |
| 2024 | **EquiBot: SIM(3)-Equivariant Diffusion Policy** | [arXiv 2024](https://www.alphaxiv.org/abs/2407.01479) | [Project](https://equi-bot.github.io)<br>[GitHub](https://github.com/yjy0625/equibot) |
| 2024 | **Hierarchical Diffusion Policy for Multi-Task Robotic Manipulation** | [arXiv 2024](https://www.alphaxiv.org/search?q=Hierarchical+Diffusion+Policy+for+Multi-Task+Robotic+Manipulation) | [Project](https://yusufma03.github.io/projects/hdp/)<br>[GitHub](https://github.com/dyson-ai/hdp) |
| 2024 | **Consistency Policy: Accelerated Visuomotor Policies via Consistency Distillation** | [arXiv 2024](https://www.alphaxiv.org/search?q=Consistency+Policy%3A+Accelerated+Visuomotor+Policies+via+Consistency+Distillation) | [Project](https://consistency-policy.github.io/)<br>[GitHub](https://github.com/Aaditya-Prasad/Consistency-Policy) |
| 2024 | 🌟️ **Octo: An Open-Source Generalist Robot Policy** | [arXiv 2024](https://www.alphaxiv.org/search?q=Octo%3A+An+Open-Source+Generalist+Robot+Policy) | [GitHub](https://github.com/octo-models/octo) |
| 2023 | **Diffusion Reward: Learning Rewards via Conditional Video Diffusion** | [arXiv 2023.12](https://www.alphaxiv.org/abs/2312.14134) | [Project](https://diffusion-reward.github.io/)<br>[GitHub](https://github.com/TEA-Lab/diffusion_reward) |
| 2023 | **Motion Planning Diffusion: Learning and Planning of Robot Motions with Diffusion Models** | [arXiv 2023.08](https://www.alphaxiv.org/abs/2308.01557) | — |
| 2023 | **Scaling Up and Distilling Down: Language-Guided Robot Skill Acquisition** | [arXiv 2023.07](https://www.alphaxiv.org/abs/2307.14535) | [Project](https://www.cs.columbia.edu/~huy/scalingup/)<br>[GitHub](https://github.com/real-stanford/scalingup) |
| 2023 | 🌟️ **Goal-Conditioned Imitation Learning using Score-based Diffusion Policies** | [arXiv 2023.04](https://www.alphaxiv.org/abs/2304.02532) | [Project](https://intuitive-robots.github.io/beso-website/)<br>[GitHub](https://github.com/intuitive-robots/beso) |
| 2023 | 🌟️ **Diffusion Policy: Visuomotor Policy Learning via Action Diffusion** | [arXiv 2023.03](https://www.alphaxiv.org/abs/2303.04137) | [Project](https://diffusion-policy.cs.columbia.edu/)<br>[GitHub](https://github.com/real-stanford/diffusion_policy) |
| 2023 | **Imitating Human Behaviour with Diffusion Models** | [arXiv 2023.01](https://www.alphaxiv.org/abs/2301.10677) | [GitHub](https://github.com/microsoft/Imitating-Human-Behaviour-w-Diffusion) |
| 2022 | **Flow Matching for Generative Modeling** | [arXiv 2022.10](https://www.alphaxiv.org/abs/2210.02747) | — |
| 2022 | **SE(3)-DiffusionFields: Learning smooth cost functions for joint grasp and motion optimization through diffusion** | [arXiv 2022.09](https://www.alphaxiv.org/abs/2209.03855) | [GitHub](https://github.com/robotgradient/grasp_diffusion) |
| 2022 | **Planning with Diffusion for Flexible Behavior Synthesis** | [arXiv 2022.05](https://www.alphaxiv.org/abs/2205.09991) | [Project](https://diffusion-planning.github.io/)<br>[GitHub](https://github.com/jannerm/diffuser) |
| 2022 | **Diffuser: Diffusion Models for Offline Reinforcement Learning** | [arXiv 2022](https://www.alphaxiv.org/search?q=Diffuser%3A+Diffusion+Models+for+Offline+Reinforcement+Learning) | [Project](https://diffusion-planning.github.io)<br>[GitHub](https://github.com/jannerm/diffuser) |
| 2022 | **Diffusion-QL: Diffusion Policies as an Expressive Policy Class for Offline Reinforcement Learning** | [arXiv 2022](https://www.alphaxiv.org/search?q=Diffusion-QL%3A+Diffusion+Policies+as+an+Expressive+Policy+Class+for+Offline+Reinforcement+Learning) | [GitHub](https://github.com/Zhendong-Wang/Diffusion-Policies-for-Offline-RL) |
|  |  |  | [Back to top ↑](#table-of-contents) |

## 1.6 Foundation Models — VLA

### 1.6.1 VLA + Action Expert

| Year | Title | Paper | github |
|:----:|-------|-------|--------|
| 2026 | **VLA-Precision: Asymmetric Co-Bootstrapping for Efficient Real-World Online RL of Vision-Language-Action Models** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.04355) | [Project](https://vla-precision.github.io)<br>[GitHub](https://github.com/scy-v/VLA-Precision) |
| 2026 | **FlashVLA: Streaming Action Decoding for Fast and Asynchronous VLA Inference** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.27384) | [Project](https://z-lab.ai/projects/flashvla/)<br>[GitHub](https://github.com/z-lab/flashvla) |
| 2026 | **ForeTime-VLA: Causal Future-Token Distillation from a World Action Model for Conveyor-Belt Manipulation** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.20735) | — |
| 2026 | **TurboVLA: Real-Time Vision-Language-Action Model at 32 Hz on an RTX 4090 with ＜1 GB VRAM** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.27205) | [Project](https://h-embodvis.github.io/TurboVLA/)<br>[GitHub](https://github.com/H-EmbodVis/TurboVLA) |
| 2026 | **Never Too Late for Force: Accelerating VLA Post-Training with Reactive Force Injection** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.14236) | [Project](https://lift-policy.github.io/)<br>[GitHub](https://github.com/y-wng/LIFT) |
| 2026 | **Hy-Embodied-0.5-VLA: From Vision-Language-Action Models to a Real-World Robot Learning Stack** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2606.14409) | [GitHub](https://github.com/Tencent-Hunyuan/Hy-Embodied-0.5-VLA) |
| 2026 | 🌟️ **InternVLA-A1.5: Unifying Understanding, Latent Foresight, and Action for Compositional Generalization** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.04988) | [GitHub](https://github.com/InternRobotics/InternVLA-A-series) |
| 2026 | **MolmoMotion: Forecasting Point Trajectories in 3D with Language Instruction** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.18558) | [Project](https://allenai.org/blog/molmo-motion)<br>[GitHub](https://github.com/allenai/molmo-motion) |
| 2026 | 🌟️ **MolmoAct2: Action Reasoning Models for Real-world Deployment** | [arXiv 2026.05](https://www.alphaxiv.org/abs/2605.02881) | [Project](https://allenai.org/blog/molmoact2)<br>[GitHub](https://github.com/allenai/molmoact2) |
| 2026 | **χ0: Resource-Aware Robust Manipulation via Taming Distributional Inconsistencies** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.09021) | [GitHub](https://github.com/OpenDriveLab/kai0) |
| 2026 | **WholeBodyVLA** | [arXiv 2026](https://www.alphaxiv.org/search?q=WholeBodyVLA) | [GitHub](https://github.com/OpenDriveLab/WholebodyVLA) |
| 2025 | 🌟️ **GR-RL: Going Dexterous and Precise for Long-Horizon Robotic Manipulation** | [arXiv 2025.12](https://www.alphaxiv.org/abs/2512.01801) | [Project](https://seed.bytedance.com/en/gr_rl) |
| 2025 | **Running VLAs at Real-time Speed** | [arXiv 2025.10](https://www.alphaxiv.org/abs/2510.26742) | [GitHub](https://github.com/dexmal/realtime-vla) |
| 2025 | **RynnVLA-001: Using Human Demonstrations to Improve Robot Manipulation** | [arXiv 2025.09](https://www.alphaxiv.org/abs/2509.15212) | [GitHub](https://github.com/alibaba-damo-academy/RynnVLA-001) |
| 2025 | 🌟️ **SimpleVLA-RL: Scaling VLA Training via Reinforcement Learning** | [arXiv 2025.09](https://www.alphaxiv.org/abs/2509.09674) | [GitHub](https://github.com/PRIME-RL/SimpleVLA-RL) |
| 2025 | 🌟️ **VLA-Adapter: An Effective Paradigm for Tiny-Scale Vision-Language-Action Model** | [arXiv 2025.09](https://www.alphaxiv.org/abs/2509.09372) | [Project](https://vla-adapter.github.io/)<br>[GitHub](https://github.com/OpenHelix-Team/VLA-Adapter) |
| 2025 | **Training-Time Action Conditioning for Efficient Real-Time Chunking** | [arXiv 2025.12](https://www.alphaxiv.org/abs/2512.05964) | [GitHub](https://github.com/Physical-Intelligence/real-time-chunking-kinetix) |
| 2025 | **Real-Time Execution of Action Chunking Flow Policies** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.07339) | [GitHub](https://github.com/Physical-Intelligence/real-time-chunking-kinetix) |
| 2025 | **SmolVLA: A Vision-Language-Action Model for Affordable and Efficient Robotics** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.01844) | [GitHub](https://github.com/huggingface/lerobot) |
| 2025 | 🌟️ **VLA-RL: Towards Masterful and General Robotic Manipulation with Scalable Reinforcement Learning** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.18719) | [GitHub](https://github.com/GuanxingLu/vlarl) |
| 2025 | **HybridVLA: Collaborative Diffusion and Autoregression in a Unified Vision-Language-Action Model** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.10631) | [Project](https://hybrid-vla.github.io/)<br>[GitHub](https://github.com/PKU-HMI-Lab/Hybrid-VLA) |
| 2025 | 🌟️ **Fine-Tuning Vision-Language-Action Models: Optimizing Speed and Success** | [arXiv 2025.02](https://www.alphaxiv.org/abs/2502.19645) | [Project](https://openvla-oft.github.io/)<br>[GitHub](https://github.com/moojink/openvla-oft) |
| 2025 | **FAST: Efficient Action Tokenization for Vision-Language-Action Models** | [arXiv 2025.01](https://www.alphaxiv.org/abs/2501.09747) | — |
| 2025 | 🌟️ **π0 / π0-FAST / π0.5** | [arXiv 2024](https://www.alphaxiv.org/abs/2410.24164) | [GitHub](https://github.com/Physical-Intelligence/openpi)<br>[GitHub](https://github.com/lucidrains/pi-zero-pytorch) |
| 2025 | 🌟️ **SmolVLA** | [arXiv 2025](https://www.alphaxiv.org/search?q=SmolVLA) | [GitHub](https://github.com/huggingface/lerobot) |
| 2024 | **CogACT** | [arXiv 2024](https://www.alphaxiv.org/search?q=CogACT) | [Project](https://cogact.github.io/)<br>[GitHub](https://github.com/microsoft/CogACT) |
|   |   |   | [Back to top ↑](#table-of-contents) |

### 1.6.2 Generalist Robot Foundation Policy

| Year | Title | Paper | github |
|:----:|-------|-------|--------|
| 2026 | **Mem-TTT: Plug-in Memory for Pretrained VLAs via Recall-Supervised Test-Time Training** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.35793) | [Project](https://mem-ttt.github.io) |
| 2026 | **OmniAct: One Policy, One Million Embodiments** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.33158) | [Project](https://omniact.github.io)<br>[GitHub](https://github.com/worldio/omniact) |
| 2026 | **Pixel: A Co-Designed Full-Stack Robot System for Learning General-Purpose Mobile Manipulation** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.03648) | [Project](https://pixel-robot.com/pixel/) |
| 2026 | **GR00T 2: Scaling Robot Foundation Models for Generalization, Dexterity, and Adaptation** | [Paper 2026.11](https://research.nvidia.com/labs/gear/gr00t-2/assets/gr00t2_whitepaper.pdf) | [Project](https://research.nvidia.com/labs/gear/gr00t-2/) |
| 2026 | **Value as Memory: Online Value-Guided Post-training for General Robot Policies** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.22368) | [Project](https://virlus.github.io/vam/)<br>[GitHub](https://github.com/Virlus/VaM) |
| 2026 | **Robota-Embed: Unified VLA Embeddings for Robot In-Context Learning and Evolution** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.19495) | [Project](https://robota-ai.github.io/robota-embed/)<br>[GitHub](https://github.com/robota-ai/robota) |
| 2026 | **ARC: A Reasoning Recipe for Robot Foundation Models** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.12386) | [Project](https://arc-robot-reasoning.github.io) |
| 2026 | **FP2: Equipping Robotic Foundation Models with Force Control** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.37433) | [Project](https://force-policy.github.io/fp2/) |
| 2026 | **ICI-VLA: In-Context Imitation with Spatiotemporally Aligned Demonstrations for Vision-Language-Action Models** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.07581) | — |
| 2026 | **Proprioception-Anchored Cross-Modal Pretraining for Zero-Shot Sim-to-Real Contact-Rich Assembly** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.07534) | — |
| 2026 | **Facet-0: A Robotic Foundation Model for Contact-Rich Precise Manipulation** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.01596) | [Project](https://pine-lab-ntu.github.io/facet-0/)<br>[GitHub](https://github.com/PINE-Lab-NTU/FACET) |
| 2026 | **Beyond Data Scaling: Representation-Centric Continued Pre-training for Vision-Language-Action Models** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.27550) | [Project](https://starvla.github.io/VLAct/)<br>[GitHub](https://github.com/starVLA/VLAct) |
| 2026 | **$τ_0$-VLA: a Hierarchical Robot Foundation Model with World-Model-Guided Test-Time Computation** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.16885) | [Project](https://tau0-vla.github.io)<br>[GitHub](https://github.com/sii-research/tau-0-vla) |
| 2026 | **GigaBrain-0.7: Scaling Embodied Foundation Models to Emergent Capabilities with a Three-System Architecture** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.15875) | [Project](https://gigaai.cc/blog/gigabrain07)<br>[GitHub](https://github.com/open-gigaai/giga-brain-0) |
| 2026 | **JoyAI-RA 0.5: Scaling Robot Manipulation Learning via Dual Action Alignment** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.05674) | [Project](https://joyai-ra-05.github.io) |
| 2026 | **RynnBrain 1.1: Towards More Capable and Generalizable Embodied Foundation Model** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.17977) | [Project](https://alibaba-damo-academy.github.io/RynnBrain/)<br>[GitHub](https://github.com/alibaba-damo-academy/RynnBrain) |
| 2026 | 🌟️ **Xiaomi-Robotics-1: Scaling Vision-Language-Action Models with over 100K Hours of Real-World Trajectories** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.15330) | [Project](https://robotics.xiaomi.com/xiaomi-robotics-1.html)<br>[GitHub](https://github.com/XiaomiRobotics/Xiaomi-Robotics-1) |
| 2026 | 🌟️ **From Foundation to Application: Improving VLA Models in Practice** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.06403) | [Project](https://technology.robbyant.com/lingbot-vla-v2)<br>[GitHub](https://github.com/Robbyant/lingbot-vla-v2) |
| 2026 | **Qwen-RobotManip Technical Report: Alignment Unlocks Scale for Robotic Manipulation Foundation Models** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.17846) | [Project](https://qwen.ai/blog?id=qwen-robotmanip)<br>[GitHub](https://github.com/QwenLM/Qwen-RobotManip) |
| 2026 | **Turning Video Models into Generalist Robot Policies** | [arXiv 2026.05](https://www.alphaxiv.org/abs/2605.27817) | [Project](https://vera.csail.mit.edu)<br>[GitHub](https://github.com/sizhe-li/vera) |
| 2026 | 🌟️ **Qwen-VLA: Unifying Vision-Language-Action Modeling across Tasks, Environments, and Robot Embodiments** | [arXiv 2026.05](https://www.alphaxiv.org/abs/2605.30280) | [Project](https://qwen.ai/blog?id=qwenvla)<br>[GitHub](https://github.com/QwenLM/Qwen-VLA) |
| 2026 | **RLDX-1 Technical Report** | [arXiv 2026.05](https://www.alphaxiv.org/abs/2605.03269) | [Project](https://www.rlwrld.ai/en/insight/blog/14)<br>[GitHub](https://github.com/RLWRLD/RLDX-1) |
| 2026 | 🌟️ **$π_{0.7}$: a Steerable Generalist Robotic Foundation Model with Emergent Capabilities** | [arXiv 2026.04](https://www.alphaxiv.org/abs/2604.15483) | — |
| 2026 | **Grounding Sim-to-Real Generalization in Robotic Manipulation: An Empirical Study with Vision-Language-Action Models** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.22876) | — |
| 2026 | **Xiaomi-Robotics-0: An Open-Sourced Vision-Language-Action Model with Real-Time Execution** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.12684) | [Project](https://xiaomi-robotics-0.github.io)<br>[GitHub](https://github.com/XiaomiRobotics/Xiaomi-Robotics-0) |
| 2026 | **LAP: Language-Action Pre-Training Enables Zero-shot Cross-Embodiment Transfer** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.10556) | [Project](https://lap-vla.github.io)<br>[GitHub](https://github.com/lihzha/lap) |
| 2026 | 🌟️ **RDT2: Exploring the Scaling Limit of UMI Data Towards Zero-Shot Cross-Embodiment Generalization** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.03310) | [GitHub](https://github.com/thu-ml/RDT2) |
| 2026 | 🌟️ **A Pragmatic VLA Foundation Model** | [arXiv 2026.01](https://www.alphaxiv.org/abs/2601.18692) | [Project](https://technology.robbyant.com/lingbot-vla/)<br>[GitHub](https://github.com/Robbyant/lingbot-vla) |
| 2026 | 🌟️ **GR00T N1 / N1.5 / N1.6 / N1.7** | [arXiv 2025](https://www.alphaxiv.org/search?q=GR00T+N1+%2F+N1.5+%2F+N1.6+%2F+N1.7) | [Project](https://www.nvidia.com/en-us/industries/robotics/isaac-groot/)<br>[GitHub](https://github.com/NVIDIA/Isaac-GR00T) |
| 2025 | **Being-H0 / H0.5 / H0.7** | [arXiv 2025](https://www.alphaxiv.org/search?q=Being-H0+%2F+H0.5+%2F+H0.7) | [Project](https://beingbeyond.com/en/products/being-h/)<br>[GitHub](https://github.com/BeingBeyond/Being-H) |
| 2025 | **MiMo-Embodied: X-Embodied Foundation Model Technical Report** | [arXiv 2025.11](https://www.alphaxiv.org/abs/2511.16518) | [GitHub](https://github.com/XiaomiMiMo/MiMo-Embodied) |
| 2025 | **XR-1: Towards Versatile Vision-Language-Action Models via Learning Unified Vision-Motion Representations** | [arXiv 2025.11](https://www.alphaxiv.org/abs/2511.02776) | [Project](https://xr-1-vla.github.io/)<br>[GitHub](https://github.com/Open-X-Humanoid/XR-1) |
| 2025 | **X-VLA: Soft-Prompted Transformer as Scalable Cross-Embodiment Vision-Language-Action Model** | [arXiv 2025.10](https://www.alphaxiv.org/abs/2510.10274) | [Project](https://thu-air-dream.github.io/X-VLA/)<br>[GitHub](https://github.com/2toinf/X-VLA) |
| 2025 | **InternVLA-M1: A Spatially Guided Vision-Language-Action Framework for Generalist Robot Policy** | [arXiv 2025.10](https://www.alphaxiv.org/abs/2510.13778) | [GitHub](https://github.com/InternRobotics/InternVLA-M1) |
| 2025 | **Scalable Vision-Language-Action Model Pretraining for Robotic Manipulation with Real-Life Human Activity Videos** | [arXiv 2025.10](https://www.alphaxiv.org/abs/2510.21571) | [Project](https://microsoft.github.io/VITRA/)<br>[GitHub](https://github.com/microsoft/VITRA) |
| 2025 | **Being-H0: Vision-Language-Action Pretraining from Large-Scale Human Videos** | [arXiv 2025.07](https://www.alphaxiv.org/abs/2507.15597) | [Project](https://beingbeyond.github.io/Being-H0/)<br>[GitHub](https://github.com/BeingBeyond/Being-H0) |
| 2025 | 🌟️ **GR-3 Technical Report** | [arXiv 2025.07](https://www.alphaxiv.org/abs/2507.15493) | [Project](https://seed.bytedance.com/zh/GR3/) |
| 2025 | **Is Diversity All You Need for Scalable Robotic Manipulation?** | [arXiv 2025.07](https://www.alphaxiv.org/abs/2507.06219) | [Project](https://opendrivelab.com/AgiBot-World/)<br>[GitHub](https://github.com/OpenDriveLab/AgiBot-World) |
| 2025 | 🌟️ **UniVLA: Learning to Act Anywhere with Task-centric Latent Actions** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.06111) | [GitHub](https://github.com/OpenDriveLab/UniVLA) |
| 2025 | 🌟️ **$π_{0.5}$: a Vision-Language-Action Model with Open-World Generalization** | [arXiv 2025.04](https://www.alphaxiv.org/abs/2504.16054) | [GitHub](https://github.com/allenzren/open-pi-zero) |
| 2025 | **Gemini Robotics: Bringing AI into the Physical World** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.20020) | [GitHub](https://github.com/google-deepmind/gemini-robotics-sdk) |
| 2025 | **Gemini Robotics** | [arXiv 2025](https://www.alphaxiv.org/search?q=Gemini+Robotics) | — |
| 2024 | **Video Prediction Policy: A Generalist Robot Policy with Predictive Visual Representations** | [arXiv 2024.12](https://www.alphaxiv.org/abs/2412.14803) | [Project](https://video-prediction-policy.github.io)<br>[GitHub](https://github.com/roboterax/video-prediction-policy) |
| 2024 | **What Matters in Building Vision-Language-Action Models for Generalist Robots** | [arXiv 2024.12](https://www.alphaxiv.org/abs/2412.14058) | [Project](https://robovlms.github.io/)<br>[GitHub](https://github.com/Robot-VLAs/RoboVLMs) |
| 2024 | **Scaling Robot Policy Learning via Zero-Shot Labeling with Foundation Models** | [arXiv 2024.10](https://www.alphaxiv.org/abs/2410.17772) | [Project](https://robottasklabeling.github.io)<br>[GitHub](https://github.com/intuitive-robots/NILS) |
| 2024 | 🌟️ **Octo: An Open-Source Generalist Robot Policy** | [arXiv 2024.05](https://www.alphaxiv.org/abs/2405.12213) | [Project](https://octo-models.github.io)<br>[GitHub](https://github.com/octo-models/octo) |
| 2024 | 🌟️ **RDT-1B** | [arXiv 2024](https://www.alphaxiv.org/search?q=RDT-1B) | [Project](https://rdt-robotics.github.io/rdt-robotics/)<br>[GitHub](https://github.com/thu-ml/RoboticsDiffusionTransformer) |
| 2024 | **SpatialVLA** | [arXiv 2024](https://www.alphaxiv.org/search?q=SpatialVLA) | [Project](https://spatialvla.github.io/)<br>[GitHub](https://github.com/SpatialVLA/SpatialVLA) |
| 2023 | 🌟️ **Unleashing Large-Scale Video Generative Pre-training for Visual Robot Manipulation** | [arXiv 2023.12](https://www.alphaxiv.org/abs/2312.13139) | [Project](https://GR1-Manipulation.github.io)<br>[GitHub](https://github.com/bytedance/GR-1)<br>[GitHub](https://github.com/EDiRobotics/GR1-Training) |
| 2023 | **GenSim: Generating Robotic Simulation Tasks via Large Language Models** | [arXiv 2023.10](https://www.alphaxiv.org/abs/2310.01361) | [GitHub](https://github.com/liruiw/GenSim) |
| 2022 | 🌟️ **RT-1: Robotics Transformer for Real-World Control at Scale** | [arXiv 2022.12](https://www.alphaxiv.org/abs/2212.06817) | [GitHub](https://github.com/google-research/robotics_transformer)<br>[GitHub](https://github.com/lucidrains/robotic-transformer-pytorch) |
|   |   |   | [Back to top ↑](#table-of-contents) |

### 1.6.3 VLM → Action

| Year | Title | Paper | github |
|:----:|-------|-------|--------|
| 2026 | **GPT-6 Astra Is a Native Visuo-Tactile Policy for Contact-Rich Manipulation** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.26846) | [Project](https://tactalent.github.io)<br>[GitHub](https://github.com/PIER-Lab/TacTalent) |
| 2026 | **Adaptive Vision-Language Grasping via Composable Foundation Priors and Generalizable Grasp Synthesis** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.04096) | [Project](https://adarobovlg.github.io) |
| 2026 | **LM-X: Explainable Vision--Language--Action Modeling via Progress, Event, and Uncertainty Prediction** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.25757) | [GitHub](https://github.com/loongOpen/LoongWu-LM-X-VLA) |
| 2026 | **G0.5: One Autoregressive Stream for Robot Reasoning and Action** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.11739) | — |
| 2026 | **Galaxea G0.5 Technical Report** | [Tech Report 2026.05](https://opengalaxea.github.io/G05/Galaxea_G0_5.pdf) | [GitHub](https://github.com/OpenGalaxea/GalaxeaVLA) |
| 2026 | 🌟️ **VLA Foundry: A Unified Framework for Training Vision-Language-Action Models** | [arXiv 2026.04](https://www.alphaxiv.org/abs/2604.19728) | [Project](https://tri-ml.github.io/vla_foundry/)<br>[GitHub](https://github.com/TRI-ML/vla_foundry) |
| 2026 | **LLaVA-VLA** | [arXiv 2026](https://www.alphaxiv.org/search?q=LLaVA-VLA) | [GitHub](https://github.com/OpenHelix-Team/LLaVA-VLA) |
| 2025 | 🌟️ **VLA-0: Building State-of-the-Art VLAs with Zero Modification** | [arXiv 2025.10](https://www.alphaxiv.org/abs/2510.13054) | [Project](https://vla0.github.io/)<br>[GitHub](https://github.com/NVlabs/vla0) |
| 2025 | **Long-VLA: Unleashing Long-Horizon Capability of Vision Language Action Model for Robot Manipulation** | [arXiv 2025.08](https://www.alphaxiv.org/abs/2508.19958) | [Project](https://long-vla.github.io) |
| 2025 | **ReconVLA: Reconstructive Vision-Language-Action Model as Effective Robot Perceiver** | [arXiv 2025.08](https://www.alphaxiv.org/abs/2508.10333) | [Project](https://zionchow.github.io/ReconVLA/)<br>[GitHub](https://github.com/OpenHelix-Team/ReconVLA) |
| 2024 | **Lift3D Foundation Policy: Lifting 2D Large-Scale Pretrained Models for Robust 3D Robotic Manipulation** | [arXiv 2024.10](https://www.alphaxiv.org/abs/2411.18623) | [Project](https://lift3d-web.github.io/)<br>[GitHub](https://github.com/PKU-HMI-Lab/LIFT3D) |
| 2024 | 🌟️ **OpenVLA: An Open-Source Vision-Language-Action Model** | [arXiv 2024.06](https://www.alphaxiv.org/abs/2406.09246) | [Project](https://openvla.github.io/)<br>[GitHub](https://github.com/openvla/openvla)<br>[GitHub](https://github.com/Stanford-ILIAD/openvla-mini) |
| 2024 | **GaussianGrasper: 3D Language Gaussian Splatting for Open-vocabulary Robotic Grasping** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.09637) | [Project](https://mrsecant.github.io/GaussianGrasper/)<br>[GitHub](https://github.com/MrSecant/GaussianGrasper) |
| 2024 | 🌟️ **Prismatic VLMs: Investigating the Design Space of Visually-Conditioned Language Models** | [arXiv 2024.02](https://www.alphaxiv.org/abs/2402.07865) | [GitHub](https://github.com/TRI-ML/prismatic-vlms) |
| 2023 | 🌟️ **Vision-Language Foundation Models as Effective Robot Imitators** | [arXiv 2023.12](https://www.alphaxiv.org/abs/2311.01378) | [Project](https://roboflamingo.github.io)<br>[GitHub](https://github.com/RoboFlamingo/RoboFlamingo) |
| 2023 | **Distilled Feature Fields Enable Few-Shot Language-Guided Manipulation** | [arXiv 2023.08](https://www.alphaxiv.org/abs/2308.07931) | [Project](https://f3rm.github.io/)<br>[GitHub](https://github.com/f3rm/f3rm) |
| 2023 | 🌟️ **RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control** | [arXiv 2023.07](https://www.alphaxiv.org/abs/2307.15818) | [Project](https://robotics-transformer.github.io/)<br>[GitHub](https://github.com/google-research/robotics_transformer)<br>[GitHub](https://github.com/kyegomez/RT-2) |
| 2023 | **A Universal Semantic-Geometric Representation for Robotic Manipulation** | [arXiv 2023.06](https://www.alphaxiv.org/abs/2306.10474) | [Project](https://semantic-geometric-representation.github.io)<br>[GitHub](https://github.com/TongZhangTHU/sgr) |
| 2023 | 🌟️ **Language-Driven Representation Learning for Robotics** | [arXiv 2023.02](https://www.alphaxiv.org/abs/2302.12766) | [GitHub](https://github.com/siddk/voltron-robotics) |
|  |  |  | [Back to top ↑](#table-of-contents) |

## 1.7 World Action Models (WAM)

| Year | Title | Paper | github |
|:----:|-------|-------|--------|
| 2026 | **SANA-Robot: Efficient World Action Model with Hybrid Memory** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.28943) | [Project](https://nvlabs.github.io/Sana/Robot/)<br>[GitHub](https://github.com/NVlabs/Sana) |
| 2026 | **One Prior, Two Dynamics: Repurposing Video Diffusion Transformers for Self-Supervised Latent Action Learning** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.26617) | [Project](https://showlab.github.io/o2laf/)<br>[GitHub](https://github.com/showlab/o2laf) |
| 2026 | **DreamX: Video Diffusion Model is a Universal Latent Action Learner** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.05377) | [Project](https://cvlab-kaist.github.io/DreamX/) |
| 2026 | **H-JEPA: End-to-End Learning of Hierarchical World Models for Visual Planning** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.06805) | [GitHub](https://github.com/kevinghst/H-JEPA) |
| 2026 | **Agentic World Action Models** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.30136) | [Project](https://agentic-wam.github.io)<br>[GitHub](https://github.com/ZhuoyangLiu2005/agentic-wam) |
| 2026 | **Dream What I Can: Sparse Visual Planning for Long-Horizon Robot Manipulation** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.24981) | [Project](https://dreamcan.github.io)<br>[GitHub](https://github.com/HeegerGao/DreamCan) |
| 2026 | **T2-z: Test-Time Optimization of Environment Latents for Robotic World Models** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.22364) | [Project](https://t2-z-latent-optimization.github.io/) |
| 2026 | **ForceWAM: Decoupling Future and Response Learning from Demo and Play Data for Contact-Rich Manipulation** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.18852) | [Project](https://force-wam.github.io)<br>[GitHub](https://github.com/SII-ZijunX/ForceWAM) |
| 2026 | **Diffusion-Steering-Based MPC with a JEPA World Action Model** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.12407) | — |
| 2026 | **RoboJEPA: Scaling Robotic Latent World Models** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.10515) | [Project](https://robojepa.github.io/)<br>[GitHub](https://github.com/facebookresearch/robo_jepa) |
| 2026 | **Video Prediction Policy 2: Predict Better, Act Better** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.10270) | [Project](https://robert-gyj.github.io/video-prediction-policy-2/)<br>[GitHub](https://github.com/roboterax/video-prediction-policy-2) |
| 2026 | **Native Action-Prior Learning from Videos for World Action Models** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.03391) | [Project](https://zhaochongan.github.io/projects/NAVA-WAM/) |
| 2026 | **Ego4WAM: What Matters When Scaling Egocentric Human Data for Robot Learning?** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.40341) | [Project](https://sunzhihao18.github.io/Ego4WAM/)<br>[GitHub](https://github.com/HorizonRobotics/Ego4WAM) |
| 2026 | **RoboCoach: World Models as Active Coaches for Compositional Robot Skills** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.39685) | [Project](https://robocoach-ai.github.io)<br>[GitHub](https://github.com/RoboCoach-AI/CoachWorld) |
| 2026 | **PhysWAM: Physically Consistent World Action Model for Autonomous Driving** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.37970) | — |
| 2026 | **OpenWAM: An Open, Modular Exploration Towards Systematic World-Action Model Pretraining** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.07398) | [Project](https://openwam-official.github.io)<br>[GitHub](https://github.com/OpenWAM-Official/OpenWAM) |
| 2026 | **GE-Act 2.0: Pretraining and Scaling a World-Action Model for Robotic Manipulation** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.05588) | [Project](https://ge-act-v2.github.io) |
| 2026 | **EmbodiedSkills: World Action Model-augmented Cascaded Skills for Vision-Language-Action Agent** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.01281) | [Project](https://zju4embodiedai.github.io/EmbodiedSkills/)<br>[GitHub](https://github.com/ZJU4EmbodiedAI/EmbodiedSkills) |
| 2026 | **AnyWorld: Factorized Egocentric World Models for Cross-Embodiment Generalization** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.29242) | [Project](https://xpeng-robotics.github.io/anyworld/)<br>[GitHub](https://github.com/xpeng-robotics/AnyWorld) |
| 2026 | **Zero-WAM: In-Context World-Action Modeling from Human Videos for Open-Ended Task Generalization** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.26103) | [Project](https://robbyant-research.github.io/Zero-WAM/)<br>[GitHub](https://github.com/robbyant-research/Zero-WAM) |
| 2026 | **WALL-SS: Scaling Long-horizon World Models via Next-Scale Autoregression** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.26239) | — |
| 2026 | **GaussianWAM: Distilling Geometry and Semantics from 3D Gaussian Fields into World-Action Models** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.24714) | — |
| 2026 | **NVIDIA Cosmos-H-Dreams: Real-Time Generative Physics Simulation for Surgical Robotics** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.24199) | — |
| 2026 | **Hydra-0: Action Flow for Generalist World Modeling and Control** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.18077) | [Project](https://nvidia-isaac.github.io/video_to_data/hydra-0/) |
| 2026 | **Flex-$π$: A Multi-Stream World-Action Model with Compute Flexibility** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.10860) | [Project](https://flex-pi.github.io)<br>[GitHub](https://github.com/geyan21/flex-pi) |
| 2026 | **FACT: Failure-Aware Causal Training for World-Action Models** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.10232) | [Project](https://fact-wam.github.io)<br>[GitHub](https://github.com/Bariona/FACT) |
| 2026 | **GeniWorld: A Generalizable Interactive World Model for Robotic Manipulation via Visual Actions** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.06332) | — |
| 2026 | **World Action Planner: Generalizable Robot Decision-Making with Action-Conditioned World Models** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.27599) | [Project](https://worldactionplanner.github.io)<br>[GitHub](https://github.com/XiangchengZhang/world-action-planner) |
| 2026 | **Masked Visual Actions for Unified World Modeling** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.19343) | [Project](https://masked-visual-actions.github.io)<br>[GitHub](https://github.com/HadiZayer/masked-visual-actions) |
| 2026 | **DriftWorld: Fast World Modeling through Drifting** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.15065) | [Project](https://susie-lu.github.io/driftworld/)<br>[GitHub](https://github.com/Susie-Lu/driftworld) |
| 2026 | 🌟️ **GigaWorld-Policy-0.5: A Faster and Stronger WAM Empowered by AutoResearch** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.13960) | [Project](https://open-gigaai.github.io/giga-world-policy/)<br>[GitHub](https://github.com/open-gigaai/giga-world-policy) |
| 2026 | **FlowWAM: Optical Flow as a Unified Action Representation for World Action Models** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.13017) | [Project](https://flow-wam.github.io)<br>[GitHub](https://github.com/YixiangChen515/FlowWAM) |
| 2026 | 🌟️ **Xiaomi-Robotics-U0: Unified Embodied Synthesis with World Foundation Model** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.11643) | [Project](https://robotics.xiaomi.com/xiaomi-robotics-u0.html)<br>[GitHub](https://github.com/XiaomiRobotics/Xiaomi-Robotics-U0) |
| 2026 | **Towards Predictive, Aligned, and Scalable Robot Learning** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.11270) | — |
| 2026 | **WAM-TTT: Steering World-Action Models by Watching Human Play at Test Time** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.06988) | — |
| 2026 | **RynnWorld-4D: 4D Embodied World Models for Robotic Manipulation** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.06559) | [Project](https://alibaba-damo-academy.github.io/RynnWorld-4D.github.io/)<br>[GitHub](https://github.com/alibaba-damo-academy/RynnWorld-4D) |
| 2026 | **DSWAM: Dual-Stream World Action Model** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.04927) | — |
| 2026 | 🌟️ **GigaWorld-1: A Roadmap to Build World Models for Robot Policy Evaluation** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.02642) | [Project](https://open-gigaai.github.io/giga-world-1/)<br>[GitHub](https://github.com/open-gigaai/giga-world-1) |
| 2026 | **ABot-M0.5: Unified Mobility-and-Manipulation World Action Model** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.00678) | [Project](https://amap-cvlab.github.io/ABot-Manipulation/)<br>[GitHub](https://github.com/amap-cvlab/ABot-Manipulation) |
| 2026 | **Hallucination in World Models is Predictable and Preventable** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.27326) | [Project](https://www.nicklashansen.com/mmbench2/)<br>[GitHub](https://github.com/nicklashansen/mmbench2) |
| 2026 | **In-Context World Modeling for Robotic Control** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.26025) | — |
| 2026 | **Tactile-WAM: Touch-Aware World Action Model with Tactile Asymmetric Attention** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.26663) | — |
| 2026 | **World Value Models for Robotic Manipulation** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.24742) | [Project](https://zh1hao.wang/wvm/)<br>[GitHub](https://github.com/255isWhite/WVM) |
| 2026 | **IOI: Decoupling Kinematics and Physics for Interactive World Models** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.23296) | — |
| 2026 | **Vesta: A Generalist Embodied Reasoning Model** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.20905) | — |
| 2026 | **Ambient Diffusion Policy: Imitation Learning from Suboptimal Data in Robotics** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.12365) | [Project](https://ambient-diffusion-policy.github.io/) |
| 2026 | 🌟️ **AHA-WAM:Asynchronous Horizon-Adaptive World-Action Modeling with Observation-Guided Context Routing** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.09811) | [GitHub](https://github.com/serene-sivy/AHA-WAM) |
| 2026 | **MotionWAM: Motion-Aware World Action Model for Humanoid Loco-Manipulation** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.09215) | — |
| 2026 | **Cosmos 3: Omnimodal World Models for Physical AI** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.02800) | [Project](https://research.nvidia.com/labs/cosmos-lab/cosmos3/)<br>[GitHub](https://github.com/NVIDIA/cosmos) |
| 2026 | **τ0-WM: A Unified Video-Action World Model for Robotic Manipulation** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.01027) | [Project](https://tau0-wm.github.io)<br>[GitHub](https://github.com/sii-research/tau-0-wm) |
| 2026 | **World Action Models: The Next Frontier in Embodied AI** | [arXiv 2026.05](https://www.alphaxiv.org/abs/2605.12090) | — |
| 2026 | **OA-WAM: Object-Aware World Action Model** | [arXiv 2026.05](https://www.alphaxiv.org/abs/2605.06481) | — |
| 2026 | 🌟️ **Being-H0.7: A Latent World-Action Model from Egocentric Videos** | [arXiv 2026.05](https://www.alphaxiv.org/abs/2605.00078) | [Project](https://beingbeyond.com/en/products/being-h/)<br>[GitHub](https://github.com/BeingBeyond/Being-H) |
| 2026 | **Hierarchical Planning with Latent World Models** | [arXiv 2026.04](https://www.alphaxiv.org/abs/2604.03208) | [GitHub](https://github.com/kevinghst/HWM_PLDM) |
| 2026 | 🌟️ **LeWorldModel: Stable End-to-End Joint-Embedding Predictive Architecture from Pixels** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.19312) | [Project](https://le-wm.github.io/)<br>[GitHub](https://github.com/lucas-maes/le-wm) |
| 2026 | **ManiDreams: An Open-Source Library for Robust Object Manipulation via Uncertainty-aware Task-specific Intuitive Physics** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.18336) | [Project](https://rice-robotpi-lab.github.io/ManiDreams/)<br>[GitHub](https://github.com/Rice-RobotPI-Lab/ManiDreams) |
| 2026 | 🌟️ **Fast-WAM: Do World Action Models Need Test-time Future Imagination?** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.16666) | [Project](https://yuantianyuan01.github.io/FastWAM/)<br>[GitHub](https://github.com/yuantianyuan01/FastWAM) |
| 2026 | **World Guidance: World Modeling in Condition Space for Action Generation** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.22010) | [Project](https://selen-suyue.github.io/WoGNet/)<br>[GitHub](https://github.com/Selen-Suyue/WoG) |
| 2026 | 🌟️ **World Action Models are Zero-shot Policies** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.15922) | [Project](https://dreamzero0.github.io/)<br>[GitHub](https://github.com/dreamzero0/dreamzero) |
| 2026 | **RynnBrain: Open Embodied Foundation Models** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.14979) | [Project](https://alibaba-damo-academy.github.io/RynnBrain.github.io/)<br>[GitHub](https://github.com/alibaba-damo-academy/RynnBrain) |
| 2026 | **LDA-1B: Scaling Latent Dynamics Action Model via Universal Embodied Data Ingestion** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.12215) | [Project](https://pku-epic.github.io/LDA/)<br>[GitHub](https://github.com/jiangranlv/LDA-1B) |
| 2026 | **RISE: Self-Improving Robot Policy with Compositional World Model** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.11075) | [Project](https://opendrivelab.com/RISE/)<br>[GitHub](https://github.com/OpenDriveLab/RISE) |
| 2026 | 🌟️ **VLA-JEPA: Enhancing Vision-Language-Action Model with Latent World Model** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.10098) | [Project](https://ginwind.github.io/VLA-JEPA/)<br>[GitHub](https://github.com/ginwind/VLA-JEPA) |
| 2026 | 🌟️ **DreamDojo: A Generalist Robot World Model from Large-Scale Human Videos** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.06949) | [Project](https://dreamdojo-world.github.io/)<br>[GitHub](https://github.com/NVIDIA/DreamDojo) |
| 2026 | 🌟️ **Cosmos Policy: Fine-Tuning Video Models for Visuomotor Control and Planning** | [arXiv 2026.01](https://www.alphaxiv.org/abs/2601.16163) | [Project](https://research.nvidia.com/labs/dir/cosmos-policy/)<br>[GitHub](https://github.com/nvlabs/cosmos-policy) |
| 2026 | 🌟️ **PointWorld: Scaling 3D World Models for In-The-Wild Robotic Manipulation** | [arXiv 2026.01](https://www.alphaxiv.org/abs/2601.03782) | [Project](https://point-world.github.io/)<br>[GitHub](https://github.com/NVlabs/PointWorld) |
| 2026 | 🌟️ **WALL-WM: Carving World Action Modeling at the Event Joints** | [arXiv 2026.01](https://www.alphaxiv.org/abs/2606.01955) | [Project](https://x2robot.com/pages/wm)<br>[GitHub](https://github.com/X-Square-Robot/wall-x) |
| 2026 | 🌟️ **LingBot-VA: Causal World Modeling for Robot Control** | [arXiv 2026.01](https://www.alphaxiv.org/abs/2601.21998) | [Project](https://technology.robbyant.com/lingbot-va)<br>[GitHub](https://github.com/Robbyant/lingbot-va) |
| 2026 | **Being-H0.7: A World Action Model for Humanoid Loco-Manipulation** | [arXiv 2026](https://www.alphaxiv.org/search?q=Being-H0.7%3A+A+World+Action+Model+for+Humanoid+Loco-Manipulation) | [Project](https://beingbeyond.com/en/products/being-h/)<br>[GitHub](https://github.com/BeingBeyond/Being-H) |
| 2025 | 🌟️ **What Drives Success in Physical Planning with Joint-Embedding Predictive World Models?** | [arXiv 2025.12](https://www.alphaxiv.org/abs/2512.24497) | [GitHub](https://github.com/facebookresearch/jepa-wms) |
| 2025 | **Large Video Planner Enables Generalizable Robot Control** | [arXiv 2025.12](https://www.alphaxiv.org/abs/2512.15840) | [Project](https://www.boyuan.space/large-video-planner/)<br>[GitHub](https://github.com/buoyancy99/large-video-planner) |
| 2025 | 🌟️ **mimic-video: Video-Action Models for Generalizable Robot Control Beyond VLAs** | [arXiv 2025.12](https://www.alphaxiv.org/abs/2512.15692) | [Project](https://mimic-video.github.io/)<br>[GitHub](https://github.com/mimic-video/mimic-video)<br>[GitHub](https://github.com/lucidrains/mimic-video) |
| 2025 | 🌟️ **Motus: A Unified Latent Action World Model** | [arXiv 2025.12](https://www.alphaxiv.org/abs/2512.13030) | [Project](https://motus-robotics.github.io/motus)<br>[GitHub](https://github.com/thu-ml/Motus) |
| 2025 | **Evaluating Gemini Robotics Policies in a Veo World Simulator** | [arXiv 2025.12](https://www.alphaxiv.org/abs/2512.10675) | [Project](https://veo-robotics.github.io/) |
| 2025 | **Learning Massively Multitask World Models for Continuous Control** | [arXiv 2025.11](https://www.alphaxiv.org/abs/2511.19584) | [Project](https://www.nicklashansen.com/NewtWM/)<br>[GitHub](https://github.com/nicklashansen/newt) |
| 2025 | 🌟️ **GigaWorld-0: World Models as Data Engine to Empower Embodied AI** | [arXiv 2025.11](https://www.alphaxiv.org/abs/2511.19861) | [Project](https://giga-world-0.github.io/)<br>[GitHub](https://github.com/open-gigaai/giga-world-0) |
| 2025 | 🌟️ **GigaWorld-0: World Models as Data Engine to Empower Embodied AI** | [arXiv 2025.11](https://www.alphaxiv.org/abs/2511.19861) | [Project](https://giga-world-0.github.io/)<br>[GitHub](https://github.com/open-gigaai/giga-world-0) |
| 2025 | **WMPO: World Model-based Policy Optimization for Vision-Language-Action Models** | [arXiv 2025.11](https://www.alphaxiv.org/abs/2511.09515) | [Project](https://wm-po.github.io)<br>[GitHub](https://github.com/WM-PO/WMPO) |
| 2025 | **RynnVLA-002: A Unified Vision-Language-Action and World Model** | [arXiv 2025.11](https://www.alphaxiv.org/abs/2511.17502) | [GitHub](https://github.com/alibaba-damo-academy/RynnVLA-002) |
| 2025 | **GigaBrain-0: A World Model-Powered Vision-Language-Action Model** | [arXiv 2025.10](https://www.alphaxiv.org/abs/2510.19430) | [Project](https://gigabrain0.github.io/)<br>[GitHub](https://github.com/open-gigaai/giga-brain-0) |
| 2025 | **Ctrl-World: A Controllable Generative World Model for Robot Manipulation** | [arXiv 2025.10](https://www.alphaxiv.org/abs/2510.10125) | [Project](https://ctrl-world.github.io)<br>[GitHub](https://github.com/Robert-gyj/Ctrl-World) |
| 2025 | **Training Agents Inside of Scalable World Models** | [arXiv 2025.09](https://www.alphaxiv.org/abs/2509.24527) | [Project](https://danijar.com/dreamer4)<br>[Implementation](https://github.com/skr3178/DreamerV4) |
| 2025 | **Video models are zero-shot learners and reasoners** | [arXiv 2025.09](https://www.alphaxiv.org/abs/2509.20328) | [Project](https://video-zero-shot.github.io/) |
| 2025 | 🌟️ **Genie Envisioner: A Unified World Foundation Platform for Robotic Manipulation** | [arXiv 2025.08](https://www.alphaxiv.org/abs/2508.05635) | [Project](https://genie-envisioner.github.io/)<br>[GitHub](https://github.com/AgibotTech/Genie-Envisioner) |
| 2025 | **ParticleFormer: A 3D Point Cloud World Model for Multi-Object, Multi-Material Robotic Manipulation** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.23126) | [Project](https://suninghuang19.github.io/particleformer_page/) |
| 2025 | **WorldVLA: Towards Autoregressive Action World Model** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.21539) | [GitHub](https://github.com/alibaba-damo-academy/WorldVLA) |
| 2025 | 🌟️ **V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.09985) | [GitHub](https://github.com/facebookresearch/vjepa2) |
| 2025 | **FLARE: Robot Learning with Implicit World Modeling** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.15659) | [Project](https://research.nvidia.com/labs/gear/flare/) |
| 2025 | 🌟️ **DreamGen: Unlocking Generalization in Robot Learning through Video World Models** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.12705) | [Project](https://research.nvidia.com/labs/gear/dreamgen/)<br>[GitHub](https://github.com/NVIDIA/GR00T-Dreams) |
| 2025 | **EWMBench: Evaluating Scene, Motion, and Semantic Quality in Embodied World Models** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.09694) | [GitHub](https://github.com/AgibotTech/EWMBench) |
| 2025 | **TesserAct: Learning 4D Embodied World Models** | [arXiv 2025.04](https://www.alphaxiv.org/abs/2504.20995) | [Project](https://tesseractworld.github.io/)<br>[GitHub](https://github.com/UMass-Embodied-AGI/TesserAct) |
| 2025 | **Unified World Models: Coupling Video and Action Diffusion for Pretraining on Large Robotic Datasets** | [arXiv 2025.04](https://www.alphaxiv.org/abs/2504.02792) | [Project](https://weirdlabuw.github.io/uwm/)<br>[GitHub](https://github.com/WEIRDLabUW/unified-world-model) |
| 2025 | **AdaWorld: Learning Adaptable World Models with Latent Actions** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.18938) | [Project](https://adaptable-world-model.github.io/)<br>[GitHub](https://github.com/Little-Podi/AdaWorld) |
| 2025 | **Cosmos-Reason1: From Physical Common Sense To Embodied Reasoning** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.15558) | [Project](https://research.nvidia.com/labs/dir/cosmos-reason1/)<br>[GitHub](https://github.com/nvidia-cosmos/cosmos-reason1) |
| 2025 | 🌟️ **GR00T N1: An Open Foundation Model for Generalist Humanoid Robots** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.14734) | [Project](https://www.nvidia.com/en-us/industries/robotics/isaac-groot/)<br>[GitHub](https://github.com/NVIDIA/Isaac-GR00T) |
| 2025 | **Cosmos-Transfer1: Conditional World Generation with Adaptive Multimodal Control** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.14492) | [Project](https://research.nvidia.com/labs/dir/cosmos-transfer1/)<br>[GitHub](https://github.com/nvidia-cosmos/cosmos-transfer1) |
| 2025 | **Unified Video Action Model** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.00200) | [Project](https://unified-video-action-model.github.io/)<br>[GitHub](https://github.com/ShuangLI59/unified_video_action) |
| 2025 | 🌟️ **Cosmos World Foundation Model Platform for Physical AI** | [arXiv 2025.01](https://www.alphaxiv.org/abs/2501.03575) | [Project](https://www.nvidia.com/en-us/ai/cosmos/)<br>[GitHub](https://github.com/NVIDIA/cosmos) |
| 2025 | **World Action Models: Coupling Video Prediction with Action Generation** | [arXiv 2025](https://www.alphaxiv.org/search?q=World+Action+Models%3A+Coupling+Video+Prediction+with+Action+Generation) | [GitHub](https://github.com/BeingBeyond/Being-H) |
| 2024 | 🌟️ **PREDICTIVE INVERSE DYNAMICS MODELS ARE SCAL-ABLE LEARNERS FOR ROBOTIC MANIPULATION** | [arXiv 2024.12](https://www.alphaxiv.org/abs/2412.15109) | [Project](https://nimolty.github.io/Seer/)<br>[GitHub](https://github.com/InternRobotics/Seer) |
| 2024 | 🌟️ **DINO-WM: World Models on Pre-trained Visual Features enable Zero-shot Planning** | [arXiv 2024.11](https://www.alphaxiv.org/abs/2411.04983) | [Project](https://dino-wm.github.io/)<br>[GitHub](https://github.com/gaoyuezhou/dino_wm) |
| 2024 | 🌟️ **Latent Action Pretraining from Videos** | [arXiv 2024.10](https://www.alphaxiv.org/abs/2410.11758) | [Project](https://latentactionpretraining.github.io)<br>[GitHub](https://github.com/LatentActionPretraining/LAPA) |
| 2024 | **Learning Manipulation by Predicting Interaction** | [arXiv 2024.06](https://www.alphaxiv.org/abs/2406.00439) | [Project](https://opendrivelab.com/MPI/)<br>[GitHub](https://github.com/OpenDriveLab/MPI) |
| 2023 | **TD-MPC2: Scalable, Robust World Models for Continuous Control** | [arXiv 2023.10](https://www.alphaxiv.org/abs/2310.16828) | [Project](https://www.tdmpc2.com/)<br>[GitHub](https://github.com/nicklashansen/tdmpc2) |
| 2022 | **MoDem: Accelerating Visual Model-Based Reinforcement Learning with Demonstrations** | [arXiv 2022.12](https://www.alphaxiv.org/abs/2212.05698) | [Project](https://www.nicklashansen.com/modemrl/)<br>[GitHub](https://github.com/facebookresearch/modem) |
| 2022 | **Temporal Difference Learning for Model Predictive Control** | [arXiv 2022.03](https://www.alphaxiv.org/abs/2203.04955) | [Project](https://www.nicklashansen.com/td-mpc/)<br>[GitHub](https://github.com/nicklashansen/tdmpc) |
| 2021 | **Discovering and Achieving Goals via World Models** | [arXiv 2021.10](https://www.alphaxiv.org/abs/2110.09514) | [Project](https://orybkin.github.io/lexa/)<br>[GitHub](https://github.com/orybkin/lexa) |
|  |  |  | [Back to top ↑](#table-of-contents) |

## 1.8 Agentic / Code as Policy

| Year | Title | Paper | github |
|:----:|-------|-------|--------|
| 2026 | **Robota-RSI: Toward Unified Harness Pre-Training, Consolidation, and Post-Training for Robot-Use Agents** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.13193) | [Project](https://robota-ai.github.io/robota-rsi/)<br>[GitHub](https://github.com/robota-ai/robota) |
| 2026 | **Cléo: From Robot-Use To Robot-Dev Agents** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.07934) | — |
| 2026 | **Agentic Data Curation: Coding Agents Can Train Policies to Privileged-Code Success Rates** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.06252) | [GitHub](https://github.com/YolandaXZhu/agentic-data-curation) |
| 2026 | **Fast-RUA: Post-Training a Real-Time Robot-Use Agent** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.06021) | [Project](https://roboterax.github.io/Fast-RUA/)<br>[GitHub](https://github.com/roboterax/Fast-RUA) |
| 2026 | **InSync: Aligning System 1 and System 2 in Agentic Robotics via Reinforcement Learning** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.04415) | [Project](https://InSync-robotics.github.io)<br>[GitHub](https://github.com/InSync-robotics/InSync) |
| 2026 | **REVEAL: Agentic In-Hand Manipulation for Visual Exploration** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.16866) | [Project](https://reveal-inhand.github.io) |
| 2026 | **Toward Agentic Robotics: A Large-Scale Study of Harness Design for Robot-Use Agents** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.34778) | [Project](https://google-research.github.io/x-as-policies/)<br>[GitHub](https://github.com/google-research/x-as-policies) |
| 2026 | **RoboEvo$^2$: Recursive Robot Self-Improvement via Harness-Policy Co-Evolution** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.34675) | [Project](https://kaiknower.github.io/RoboEvo2/)<br>[GitHub](https://github.com/kaiknower/RoboEvo2) |
| 2026 | **Training Reasoning Models in Simulation to Natively Use Real Robots** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.18562) | [Project](https://mit-han-lab.github.io/pear-blog/)<br>[GitHub](https://github.com/mit-han-lab/pear) |
| 2026 | **Demo2Skill: Equipping Robo-Use Agents with Dexterous Skills through Demonstration and Simulation** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.39453) | [Project](https://orangerangeangenge.github.io/Demo2Skill/)<br>[GitHub](https://github.com/OrangeRangeAngeNge/Demo2Skill) |
| 2026 | **PyRUA-Dex: Learning Programmatic Policies for Dexterous Bimanual Manipulation with Coding Agents** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.33144) | [Project](https://vme0522.github.io/PyRUA-Dex/)<br>[GitHub](https://github.com/DAGroup-PKU/PyRUA-Lean) |
| 2026 | **ACAP: Asynchronous Coding Agents for Efficient Robot Control** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.31205) | [Project](https://projects.zxhezexin.com/acap/) |
| 2026 | **Democratizing Robot-Use Agents: A Unified Harness with Open Models** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.01560) | [Project](https://openrua.ai/uni-robot-agent)<br>[GitHub](https://github.com/Open-RUA/uni-robot-agent) |
| 2026 | **ATLAS: Agentic Harness for Whole-Body Intelligence from Human Video** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.39194) | [Project](https://atlas-humanoid.github.io) |
| 2026 | **AgenticRoboRL: Bringing Coding-Agent Post-Training to Agentic Robotics** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.28589) | [Project](https://xinxinliu-ai.github.io/AgenticRoboRL/)<br>[GitHub](https://github.com/xinxinliu-ai/AgenticRoboRL) |
| 2026 | **OpenRUA: Robot-Use Agents Are Zero-Shot Visuomotor Policies** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.02459) | [Project](https://openrua.sh)<br>[GitHub](https://github.com/terminalworld/OpenRUA) |
| 2026 | **Has GPT-6-Astra Achieved Embodied Intelligence?** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.22471) | [Project](https://sensenova.ai/has-gpt-6-astra-achieved-embodied-intelligence)<br>[GitHub](https://github.com/OpenSenseNova/SenseNova-RoboRSI) |
| 2026 | **SEAR: Self-Evolving Agentic Robotics** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.18792) | — |
| 2026 | **Recursive Video In-Context Learning for Agentic Robot** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.06843) | [Project](https://bwr-hhh.github.io/rvicl/)<br>[GitHub](https://github.com/BWR-hhh/rvicl) |
| 2026 | **Recova: Agent-Guided Failure Recovery for Autonomous Robotic Manipulation** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.01178) | [Project](https://www.liuisabella.com/Recova/) |
| 2026 | **RoboICL: Embodied In-Context Learning with GPT-6 Astra** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.34261) | [Project](https://mosi-ai.github.io/RoboICL-GPT6-Astra.github.io/)<br>[GitHub](https://github.com/Mosi-AI/RoboICL) |
| 2026 | **DynaHarness: A Dynamic Physical Harness for Self-Evolving Robot Agents** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.40306) | [Project](https://denghaoyuan123.github.io/Dynaharness_page/) |
| 2026 | **SimEX: Simulation-Integrated Robotics AutoResearch** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.38982) | [Project](https://robo-simex.github.io) |
| 2026 | **Systematically Exploring the Capabilities of GPT-6 Astra as Embodied Policies** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.38537) | [Project](https://galaxygeneralrobotics.github.io/astra-policy/) |
| 2026 | **A Brain-inspired Hierarchical Framework for Zero-Shot Robot Task Reasoning and Execution** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.05985) | — |
| 2026 | **DexAgent: An Agentic Human2Sim2Robot Framework for Dexterous Manipulation with Self-Evolving Tool Library** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.35318) | [Project](https://dexagent1.github.io)<br>[GitHub](https://github.com/dexagent1/DexAgent) |
| 2026 | **SUN: Agentic Robot Policy Learning with Persistent Task Programs** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.31167) | — |
| 2026 | **Revisiting the "Push-T" Robot Manipulation Task with Agentic Robotics** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.18227) | — |
| 2026 | **Zetta $ζ$: An Efficient Closed-Loop Embodied Harness for Self-Evolving Physical Intelligence** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.16590) | [Project](https://air-embodied-brain.github.io/zetta/)<br>[GitHub](https://github.com/air-embodied-brain/Zetta-Embodiment) |
| 2026 | **Harness VLA: Steering Frozen VLAs into Reliable Manipulation Primitives via Memory-Guided Agents** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.08448) | [Project](https://harnessvla.github.io/)<br>[GitHub](https://github.com/RLinf/RPent) |
| 2026 | 🌟️ **RoboTTT: Context Scaling for Robot Policies** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.15275) | [Project](https://research.nvidia.com/labs/gear/robottt/)<br>[GitHub](https://github.com/lucidrains/robo_ttt) |
| 2026 | **Hy-Embodied-VLM-1.0: Efficient Physical-World Agents** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.12894) | [GitHub](https://github.com/Tencent-Hunyuan/HY-Embodied) |
| 2026 | 🌟️ **GaP: A Graph-as-Policy Multi-Agent Self-Learning Harness For Variational Automation Tasks** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.05369) | [Project](https://graph-robots.github.io/gap/)<br>[GitHub](https://github.com/graph-robots/graph-as-policy) |
| 2026 | 🌟️ **ASPIRE: Agentic /Skills Discovery for Robotics** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.00272) | [Project](https://research.nvidia.com/labs/gear/aspire/)<br>[GitHub](https://github.com/NVlabs/ASPIRE) |
| 2026 | **VoLo: A Physical Orchestrator for Open-Vocabulary Long-Horizon Manipulation** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.07723) | [Project](https://chicychen.github.io/VoLo/)<br>[GitHub](https://github.com/NVlabs/VoLoAgent) |
| 2026 | 🌟️ **ENPIRE: Agentic Robot Policy Self-Improvement in the Real World** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.19980) | [Project](https://research.nvidia.com/labs/gear/enpire/)<br>[GitHub](https://github.com/NVlabs/ENPIRE) |
| 2026 | **Playful Agentic Robot Learning** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.19419) | [Project](https://playful-rats.github.io/)<br>[GitHub](https://github.com/Playful-RATs/RATs) |
| 2026 | **Learning While Deploying: Fleet-Scale Reinforcement Learning for Generalist Robot Policies** | [arXiv 2026.05](https://www.alphaxiv.org/abs/2605.00416) | [Project](https://learning-while-deploying.github.io/) |
| 2026 | 🌟️ **CaP-X: A Framework for Benchmarking and Improving Coding Agents for Robot Manipulation** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.22435) | [GitHub](https://github.com/capgym/cap-x) |
| 2026 | 🌟️ **RoboClaw: An Agentic Framework for Scalable Long-Horizon Robotic Tasks** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.11558) | [Project](https://roboclaw-agibot.github.io/)<br>[GitHub](https://github.com/RoboClaw-Robotics/RoboClaw) |
| 2026 | **Scaling Verification Can Be More Effective than Scaling Policy Learning for Vision-Language-Action Alignment** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.12281) | [Project](https://cover-vla.github.io/)<br>[GitHub](https://github.com/cover-vla/cover-vla) |
| 2026 | **BagelVLA: Enhancing Long-Horizon Manipulation via Interleaved Vision-Language-Action Generation** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.09849) | [Project](https://cladernyjorn.github.io/BagelVLA.github.io/) |
| 2026 | **VLS: Steering Pretrained Robot Policies via Vision-Language Models** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.03973) | [Project](https://vision-language-steering.github.io/webpage/)<br>[GitHub](https://github.com/Vision-Language-Steering/code) |
| 2026 | **RoboBrain 2.5: Depth in Sight, Time in Mind** | [arXiv 2026.01](https://www.alphaxiv.org/abs/2601.14352) | [Project](https://superrobobrain.github.io)<br>[GitHub](https://github.com/FlagOpen/RoboBrain2.5) |
| 2026 | 🌟️ **ACoT-VLA: Action Chain-of-Thought for Vision-Language-Action Models** | [arXiv 2026.01](https://www.alphaxiv.org/abs/2601.11404) | [GitHub](https://github.com/AgibotTech/ACoT-VLA) |
| 2026 | **Fast-ThinkAct: Efficient Vision-Language-Action Reasoning via Verbalizable Latent Planning** | [arXiv 2026.01](https://www.alphaxiv.org/abs/2601.09708) | [Project](https://jasper0314-huang.github.io/fast-thinkact/) |
| 2025 | **Mind to Hand: Purposeful Robotic Control via Embodied Reasoning** | [arXiv 2025.12](https://www.alphaxiv.org/abs/2512.08580) | — |
| 2025 | 🌟️ **$π^{*}_{0.6}$: a VLA That Learns From Experience** | [arXiv 2025.11](https://www.alphaxiv.org/abs/2511.14759) | — |
| 2025 | 🌟️ **Self-Improving Vision-Language-Action Models with Data Generation via Residual RL** | [arXiv 2025.11](https://www.alphaxiv.org/abs/2511.00091) | — |
| 2025 | 🌟️ **SARM: Stage-Aware Reward Modeling for Long Horizon Robot Manipulation** | [arXiv 2025.09](https://www.alphaxiv.org/abs/2509.25358) | [Project](https://qianzhong-chen.github.io/sarm.github.io/)<br>[GitHub](https://github.com/xdofai/opensarm) |
| 2025 | 🌟️ **MemoryVLA: Perceptual-Cognitive Memory in Vision-Language-Action Models for Robotic Manipulation** | [arXiv 2025.08](https://www.alphaxiv.org/abs/2508.19236) | [Project](https://shihao1895.github.io/MemoryVLA/)<br>[GitHub](https://github.com/shihao1895/MemoryVLA) |
| 2025 | 🌟️ **MolmoAct: Action Reasoning Models that can Reason in Space** | [arXiv 2025.08](https://www.alphaxiv.org/abs/2508.07917) | [Project](https://allenai.org/blog/molmoact)<br>[GitHub](https://github.com/allenai/molmoact) |
| 2025 | **ThinkAct: Vision-Language-Action Reasoning via Reinforced Visual Latent Planning** | [arXiv 2025.07](https://www.alphaxiv.org/abs/2507.16815) | [Project](https://jasper0314-huang.github.io/thinkact-vla/) |
| 2025 | 🌟️ **ReWiND: Language-Guided Rewards Teach Robot Policies without New Demonstrations** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.10911) | [Project](https://rewind-reward.github.io/)<br>[GitHub](https://github.com/rewind-reward/ReWiND) |
| 2025 | 🌟️ **CoT-VLA: Visual Chain-of-Thought Reasoning for Vision-Language-Action Models** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.22020) | [Project](https://cot-vla.github.io/) |
| 2025 | **SAM2Act: Integrating Visual Foundation Model with A Memory Architecture for Robotic Manipulation** | [arXiv 2025.01](https://www.alphaxiv.org/abs/2501.18564) | [Project](https://sam2act.github.io)<br>[GitHub](https://github.com/sam2act/sam2act) |
| 2025 | **EvoVLA** | [arXiv 2025](https://www.alphaxiv.org/search?q=EvoVLA) | [Project](https://aigeeksgroup.github.io/EvoVLA/)<br>[GitHub](https://github.com/AIGeeksGroup/EvoVLA) |
| 2024 | 🌟️ **ReKep: Spatio-Temporal Reasoning of Relational Keypoint Constraints for Robotic Manipulation** | [arXiv 2024.09](https://www.alphaxiv.org/abs/2409.01652) | [Project](https://rekep-robot.github.io/)<br>[GitHub](https://github.com/huangwl18/ReKep) |
| 2024 | 🌟️ **Robotic Control via Embodied Chain-of-Thought Reasoning** | [arXiv 2024.07](https://www.alphaxiv.org/abs/2407.08693) | [Project](https://embodied-cot.github.io)<br>[GitHub](https://github.com/MichalZawalski/embodied-CoT) |
| 2024 | **CoPa: General Robotic Manipulation through Spatial Constraints of Parts with Foundation Models** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.08248) | [Project](https://copa-2024.github.io/)<br>[GitHub](https://github.com/HaoxuHuang/copa) |
| 2023 | 🌟️ **VoxPoser: Composable 3D Value Maps for Robotic Manipulation with Language Models** | [arXiv 2023.07](https://www.alphaxiv.org/abs/2307.05973) | [Project](https://voxposer.github.io)<br>[GitHub](https://github.com/huangwl18/VoxPoser) |
| 2023 | **RoboCat: A Self-Improving Generalist Agent for Robotic Manipulation** | [arXiv 2023.06](https://www.alphaxiv.org/abs/2306.11706) | — |
| 2023 | **PaLM-E: An Embodied Multimodal Language Model** | [arXiv 2023.03](https://www.alphaxiv.org/abs/2303.03378) | — |
| 2023 | **RoboCat: A Self-Improving Foundation Agent for Robotic Manipulation** | [arXiv 2023](https://www.alphaxiv.org/search?q=RoboCat%3A+A+Self-Improving+Foundation+Agent+for+Robotic+Manipulation) | — |
| 2022 | **CLIP-Fields: Weakly Supervised Semantic Fields for Robotic Memory** | [arXiv 2022.10](https://www.alphaxiv.org/abs/2210.05663) | [Project](https://mahis.life/clip-fields/)<br>[GitHub](https://github.com/notmahi/clip-fields) |
| 2022 | **Do As I Can, Not As I Say: Grounding Language in Robotic Affordances** | [arXiv 2022.04](https://www.alphaxiv.org/abs/2204.01691) | [Project](https://say-can.github.io/) |
|   |   |   | [Back to top ↑](#table-of-contents) |

## 1.9 Sim2Real & Domain Randomization

| Year | Title | Paper | GitHub |
|:----:|-------|-------|--------|
| 2026 | **Blind Precise Assembly: Proprioceptive Sim-to-Real Peg-in-Hole for Diverse Parts** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.23849) | [Project](https://younghyopark.me/blind-proprioceptive-assembly/) |
| 2026 | **SimForcing: Distilling Simulation Motion Priors into Real-Domain Robot World Models** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.06598) | [Project](https://wang-xiaodong1899.github.io/SimForcing/)<br>[GitHub](https://github.com/Wang-Xiaodong1899/SimForcing) |
| 2026 | **A Mechanistic Analysis of Sim-and-Real Co-Training in Generative Robot Policies** | [arXiv 2026.04](https://www.alphaxiv.org/abs/2604.13645) | [Project](https://science-of-co-training.github.io) |
| 2025 | **Statistical Guarantees for Offline Domain Randomization** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.10133) | — |
| 2024 | **Continual Domain Randomization** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.12193) | [Project](https://continual-dr.github.io)<br>[GitHub](https://github.com/continual-dr/continual-dr) |
| 2023 | **Domain Randomization via Entropy Maximization** | [arXiv 2023.11](https://www.alphaxiv.org/abs/2311.01885) | [Project](https://gabrieletiboni.github.io/doraemon/)<br>[GitHub](https://github.com/gabrieletiboni/doraemon) |
| 2023 | **BayRnTune: Adaptive Bayesian Domain Randomization via Strategic Fine-tuning** | [arXiv 2023.10](https://www.alphaxiv.org/abs/2310.10606) | — |
| 2022 | **Analysis of Randomization Effects on Sim2Real Transfer in Reinforcement Learning for Robotic Manipulation Tasks** | [arXiv 2022.06](https://www.alphaxiv.org/abs/2206.06282) | — |
| 2022 | **DROPO: Sim-to-Real Transfer with Offline Domain Randomization** | [arXiv 2022.01](https://www.alphaxiv.org/abs/2201.08434) | [Project](https://gabrieletiboni.github.io/dropo/)<br>[GitHub](https://github.com/gabrieletiboni/dropo) |
| 2021 | **Understanding Domain Randomization for Sim-to-real Transfer** | [arXiv 2021.10](https://www.alphaxiv.org/abs/2110.03239) | — |
| 2021 | **Auto-Tuned Sim-to-Real Transfer** | [arXiv 2021.04](https://www.alphaxiv.org/abs/2104.07662) | [Project](https://yuqingd.github.io/autotuned-sim2real/)<br>[GitHub](https://github.com/yuqingd/sim2real2sim_rad) |
| 2020 | **Data-efficient Domain Randomization with Bayesian Optimization** | [arXiv 2020.03](https://www.alphaxiv.org/abs/2003.02471) | — |
| 2019 | **TuneNet: One-Shot Residual Tuning for System Identification and Sim-to-Real Robot Task Transfer** | [arXiv 2019.07](https://www.alphaxiv.org/abs/1907.11200) | — |
| 2019 | **BayesSim: adaptive domain randomization via probabilistic inference for robotics simulators** | [arXiv 2019.06](https://www.alphaxiv.org/abs/1906.01728) | [GitHub](https://github.com/rafaelpossas/bayes_sim) |
| 2019 | **Active Domain Randomization** | [arXiv 2019.04](https://www.alphaxiv.org/abs/1904.04762) | [GitHub](https://github.com/montrealrobotics/active-domainrand) |
| 2019 | **DeceptionNet: Network-Driven Domain Randomization** | [arXiv 2019.04](https://www.alphaxiv.org/abs/1904.02750) | — |
| 2019 | **How to pick the domain randomization parameters for sim-to-real transfer of reinforcement learning policies?** | [arXiv 2019.03](https://www.alphaxiv.org/abs/1903.11774) | — |
| 2019 | **Domain Randomization for Active Pose Estimation** | [arXiv 2019.03](https://www.alphaxiv.org/abs/1903.03953) | — |
| 2018 | **Sim-to-Real via Sim-to-Sim: Data-efficient Robotic Grasping via Randomized-to-Canonical Adaptation Networks** | [arXiv 2018.12](https://www.alphaxiv.org/abs/1812.07252) | — |
| 2018 | **Structured Domain Randomization: Bridging the Reality Gap by Context-Aware Synthetic Data** | [arXiv 2018.10](https://www.alphaxiv.org/abs/1810.10093) | — |
| 2018 | **Policy Transfer with Strategy Optimization** | [arXiv 2018.10](https://www.alphaxiv.org/abs/1810.05751) | — |
| 2018 | **Closing the Sim-to-Real Loop: Adapting Simulation Randomization with Real World Experience** | [arXiv 2018.10](https://www.alphaxiv.org/abs/1810.05687) | — |
| 2018 | **AutoAugment: Learning Augmentation Policies from Data** | [arXiv 2018.05](https://www.alphaxiv.org/abs/1805.09501) | — |
| 2017 | **Sim-to-Real Transfer of Robotic Control with Dynamics Randomization** | [arXiv 2017.10](https://www.alphaxiv.org/abs/1710.06537) | [Implementation](https://github.com/little-nem/dynamic_randomization) |
| 2017 | **Domain Randomization and Generative Models for Robotic Grasping** | [arXiv 2017.10](https://www.alphaxiv.org/abs/1710.06425) | — |
| 2017 | **Mutual Alignment Transfer Learning** | [arXiv 2017.07](https://www.alphaxiv.org/abs/1707.07907) | — |
| 2017 | **Domain Randomization for Transferring Deep Neural Networks from Simulation to the Real World** | [arXiv 2017.03](https://www.alphaxiv.org/abs/1703.06907) | [Implementation](https://github.com/matwilso/domrand) |
| 2017 | **Preparing for the Unknown: Learning a Universal Policy with Online System Identification** | [arXiv 2017.02](https://www.alphaxiv.org/abs/1702.02453) | — |
| 2016 | **Unsupervised Pixel-Level Domain Adaptation with Generative Adversarial Networks** | [arXiv 2016.12](https://www.alphaxiv.org/abs/1612.05424) | [Implementation](https://github.com/rhythm92/Unsupervised-Pixel-Level-Domain-Adaptation-with-GAN) |
| 2016 | **Transfer from Simulation to Real World through Learning Deep Inverse Dynamics Model** | [arXiv 2016.10](https://www.alphaxiv.org/abs/1610.03518) | — |
| 2015 | **Adapting Deep Visuomotor Representations with Weak Pairwise Constraints** | [arXiv 2015.11](https://www.alphaxiv.org/abs/1511.07111) | — |
|   |   |   | [Back to top ↑](#table-of-contents) |

## 1.10 Simulators & Robot Dynamics

| Year | Title | Paper | GitHub |
|:----:|-------|-------|--------|
| 2026 | **Gym-Anything for Robotics: Scaling physical simulations with digital agents** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.40565) | [Project](https://gym-anything.github.io/robotics/)<br>[GitHub](https://github.com/gym-anything/robotics) |
| 2026 | **mjlab: A Lightweight Framework for GPU-Accelerated Robot Learning** | [arXiv 2026.01](https://www.alphaxiv.org/abs/2601.22074) | [Project](https://mujocolab.github.io/mjlab/nightly/)<br>[GitHub](https://github.com/mujocolab/mjlab) |
| 2025 | **Neural Robot Dynamics** | [arXiv 2025.08](https://www.alphaxiv.org/abs/2508.15755) | — |
| 2025 | **MuJoCo Playground** | [arXiv 2025.02](https://www.alphaxiv.org/abs/2502.08844) | [Project](https://playground.mujoco.org)<br>[GitHub](https://github.com/google-deepmind/mujoco_playground) |
| 2023 | **Orbit: A Unified Simulation Framework for Interactive Robot Learning Environments** | [arXiv 2023.01](https://www.alphaxiv.org/abs/2301.04195) | [Project](https://isaac-orbit.github.io)<br>[GitHub](https://github.com/isaac-sim/IsaacLab) |
| 2022 | **Accelerated Policy Learning with Parallel Differentiable Simulation** | [arXiv 2022.04](https://www.alphaxiv.org/abs/2204.07137) | [Project](https://short-horizon-actor-critic.github.io/)<br>[GitHub](https://github.com/NVlabs/DiffRL) |
| 2021 | **Isaac Gym: High Performance GPU-Based Physics Simulation For Robot Learning** | [arXiv 2021.08](https://www.alphaxiv.org/abs/2108.10470) | [Project](https://developer.nvidia.com/isaac-gym) |
| 2021 | **Brax -- A Differentiable Physics Engine for Large Scale Rigid Body Simulation** | [arXiv 2021.06](https://www.alphaxiv.org/abs/2106.13281) | [GitHub](https://github.com/google/brax) |
|   |   |   | [Back to top ↑](#table-of-contents) |
