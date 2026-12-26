# Awesome-Loco-Manipulation

[在线论文库](https://zihanwang0422.github.io/awesome-loco-manipulation/) · [每周 Paper](https://github.com/zihanwang0422/awesome-loco-manipulation/blob/main/WEEKLY.md) · [每周开源项目](https://github.com/zihanwang0422/awesome-loco-manipulation/blob/main/PROJECTS.md)

## Table of Contents

1. [Manipulation](manipulation.md)
2. [Dexterous Hand Manipulation](dexterous_manipulation.md)
3. [Locomotion](locomotion.md)
4. [Mobile Manipulation](#4-mobile-manipulation)
5. [Legged Loco-Manipulation](#5-legged-loco-manipulation)
6. [Whole-Body Control & Loco-Manipulation](#6-whole-body-control--loco-manipulation)
   - [6.1 Motion Tracking](#61-motion-tracking)
   - [6.2 Loco-Manipulation](#62-loco-manipulation)
     - [6.2.1 TeleOp](#621-teleop)
     - [6.2.2 Retargeting](#622-retargeting)
     - [6.2.3 Contact-Rich Loco-Manipulation](#623-contact-rich-loco-manipulation)
     - [6.2.4 Force-WBC](#624-force-wbc)
     - [6.2.5 VLA](#625-vlavision-language-action)
     - [6.2.6 WAM](#626-wamworld-action-models)
   - [6.3 Real2Sim & Parkour](#63-real2sim--parkour)
     - [6.3.1 Elevation Map Locomotion](#631-elevation-map-locomotion)
     - [6.3.2 Depth Locomotion](#632-depth-locomotion)
     - [6.3.3 Parkour](#633-parkour)
     - [6.3.4 Real2Sim](#634-real2sim)
   - [6.4 Behavior Foundation Models (BFM)](#64-behavior-foundation-models-bfm)
   - [6.5 VisionMimic / Sports](#65-visionmimic--sports)
     - [6.5.1 Pingpong](#651-pingpong)
     - [6.5.2 Tennis](#652-tennis)
     - [6.5.3 Badminton](#653-badminton)
     - [6.5.4 Football](#654-football)
     - [6.5.5 Basketball](#655-basketball)
   - [6.6 Humanoid Datasets & Benchmarks](#66-humanoid-datasets--benchmarks)
7. [Animation / Motion Synthesis](#7-animation--motion-synthesis)
   - [7.1 Mimic](#71-mimic)
   - [7.2 InterMimic](#72-intermimic)
   - [7.3 MeshMimic](#73-meshmimic)
   - [7.4 MimicGen](#74-mimicgen)
     - [7.4.1 Kinematic Motion Generation](#741-kinematic-motion-generation)
     - [7.4.2 Latent Motion Generation](#742-latent-motion-generation)
     - [7.4.3 Physics-Based Latent Skill / Generative Controller](#743-physics-based-latent-skill--generative-controller)
     - [7.4.4 Physics-Based Tracking / Planning / Control](#744-physics-based-tracking--planning--control)
     - [7.4.5 Supporting Motion Models](#745-supporting-motion-models)
8. [Supporting Methods](#8-supporting-methods)
   - [8.1 Visual Perception & 3D Reconstruction](#81-visual-perception--3d-reconstruction)
   - [8.2 Vision-Language & Language Models](#82-vision-language--language-models)
   - [8.3 Generative Models](#83-generative-models)
   - [8.4 Autonomous Driving](#84-autonomous-driving)
   - [8.5 Aerial Robotics](#85-aerial-robotics)
   - [8.6 Dynamics, Planning & Control](#86-dynamics-planning--control)
   - [8.7 Sim2Real & Domain Randomization](#87-sim2real--domain-randomization)
   - [8.8 Simulators & Robot Dynamics](#88-simulators--robot-dynamics)

## 4. Mobile Manipulation

| Year | Title | Paper | GitHub |
|:----:|-------|-------|--------|
| 2026 | **GazeSplat: Binding Instantaneous Gaze to Persistent Object Instances for Out-of-View Mobile Manipulation** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.36051) | — |
| 2026 | **AM-Bench: A Modular Simulation Suite and Benchmark for Aerial Manipulation Policy Learning** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.00641) | [GitHub](https://github.com/ambench/ambench) |
| 2026 | **DexRoam: Learning Mobile Bimanual Dexterous Manipulation from Egocentric Whole-Body Human Demonstrations** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.35761) | [Project](https://dexroam.github.io)<br>[GitHub](https://github.com/zhourui9813/DexRoam) |
| 2026 | **EBench: Elemental Diagnosis of Generalist Mobile Manipulation Policies** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.18239) | [GitHub](https://github.com/Sage-PhysicalAI/EBench) |
| 2026 | **WHOLE-MoMa** | [arXiv 2026.04](https://www.alphaxiv.org/abs/2604.12509) | — |
| 2025 | **SAGA: Open-World Mobile Manipulation via Structured Affordance Grounding** | [arXiv 2025.12](https://www.alphaxiv.org/abs/2512.12842) | — |
| 2025 | **CuriousBot: Interactive Mobile Exploration via Actionable 3D Relational Object Graph** | [arXiv 2025.01](https://www.alphaxiv.org/abs/2501.13338) | [Project](https://curiousbot.rai-inst.com) |
| 2025 | **Dynamic Object Goal Pushing with Mobile Manipulators through Model-Free Constrained Reinforcement Learning** | [arXiv 2025.02](https://www.alphaxiv.org/abs/2502.01546) | — |
| 2025 | **VidBot: Learning Generalizable 3D Actions from In-the-Wild 2D Human Videos for Zero-Shot Robotic Manipulation** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.07135) | [Project](https://hanzhic.github.io/vidbot-project/)<br>[GitHub](https://github.com/ethz-mrl/VidBot) |
| 2025– | **BEHAVIOR Robot Suite** | [arXiv 2025](https://www.alphaxiv.org/search?q=BEHAVIOR+Robot+Suite) | [Project](https://behavior-robot-suite.github.io/)<br>[GitHub](https://github.com/behavior-robot-suite/brs-algo) |
| 2025 | **BiGym** | [arXiv 2025](https://www.alphaxiv.org/search?q=BiGym) | [Project](https://chernyadev.github.io/bigym/)<br>[GitHub](https://github.com/chernyadev/bigym) |
| 2025 | **Open-World Mobile Manipulation** | [arXiv 2025](https://www.alphaxiv.org/search?q=Open-World+Mobile+Manipulation) | — |
| 2025 | **EMMA** | [arXiv 2025](https://www.alphaxiv.org/search?q=EMMA) | — |
| 2024 | **PARTNR: A Benchmark for Planning and Reasoning in Embodied Multi-agent Tasks** | [arXiv 2024.11](https://www.alphaxiv.org/abs/2411.00081) | [Project](https://aihabitat.org/partnr/)<br>[GitHub](https://github.com/facebookresearch/partnr-planner) |
| 2024 | **M2Diffuser: Diffusion-based Trajectory Optimization for Mobile Manipulation in 3D Scenes** | [arXiv 2024.10](https://www.alphaxiv.org/abs/2410.11402) | [Project](https://m2diffuser.github.io/)<br>[GitHub](https://github.com/m2diffuser/M2Diffuser) |
| 2024 | **UniDoorManip: Learning Universal Door Manipulation Policy Over Large-scale and Diverse Door Manipulation Environments** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.02604) | [Project](https://unidoormanip.github.io/)<br>[GitHub](https://github.com/sectionZ6/UniDoorManip) |
| 2024 | **Mobile ALOHA** | [arXiv 2024](https://www.alphaxiv.org/search?q=Mobile+ALOHA) | [Project](https://mobile-aloha.github.io/)<br>[GitHub](https://github.com/MarkFzp/mobile-aloha) |
| 2024 | **OK-Robot: What Really Matters in Integrating Open-Knowledge Models for Robotics** | [arXiv 2024](https://www.alphaxiv.org/search?q=OK-Robot%3A+What+Really+Matters+in+Integrating+Open-Knowledge+Models+for+Robotics) | [Project](https://ok-robot.github.io)<br>[GitHub](https://github.com/ok-robot/ok-robot) |
| 2024 | **MoMa-LLM: Language-Grounded Dynamic Scene Graphs for Interactive Object Search** | [arXiv 2024](https://www.alphaxiv.org/search?q=MoMa-LLM%3A+Language-Grounded+Dynamic+Scene+Graphs+for+Interactive+Object+Search) | [Project](https://moma-llm.cs.uni-freiburg.de)<br>[GitHub](https://github.com/robot-learning-freiburg/MoMa-LLM) |
| 2024 | **TidyBot++** | [arXiv 2024](https://www.alphaxiv.org/search?q=TidyBot%2B%2B) | [Project](https://tidybot2.github.io)<br>[GitHub](https://github.com/jimmyyhwu/tidybot2) |
| 2024 | **SPIN: Simultaneous Perception, Interaction and Navigation** | [arXiv 2024](https://www.alphaxiv.org/search?q=SPIN%3A+Simultaneous+Perception%2C+Interaction+and+Navigation) | — |
| 2024 | **Learning Generalizable Feature Fields for Mobile Manipulation** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.07563) | [Project](https://geff-b1.github.io/) |
| 2024 | **Catch It! Learning to Catch in Flight with Mobile Dexterous Hands** | [arXiv 2024.09](https://www.alphaxiv.org/abs/2409.10319) | [Project](https://mobile-dex-catch.github.io/)<br>[GitHub](https://github.com/hang0610/Catch_It) |
| 2024 | **Continuously Improving Mobile Manipulation with Autonomous Real-World RL** | [arXiv 2024.09](https://www.alphaxiv.org/abs/2409.20568) | [Project](https://continual-mobile-manip.github.io/) |
| 2024 | **Adaptive Language-Guided Abstraction from Contrastive Explanations** | [arXiv 2024.09](https://www.alphaxiv.org/abs/2409.08212) | [GitHub](https://github.com/rai-opensource/predicators) |
| 2023 | **TidyBot: Personalized Robot Assistance with Large Language Models** | [arXiv 2023.05](https://www.alphaxiv.org/abs/2305.05658) | [Project](https://tidybot.cs.princeton.edu)<br>[GitHub](https://github.com/jimmyyhwu/tidybot) |
| 2023 | **Keep it Upright: Model Predictive Control for Nonprehensile Object Transportation with Obstacle Avoidance on a Mobile Manipulator** | [arXiv 2023.05](https://www.alphaxiv.org/abs/2305.17484) | [GitHub](https://github.com/learnsyslab/upright)<br>[GitHub](https://github.com/adamheins/uplite) |
| 2023 | **HomeRobot: Open-Vocabulary Mobile Manipulation** | [arXiv 2023](https://www.alphaxiv.org/search?q=HomeRobot%3A+Open-Vocabulary+Mobile+Manipulation) | [Project](https://ovmm.github.io/)<br>[GitHub](https://github.com/facebookresearch/home-robot) |
| 2022 | **Learning Pneumatic Non-Prehensile Manipulation with a Mobile Blower** | [arXiv 2022.04](https://www.alphaxiv.org/abs/2204.02390) | [Project](https://learning-dynamic-manipulation.cs.princeton.edu)<br>[GitHub](https://github.com/jimmyyhwu/learning-dynamic-manipulation) |
|   |   |   | [Back to top ↑](#table-of-contents) |

## 5. Legged Loco-Manipulation

| Year | Title | Paper | GitHub |
|:----:|-------|-------|--------|
| 2026 | **Perceptive whole-body loco-manipulation in the wild** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.00607) | — |
| 2026 | **QLIMB: End-to-End Whole-Body Control for Quadruped Loco-Manipulation and Balance on Complex Terrains** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.04860) | [Project](https://qlimb-loco.github.io/Qlimb/) |
| 2026 | **WAM-Policy: World Action Models with On-Policy Distillation for Quadrupedal Loco-Manipulation** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.24011) | [Project](https://aigeeksgroup.github.io/WAM-Policy/)<br>[GitHub](https://github.com/AIGeeksGroup/WAM-Policy) |
| 2026 | **A Reach-to-Push Curriculum for Learning Non-Prehensile Loco-Manipulation Across Object Families** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.39775) | [Project](https://reach-to-push.github.io) |
| 2026 | **LocoPilot: Single-Operator Bilateral Teleoperation for Loco-Manipulation Policy Learning** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.27998) | [GitHub](https://github.com/iit-DLSLab/LocoPilot) |
| 2026 | **Solving a Giant Rubik's Cube with a Quadruped Robot** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.24610) | [Project](https://leggedrobotics.github.io/rubik-skills/) |
| 2026 | **Contact-Guided Exploration for Non-Prehensile Locomanipulation with Multi-Critic RL** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.28140) | [Project](https://tolomeis.github.io/contact-guided-exp/) |
| 2026 | **PAKE: Learning Whole-Body Loco-Manipulation with Partial Kinematic Embeddings** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.11041) | — |
| 2026 | **TAC-LOCO: Unified Whole-Body Control for Quadrupedal TACtile-Informed LOCO-Manipulation** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.10132) | — |
| 2026 | **FT-WBC: Learning Fault-Tolerant Whole-Body Control for Legged Loco-Manipulation** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.24466) | — |
| 2026 | **Learning Terrain-Aware Whole-Body Control for Perceptive Legged Loco-Manipulation** | [arXiv 2026.05](https://www.alphaxiv.org/abs/2605.31343) | — |
| 2026 | **Learning Tactile-Aware Quadrupedal Loco-Manipulation Policies** | [arXiv 2026.04](https://www.alphaxiv.org/abs/2604.27224) | — |
| 2026 | 🌟️ **Sumo: Dynamic and Generalizable Whole-Body Loco-Manipulation** | [arXiv 2026.04](https://www.alphaxiv.org/abs/2604.08508) | [Project](https://sumo.rai-inst.com)<br>[GitHub](https://github.com/rai-opensource/sumo) |
| 2026 | 🌟️ **BinWalker: Development and Field Evaluation of a Quadruped Manipulator Platform for Sustainable Litter Collection** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.10529) | [GitHub](https://github.com/iit-DLSLab/trash-collection-isaaclab) |
| 2026 | **ALORE: Autonomous Large-Object Rearrangement with a Legged Manipulator** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.04214) | [Project](https://zhihaibi.github.io/Alore/)<br>[GitHub](https://github.com/Zhihaibi/ALORE_Legged_Manipulator) |
| 2026 | **ODYSSEY: Open-World Quadruped Loco-Manipulation** | [arXiv 2026](https://www.alphaxiv.org/search?q=ODYSSEY%3A+Open-World+Quadruped+Loco-Manipulation) | — |
| 2026 | **Learning Dynamic Pick-and-Place for Legged Manipulators** | [arXiv 2026](https://www.alphaxiv.org/search?q=Learning+Dynamic+Pick-and-Place+for+Legged+Manipulators) | — |
| 2026 | **Calf-Integrated Arms for Whole-Body Loco-Manipulation** | [arXiv 2026](https://www.alphaxiv.org/search?q=Calf-Integrated+Arms+for+Whole-Body+Loco-Manipulation) | — |
| 2025 | **Whole-Body Inverse Dynamics MPC for Legged Loco-Manipulation** | [arXiv 2025.11](https://www.alphaxiv.org/abs/2511.19709) | [Project](https://lukasmolnar.github.io/wb-mpc-locoman/)<br>[GitHub](https://github.com/lukasmolnar/wb-mpc-locoman) |
| 2025 | **Latent Conditioned Loco-Manipulation Using Motion Priors** | [arXiv 2025.09](https://www.alphaxiv.org/abs/2509.16061) | [Project](https://gepetto.github.io/LaCoLoco/)<br>[GitHub](https://github.com/Gepetto/LaCoLoco) |
| 2025 | **Multi-Quadruped Cooperative Object Transport: Learning Decentralized Pinch-Lift-Move** | [arXiv 2025.09](https://www.alphaxiv.org/abs/2509.14342) | [Project](https://decplm.github.io)<br>[GitHub](https://github.com/osudrl/Decentralized-Pinch-Lift-Move) |
| 2025 | **Learning Multi-Stage Pick-and-Place with a Legged Mobile Manipulator** | [arXiv 2025.09](https://www.alphaxiv.org/abs/2509.03859) | [Project](https://horizonrobotics.github.io/gail/SLIM/) |
| 2025 | **MLM: Learning Multi-task Loco-Manipulation Whole-Body Control for Quadruped Robot with Arm** | [arXiv 2025.08](https://www.alphaxiv.org/abs/2508.10538) | — |
| 2025 | **Multi-critic Learning for Whole-body End-effector Twist Tracking** | [arXiv 2025.07](https://www.alphaxiv.org/abs/2507.08656) | [Project](https://multi-critic-locomanipulation.github.io/) |
| 2025 | **Efficient Learning of a Unified Policy for Whole-body Manipulation and Locomotion Skills** | [arXiv 2025.07](https://www.alphaxiv.org/abs/2507.04229) | [GitHub](https://github.com/11chens/SigLoMa-Code) |
| 2025 | 🌟️ **Versatile Loco-Manipulation through Flexible Interlimb Coordination** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.07876) | [GitHub](https://github.com/rai-opensource/relic) |
| 2025 | 🌟️ **Human2LocoMan: Learning Versatile Quadrupedal Manipulation with Human Pretraining** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.16475) | [Project](https://human2bots.github.io)<br>[GitHub](https://github.com/chrisyrniu/Human2LocoMan) |
| 2025 | **LocoTouch: Learning Dynamic Quadrupedal Transport with Tactile Sensing** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.23175) | [Project](https://linchangyi1.github.io/LocoTouch/)<br>[GitHub](https://github.com/linchangyi1/LocoTouch) |
| 2025 | 🌟️ **Learning a Unified Policy for Position and Force Control in Legged Loco-Manipulation** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.20829) | [GitHub](https://github.com/unified-force/UniFP) |
| 2025 | **RAMBO: RL-Augmented Model-Based Whole-Body Control for Loco-Manipulation** | [arXiv 2025.04](https://www.alphaxiv.org/abs/2504.06662) | [Project](https://jin-cheng.me/rambo.github.io/)<br>[GitHub](https://github.com/catachiii/rambo) |
| 2025 | **Interactive Navigation for Legged Manipulators with Learned Arm-Pushing Controller** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.01474) | — |
| 2025 | **Bridging the Sim-to-Real Gap for Athletic Loco-Manipulation** | [arXiv 2025.02](https://www.alphaxiv.org/abs/2502.10894) | [Project](https://uan.csail.mit.edu)<br>[GitHub](https://github.com/nolie-rolie/athletic-loco-manipulation) |
| 2025 | **An Open Framework for Quadrupedal Loco-Manipulation with Unitree B1 + Z1** | [arXiv 2025](https://www.alphaxiv.org/search?q=An+Open+Framework+for+Quadrupedal+Loco-Manipulation+with+Unitree+B1+%2B+Z1) | — |
| 2025 | **SLIM: Sim-to-Real Legged Instructive Manipulation via Long-Horizon Visuomotor Learning** | [arXiv 2025.01](https://www.alphaxiv.org/abs/2501.09905) | — |
| 2024 | **Learning Whole-Body Loco-Manipulation for Omni-Directional Task Space Pose Tracking with a Wheeled-Quadrupedal-Manipulator** | [arXiv 2024.12](https://www.alphaxiv.org/abs/2412.03012) | [Project](https://clearlab-sustech.github.io/RFM_loco_mani/) |
| 2024 | **WildLMa: Long Horizon Loco-Manipulation in the Wild** | [arXiv 2024.11](https://www.alphaxiv.org/abs/2411.15131) | [Project](https://wildlma.github.io/) |
| 2024 | **Learning Multi-Agent Loco-Manipulation for Long-Horizon Quadrupedal Pushing** | [arXiv 2024.11](https://www.alphaxiv.org/abs/2411.07104) | [Project](https://collaborative-mapush.github.io/)<br>[GitHub](https://github.com/collaborative-mapush/MAPush) |
| 2024 | **QuadWBG: Generalizable Quadrupedal Whole-Body Grasping** | [arXiv 2024.11](https://www.alphaxiv.org/abs/2411.06782) | [GitHub](https://github.com/javokhirajabov/quadwbg) |
| 2024 | **Helpful DoggyBot: Open-World Object Fetching using Legged Robots and Vision-Language Models** | [arXiv 2024.10](https://www.alphaxiv.org/abs/2410.00231) | [Project](https://helpful-doggybot.github.io/)<br>[GitHub](https://github.com/WooQi57/Helpful-Doggybot) |
| 2024 | 🌟️ **Whole-body End-Effector Pose Tracking** | [arXiv 2024.09](https://www.alphaxiv.org/abs/2409.16048) | - |
| 2024 | **Perceptive Pedipulation with Local Obstacle Avoidance** | [arXiv 2024.09](https://www.alphaxiv.org/abs/2409.07195) | — |
| 2024 | **Learning to Open and Traverse Doors with a Legged Manipulator** | [arXiv 2024.09](https://www.alphaxiv.org/abs/2409.04882) | [GitHub](https://github.com/danisotelo/qm_door) |
| 2024 | 🌟️ **Jacta: A Versatile Planner for Learning Dexterous and Whole-body Manipulation** | [arXiv 2024.08](https://www.alphaxiv.org/abs/2408.01258) | [Project](https://jacta-manipulation.github.io/)<br>[GitHub](https://github.com/rai-opensource/jacta-manipulation) |
| 2024 | 🌟️ **UMI on Legs: Making Manipulation Policies Mobile with Manipulation-Centric Whole-body Controllers** | [arXiv 2024.07](https://www.alphaxiv.org/abs/2407.10353) | [Project](https://umi-on-legs.github.io/)<br>[GitHub](https://github.com/real-stanford/umi-on-legs) |
| 2024 | 🌟️ **Learning Force Control for Legged Manipulation** | [arXiv 2024.05](https://www.alphaxiv.org/abs/2405.01402) | [GitHub](https://github.com/Improbable-AI/learning-compliance) |
| 2024 | **Learning Visual Quadrupedal Loco-Manipulation from Demonstrations** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.20328) | [Project](https://zhengmaohe.github.io/leg-manip/) |
| 2024 | **LocoMan: Advancing Versatile Quadrupedal Dexterity with Lightweight Loco-Manipulators** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.18197) | [Project](https://linchangyi1.github.io/LocoMan/)<br>[GitHub](https://github.com/linchangyi1/LocoMan) |
| 2024 | 🌟️ **RoboDuet: Learning a Cooperative Policy for Whole-body Legged Loco-Manipulation** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.17367) | [Project](https://locomanip-duet.github.io/)<br>[GitHub](https://github.com/locomanip-duet/RoboDuet) |
| 2024 | 🌟️ **Visual Whole-Body Control for Legged Loco-Manipulation** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.16967) | [Project](https://wholebody-b1.github.io)<br>[GitHub](https://github.com/Ericonaldo/visual_wholebody) |
| 2024 | 🌟️ **Arm-Constrained Curriculum Learning for Loco-Manipulation of the Wheel-Legged Robot** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.16535) | [Project](https://acodedog.github.io/wheel-legged-loco-manipulation/)<br>[GitHub](https://github.com/aCodeDog/legged-robots-manipulation) |
| 2024 | **Arm-Constrained Curriculum Learning for Loco-Manipulation of the Wheel-Legged Robot** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.16535) | [Project](https://acodedog.github.io/wheel-legged-loco-manipulation/)<br>[GitHub](https://github.com/aCodeDog/legged-robots-manipulation) |
| 2024 | 🌟️ **Practice Makes Perfect: Planning to Learn Skill Parameter Policies** | [arXiv 2024.02](https://www.alphaxiv.org/abs/2402.15025) | [Project](https://ees.csail.mit.edu)<br>[GitHub](https://github.com/rai-opensource/predicators) |
| 2024 | **Whole-Body Dynamic Throwing with Legged Manipulators** | [arXiv 2024](https://www.alphaxiv.org/search?q=Whole-Body+Dynamic+Throwing+with+Legged+Manipulators) | — |
| 2023 | **Curiosity-Driven Learning of Joint Locomotion and Manipulation Tasks** | [Paper 2023.11](https://proceedings.mlr.press/v229/schwarke23a.html) | — |
| 2023 | **GAMMA: Graspability-Aware Mobile MAnipulation Policy Learning based on Online Grasping Pose Fusion** | [arXiv 2023.09](https://www.alphaxiv.org/abs/2309.15459) | [Project](https://pku-epic.github.io/GAMMA/)<br>[GitHub](https://github.com/user432/gamma) |
| 2023 | **Versatile Multi-Contact Planning and Control for Legged Loco-Manipulation** | [arXiv 2023.08](https://www.alphaxiv.org/abs/2308.09179) | — |
| 2023 | **Manipulator as a Tail: Promoting Dynamic Stability for Legged Locomotion** | [arXiv 2023.05](https://www.alphaxiv.org/abs/2305.01648) | — |
| 2023 | **Event-based Agile Object Catching with a Quadrupedal Robot** | [arXiv 2023.03](https://www.alphaxiv.org/abs/2303.17479) | — |
| 2023 | **Legs as Manipulator: Pushing Quadrupedal Agility Beyond Locomotion** | [arXiv 2023.03](https://www.alphaxiv.org/abs/2303.11330) | [Project](https://robot-skills.github.io) |
| 2023 | **Pedipulate: Enabling Manipulation Skills using a Quadruped Robot's Leg** | [arXiv 2023](https://www.alphaxiv.org/search?q=Pedipulate%3A+Enabling+Manipulation+Skills+using+a+Quadruped+Robot's+Leg) | — |
| 2022 | 🌟️ **Deep Whole-Body Control: Learning a Unified Policy for Manipulation and Locomotion** | [arXiv 2022.10](https://www.alphaxiv.org/abs/2210.10044) | [Project](https://manipulation-locomotion.github.io/)<br>[GitHub](https://github.com/MarkFzp/Deep-Whole-Body-Control) |
|   |   |   | [Back to top ↑](#table-of-contents) |

## 6. Whole-Body Control & Loco-Manipulation

### [6.1 Motion Tracking](#71-mimic)

| Year | Title | Paper | GitHub |
|:----:|-------|-------|--------|
| 2026 | **HomeBody: A Humanoid That Explores, Remembers, and Acts on Its Own** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.36163) | [Project](https://tml.stanford.edu/homebody/)<br>[GitHub](https://github.com/Stanford-TML/homebody) |
| 2026 | **Super Visual Mimic: Learning Perceptive Humanoid Control in Hours** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.23596) | [Project](https://supervisualmimic.github.io)<br>[GitHub](https://github.com/SuperVisualMimic/SuperVisualMimic) |
| 2026 | **UpMimic: Unified Physical Grounding of Heterogeneous Motion and Diverse Shapes in Human-Object Interaction** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.17239) | [Project](https://yuxuan-xue.com/upmimic/) |
| 2026 | **Forget-Me-Not: Long-horizon Visual Memory for Humanoid Control with Large-Scale Reinforcement Learning** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.12774) | — |
| 2026 | **BlinkMimic: Training a Humanoid Motion Tracker in Minutes on a Single GPU** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.16422) | [GitHub](https://github.com/fuyichen0725/blinkmimic) |
| 2026 | **XMimic and XSoma: Learning Humanoid Motion Tracking and Locomotion in Under a Minute** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.20452) | [GitHub](https://github.com/nico-bohlinger/xmimic) |
| 2026 | **Holosoma-Tracker: Open, Reproducible, and Deployable Humanoid Whole-body Tracking** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.40248) | [GitHub](https://github.com/amazon-far/holosoma) |
| 2026 | **FMP: Flow-Matching Motion Prior for Humanoid Control** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.38630) | [Project](https://fmp-humanoid.github.io/) |
| 2026 | **A Unified Inertial Encoder for Human and Humanoid Motion** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.10137) | [Project](https://unified-inertial-encoder.github.io/)<br>[GitHub](https://github.com/amazon-far/Unified-Inertial-Encoder) |
| 2026 | **Perceptive Humanoid Motion from Simulation** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.06908) | [Project](https://apple-aiml-research.github.io/ml-halo/)<br>[GitHub](https://github.com/apple-aiml-research/ml-halo) |
| 2026 | **$\nabla$Mimic: Ultra-Efficient Humanoid Control with Differentiable Simulation** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.41654) | [Project](https://sailab.ai/nablamimic/)<br>[GitHub](https://github.com/sailab-ai/NablaMimic) |
| 2026 | **GRAFT: Geometry-Aware Residual Adaptation for Foundation Trackers** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.36507) | [Project](https://graft-humanoid.github.io) |
| 2026 | **Whole-Body Humanoid Control via Stochastic Motion Tokenization** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.36452) | — |
| 2026 | **HumanoidNDM: Closing the Training-Deployment Gap of Motion Tracking via Humanoid Neural Dynamics Model** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.34126) | [Project](https://pku-epic.github.io/HumanoidNDM/)<br>[GitHub](https://github.com/shenbiachao/HumanoidNDM) |
| 2026 | **ViT-H: Generative Video-To-Humanoid Control with Motion Tracking Feedback** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.32966) | [Project](https://awfuact.github.io/vit-h/)<br>[GitHub](https://github.com/mileret/ViT-H-release) |
| 2026 | **Test-Time Motion Steering for Perceptive Humanoid Fall Recovery** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.30061) | [Project](https://osheraz.github.io/RISE/) |
| 2026 | **SuperMimic: Scaling Humanoid Whole-Body Control with One Differentiable World Model** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.28480) | [Project](https://supermimic.github.io)<br>[GitHub](https://github.com/emoPointer/supermimic_manipulation)<br>[GitHub](https://github.com/HybridRobotics/supermimic) |
| 2026 | **SWAP: Test-Time Steerable Humanoid Whole-Body Collision Avoidance** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.25711) | [Project](https://iscoyizj.github.io/SWAP-steerable-humanoid-oa-website/) |
| 2026 | **Vision as Proprioception: Estimating Humanoid Robot Pose from Video** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.25288) | [Project](https://siplab.org/projects/HumanoidPose)<br>[GitHub](https://github.com/eth-siplab/HumanoidPose) |
| 2026 | **FAITH: Feasibility-Aware Safety-Filtered RL for High-Dimensional Systems** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.12432) | — |
| 2026 | **HuMBLE: Human Motion-Driven Behavior Learning for Embodied Locomotion** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.10489) | — |
| 2026 | **Humanoid Safe Stop via Learned Stoppability Value** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.02358) | — |
| 2026 | **Contact-Constrained Lower-Limb Joint-Offset Calibration for Humanoid Robots** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.02306) | — |
| 2026 | **FOCUS: Foot Observation Confidence for Robust Humanoid Proprioceptive Odometry** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.02222) | — |
| 2026 | **HumanTracker: Towards Comprehensive and Human-Aligned Motion Tracking Benchmark** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.13555) | [Project](https://dairuliu.github.io/humantracker/)<br>[GitHub](https://github.com/GalaxyGeneralRobotics/HumanTracker) |
| 2026 | **StableMimic: Smooth Human-Like Recovery for Humanoid Motion Tracking - Learning Beyond the Tracking Distribution for Structured Post-Fall Behavior** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.02385) | — |
| 2026 | **Extreme-RGMT: Continual Learning of Highly Dynamic Skills for Robust Generalist Humanoid Control** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.20110) | — |
| 2026 | **PressMimic: Pressure-Guided Motion Capture and Control for Humanoid Robot Imitation** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.26741) | — |
| 2026 | **M3imic: Learning a Versatile Whole-Body Controller for Multimodal Motion Mimicking** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.04829) | [GitHub](https://github.com/Renforce-Dynamics/MultiModalWBC) |
| 2026 | **SPRINT: Efficient Spectral Priors for Humanoid Athletic Sprints** | [arXiv 2026.05](https://www.alphaxiv.org/abs/2605.28549) | — |
| 2026 | **HoloMotion-1 Technical Report** | [arXiv 2026.05](https://www.alphaxiv.org/abs/2605.15336) | [GitHub](https://github.com/HorizonRobotics/HoloMotion) |
| 2026 | **Heracles: Bridging Precise Tracking and Generative Synthesis for General Humanoid Control** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.27756) | — |
| 2026 | **Chasing Autonomy: Dynamic Retargeting and Control Guided RL for Performant and Controllable Humanoid Running** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.25902) | [GitHub](https://github.com/Zolkin1/robot_rl) |
| 2026 | **PCHC: Enabling Preference Conditioned Humanoid Control via Multi-Objective Reinforcement Learning** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.24047) | — |
| 2026 | **SPARK: Skeleton-Parameter Aligned Retargeting on Humanoid Robots with Kinodynamic Trajectory Optimization** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.11480) | — |
| 2026 | 🌟️ **HUSKY: Humanoid Skateboarding System via Physics-Aware Whole-Body Control** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.03205) | [Project](https://husky-humanoid.github.io/)<br>[GitHub](https://github.com/TeleHuman/humanoid_skateboarding) |
| 2026 | **VIGOR: Visual Goal-In-Context Inference for Unified Humanoid Fall Safety** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.16511) | [Project](https://vigor2026.github.io/)<br>[GitHub](https://github.com/osheraz/vigor) |
| 2026 | 🌟️ **OmniXtreme: Breaking the Generality Barrier in High-Dynamic Humanoid Control** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.23843) | [Project](https://extreme-humanoid.github.io/)<br>[GitHub](https://github.com/Perkins729/OmniXtreme) |
| 2026 | **OmniTrack: General Motion Tracking via Physics-Consistent Reference** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.23832) | [Project](https://omnitrack-humanoid.github.io/)<br>[GitHub](https://github.com/OmniTrack-Humanoid/OmniTrack) |
| 2026 | **A Kung Fu Athlete Bot That Can Do It All Day: Highly Dynamic, Balance-Challenging Motion Dataset and Autonomous Fall-Resilient Tracking** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.13656) | [Project](https://kungfuathletebot.github.io/)<br>[GitHub](https://github.com/NPCLEI/KungFuAthleteBot) |
| 2026 | **General Humanoid Whole-Body Control via Pretraining and Fast Adaptation** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.11929) | [Project](https://beingbeyond.github.io/FAST/)<br>[GitHub](https://github.com/BeingBeyond/FAST) |
| 2026 | 🌟️ **ZEST: Zero-shot Embodied Skill Transfer for Athletic Robot Control** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.00401) | — |
| 2026 | **Robust and Generalized Humanoid Motion Tracking** | [arXiv 2026.01](https://www.alphaxiv.org/abs/2601.23080) | — |
| 2026 | **UFO: An Unsupervised Reinforcement Learning Framework for Humanoid Control** | [Paper 2026](https://roboparty.github.io/UFO/assets/UFO.pdf) | [Project](https://roboparty.github.io/UFO/)<br>[GitHub](https://github.com/Roboparty/UFO) |
| 2026 | **MorphMimic: Morphology-Conditioned World Model and Policy Sharing Across Humanoids** | [Paper 2026](https://lzyang2000.github.io/morphmimic/static/morphmimic.pdf) | [Project](https://lzyang2000.github.io/morphmimic/)<br>[GitHub](https://github.com/lzyang2000/morphmimic) |
| 2026 | **AnyMotion: One Declarative Trajectory Optimizer for Cross-Morphology Acrobatics and Multi-Body Tasks** | [Paper 2026](https://github.com/fan-ziqi/anymotion/releases/latest/download/paper.pdf) | [Project](https://fan-ziqi.github.io/anymotion/)<br>[GitHub](https://github.com/fan-ziqi/anymotion) |
| 2025 | **Learning to Get Up Across Morphologies: Zero-Shot Recovery with a Unified Humanoid Policy** | [arXiv 2025.12](https://www.alphaxiv.org/abs/2512.12230) | [GitHub](https://github.com/utra-robosoccer/unified-humanoid-getup) |
| 2025 | **PvP: Data-Efficient Humanoid Robot Learning with Proprioceptive-Privileged Contrastive Representations** | [arXiv 2025.12](https://www.alphaxiv.org/abs/2512.13093) | — |
| 2025 | **Discovering Self-Protective Falling Policy for Humanoid Robot via Deep Reinforcement Learning** | [arXiv 2025.12](https://www.alphaxiv.org/abs/2512.01336) | — |
| 2025 | **SafeFall: Learning Protective Control for Humanoid Robots** | [arXiv 2025.11](https://www.alphaxiv.org/abs/2511.18509) | — |
| 2025 | **Robot Crash Course: Learning Soft and Stylized Falling** | [arXiv 2025.11](https://www.alphaxiv.org/abs/2511.10635) | — |
| 2025 | **Unified Humanoid Fall-Safety Policy from a Few Demonstrations** | [arXiv 2025.11](https://www.alphaxiv.org/abs/2511.07407) | [Project](https://firm2025.github.io/) |
| 2025 | **Agility Meets Stability: Versatile Humanoid Control with Heterogeneous Data** | [arXiv 2025.11](https://www.alphaxiv.org/abs/2511.17373) | [Project](https://opendrivelab.com/AMS/)<br>[GitHub](https://github.com/OpenDriveLab/AMS) |
| 2025 | **Switch-JustDance: Benchmarking Whole Body Motion Tracking Controllers Using a Commercial Console Game** | [arXiv 2025.11](https://www.alphaxiv.org/abs/2511.17925) | — |
| 2025 | **Towards Adaptable Humanoid Control via Adaptive Motion Tracking** | [arXiv 2025.10](https://www.alphaxiv.org/abs/2510.14454) | [Project](https://taohuang13.github.io/adamimic.github.io/)<br>[GitHub](https://github.com/InternRobotics/AdaMimic) |
| 2025 | 🌟️ **Track Any Motions under Any Disturbances** | [arXiv 2025.09](https://www.alphaxiv.org/abs/2509.13833) | [Project](https://zzk273.github.io/Any2Track/)<br>[GitHub](https://github.com/GalaxyGeneralRobotics/OpenTrack) |
| 2025 | **A Scalable Whole-body Motion Transfer via Implicit Kinodynamic Motion Retargeting** | [arXiv 2025.09](https://www.alphaxiv.org/abs/2509.15443) | [Project](https://cybercal.github.io/webpage.ikmr/)<br>[GitHub](https://github.com/Cybercal/IKMR) |
| 2025 | **KungfuBot2: Learning Versatile Motion Skills for Humanoid Whole-Body Control** | [arXiv 2025.09](https://www.alphaxiv.org/abs/2509.16638) | [Project](https://kungfubot2-humanoid.github.io)<br>[GitHub](https://github.com/TeleHuman/PBHC) |
| 2025 | 🌟️ **BeyondMimic: From Motion Tracking to Versatile Humanoid Control via Guided Diffusion** | [arXiv 2025.08](https://www.alphaxiv.org/abs/2508.08241) | [Project](https://beyondmimic.github.io/)<br>[GitHub](https://github.com/HybridRobotics/whole_body_tracking) |
| 2025 | **Keep on Going: Learning Robust Humanoid Motion Skills via Selective Adversarial Training** | [arXiv 2025.07](https://www.alphaxiv.org/abs/2507.08303) | — |
| 2025 | **UniTracker: Learning Universal Whole-Body Motion Tracker for Humanoid Robots** | [arXiv 2025.07](https://www.alphaxiv.org/abs/2507.07356) | — |
| 2025 | 🌟️ **KungfuBot: Physics-Based Humanoid Whole-Body Control for Learning Highly-Dynamic Skills** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.12851) | [Project](https://kungfubot.github.io/)<br>[GitHub](https://github.com/TeleHuman/PBHC) |
| 2025 | **GMT: General Motion Tracking for Humanoid Whole-Body Control** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.14770) | [Project](https://gmt-humanoid.github.io)<br>[GitHub](https://github.com/zixuan417/humanoid-general-motion-tracking) |
| 2025 | **From Experts to a Generalist: Toward General Whole-Body Control for Humanoid Robots** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.12779) | [Project](https://beingbeyond.github.io/BumbleBee/)<br>[GitHub](https://github.com/BeingBeyond/BumbleBee) |
| 2025 | **Learning Motion Skills with Adaptive Assistive Curriculum Force in Humanoid Robots** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.23125) | — |
| 2025 | **HuB: Learning Extreme Humanoid Balance** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.07294) | [Project](https://hub-robot.github.io) |
| 2025 | **SMAP: Self-supervised Motion Adaptation for Physically Plausible Humanoid Whole-body Control** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.19463) | [GitHub](https://github.com/Maxwell-Zhao/SMAP) |
| 2025 | **Adversarial Locomotion and Motion Imitation for Humanoid Policy Learning** | [arXiv 2025.04](https://www.alphaxiv.org/abs/2504.14305) | [Project](https://almi-humanoid.github.io)<br>[GitHub](https://github.com/TeleHuman/ALMI-Open) |
| 2025 | **HWC-Loco: A Hierarchical Whole-Body Control Approach to Robust Humanoid Locomotion** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.00923) | [Project](https://simonlinsx.github.io/HWC_Loco/)<br>[GitHub](https://github.com/EDEM-AI/HWC_Loco) |
| 2025 | **Learning Getting-Up Policies for Real-World Humanoid Robots** | [arXiv 2025.02](https://www.alphaxiv.org/abs/2502.12152) | [Project](https://humanoid-getup.github.io/)<br>[GitHub](https://github.com/RunpeiDong/humanup) |
| 2025 |  🌟️ **ASAP: Aligning Simulation and Real-World Physics for Learning Agile Humanoid Whole-Body Skills** | [arXiv 2025.02](https://www.alphaxiv.org/abs/2502.01143) | [Project](https://agile.human2humanoid.com/)<br>[GitHub](https://github.com/LeCAR-Lab/ASAP) |
| 2025 |  🌟️ **Learning Humanoid Standing-up Control across Diverse Postures** | [arXiv 2025.02](https://www.alphaxiv.org/abs/2502.08378) | [Project](https://taohuang13.github.io/humanoid-standingup.github.io/)<br>[GitHub](https://github.com/OpenRobotLab/HoST) |
| 2025 | **A Unified and General Humanoid Whole-Body Controller for Versatile Locomotion** | [arXiv 2025.02](https://www.alphaxiv.org/abs/2502.03206) | [Project](https://hugwbc.github.io/)<br>[GitHub](https://github.com/apexrl/HugWBC) |
| 2025 | **HiFAR: Multi-Stage Curriculum Learning for High-Dynamics Humanoid Fall Recovery** | [arXiv 2025.02](https://www.alphaxiv.org/abs/2502.20061) | [GitHub](https://github.com/Hi-FAR/HiFAR) |
| 2025 | **Embrace Collisions: Humanoid Shadowing for Deployable Contact-Agnostics Motions** | [arXiv 2025.02](https://www.alphaxiv.org/abs/2502.01465) | — |
| 2024 |  🌟️ **ExBody2: Advanced Expressive Humanoid Whole-Body Control** | [arXiv 2024.12](https://www.alphaxiv.org/abs/2412.13196) | [Project](https://exbody2.github.io)<br>[GitHub](https://github.com/edpsw/exbody2) |
| 2024 | **Learning from Massive Human Videos for Universal Humanoid Pose Control** | [arXiv 2024.12](https://www.alphaxiv.org/abs/2412.14172) | [Project](https://usc-gvl.github.io/UH-1/)<br>[GitHub](https://github.com/sihengz02/UH-1) |
| 2024 |  🌟️ **HOVER: Versatile Neural Whole-Body Controller for Humanoid Robots** | [arXiv 2024.10](https://www.alphaxiv.org/abs/2410.21229) | [Project](https://hover-versatile-humanoid.github.io/)<br>[GitHub](https://github.com/NVlabs/HOVER) |
| 2024 | **OKAMI: Teaching Humanoid Robots Manipulation Skills through Single Video Imitation** | [arXiv 2024.10](https://www.alphaxiv.org/abs/2410.11792) | [Project](https://ut-austin-rpl.github.io/OKAMI/)<br>[GitHub](https://github.com/UT-Austin-RPL/OKAMI) |
| 2024 |  🌟️ **Expressive Whole-Body Control for Humanoid Robots** | [arXiv 2024.02](https://www.alphaxiv.org/abs/2402.16796) | [Project](https://expressive-humanoid.github.io)<br>[GitHub](https://github.com/chengxuxin/expressive-humanoid) |
|   |   |   | [Back to top ↑](#table-of-contents) |

### [6.2 Loco-Manipulation](#72-intermimic)

按任务、控制目标与动作生成方式分类：6.2.3 侧重交互任务与接触策略，6.2.4 侧重力控和柔顺 WBC；视觉语言策略与世界动作模型分别见 6.2.5、6.2.6。

### 6.2.1 TeleOp

| Year | Title | Paper | GitHub |
|:----:|-------|-------|--------|
| 2026 | **EgoTrack: Learning Humanoid Loco-Manipulation from Human Egocentric Demonstrations** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.25410) | [GitHub](https://github.com/blinleaf/EgoTrack) |
| 2026 | **I3L: Iterative Interactive Imitation Learning for Whole-Body Mobile Manipulation** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.17748) | [Project](https://i-3l.github.io/)<br>[GitHub](https://github.com/i-3l/I3L) |
| 2026 | 🌟️ **NEXUS: Perceptive Whole-Body Control for Terrain-Adaptive Teleoperation** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.39000) | [Project](https://nexus-humanoid.github.io/) |
| 2026 | **EgoAlign: Bridging the Human-Humanoid Gap for Long-Range Loco-Manipulation** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.38046) | [Project](https://lambdahumanoid.github.io/EgoAlign/)<br>[GitHub](https://github.com/LambdaHumanoid/EgoAlign) |
| 2026 | 🌟️ **EgoHumanoid-V2: Human-to-Humanoid Transfer of Coordinated Whole-Body Skills for Loco-Manipulation** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.37181) | [Project](https://opendrivelab.com/EgoHumanoid-V2/)<br>[GitHub](https://github.com/OpenDriveLab/EgoHumanoid-V2) |
| 2026 | **GAE: General Action Expert for Real-Time Humanoid Teleoperation** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.34233) | [Project](https://wangyf0928.github.io/gae-wlrobotics/) |
| 2026 | **SPOT: Spatial Perception-Oriented Long-Horizon Humanoid Teleoperation** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.07933) | — |
| 2026 | **Teleopit: A Full-Embodiment Humanoid Teleoperation System** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.01834) | [Project](https://botrunner64.github.io/teleopit-page/)<br>[GitHub](https://github.com/BotRunner64/Teleopit) |
| 2026 | 🌟️ **HEFT: Heavy-Payload Full-size Humanoid Teleoperation with Privileged Motion Guidance and Windowed Payload Curriculum** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.02332) | [Project](https://heft.axell.top/) |
| 2026 | **AnyBody: Free-Form Whole-Body Humanoid Control from Arbitrary Keypoint Guidance** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.29209) | — |
| 2026 | **CWI: Composite Humanoid Whole-Body Imitation System for Loco-manipulation** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.27676) | [Project](https://cwi-ral.github.io/CWI-RAL-Webpage/) |
| 2026 | **HumanoidUMI: Bridging Robot-Free Demonstrations and Humanoid Whole-Body Manipulation** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.27239) | — |
| 2026 | **HALOMI: Learning Humanoid Loco-Manipulation with Active Perception from Human Demonstrations** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.18772) | — |
| 2026 | 🌟️ **OASIS: From Simulation Data Collection to Real-World Humanoid Loco-Manipulation** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.08548) | [Project](https://oasis-humanoid.github.io/)<br>[GitHub](https://github.com/TeleHuman/OASIS) |
| 2026 | 🌟️ **SIMPLE: Simulation-Based Policy Learning and Evaluation for Humanoid Loco-manipulation** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.08278) | [Project](https://psi-lab.ai/SIMPLE/)<br>[GitHub](https://github.com/physical-superintelligence-lab/SIMPLE) |
| 2026 | **MIRROR: Visual Motion Imitation via Real-time Retargeting and Teleoperation with Parallel Differential Inverse Kinematics** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.23995) | [Project](https://caltech-amber.github.io/mirror/)<br>[GitHub](https://github.com/junhengl/mirror) |
| 2026 | **Active Stereo-Camera Outperforms Multi-Sensor Setup in ACT Imitation Learning for Humanoid Manipulation** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.28422) | [GitHub](https://github.com/kuehnrobin/UAF_unitree_g1) |
| 2026 | 🌟️ **OmniClone: Engineering a Robust, All-Rounder Whole-Body Humanoid Teleoperation System** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.14327) | [Project](https://omniclone.github.io/)<br>[GitHub](https://github.com/yixxuan-li/OmniClone) |
| 2026 | 🌟️ **HumDex: Humanoid Dexterous Manipulation Made Easy** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.12260) | [Project](https://psi-lab.ai/humdex/)<br>[GitHub](https://github.com/physical-superintelligence-lab/humdex) |
| 2026 | **CLOT: Closed-Loop Global Motion Tracking for Whole-Body Humanoid Teleoperation** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.15060) | [GitHub](https://github.com/zhutengjie/CLOT) |
| 2026 | **ExtremControl: Low-Latency Humanoid Teleoperation with Direct Extremity Control** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.11321) | [Project](https://extremcontrol.github.io/)<br>[GitHub](https://github.com/UMass-Embodied-AGI/Genesis-Humanoid/tree/extremcontrol) |
| 2026 | 🌟️ **EgoHumanoid: Unlocking In-the-Wild Loco-Manipulation with Robot-Free Egocentric Demonstration** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.10106) | [Project](https://opendrivelab.com/EgoHumanoid/)<br>[GitHub](https://github.com/OpenDriveLab/EgoHumanoid) |
| 2026 | **TeleGate: Whole-Body Humanoid Teleoperation via Gated Expert Selection with Motion Prior** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.09628) | [Project](https://anywitresearch.github.io/TeleGate/) |
| 2026 | 🌟️ **MOSAIC: Bridging the Sim-to-Real Gap in Generalist Humanoid Motion Tracking and Teleoperation with Rapid Residual Adaptation** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.08594) | [Project](https://baai-humanoid.github.io/MOSAIC/)<br>[GitHub](https://github.com/BAAI-Humanoid/MOSAIC) |
| 2026 | 🌟️ **Humanoid Manipulation Interface: Humanoid Whole-Body Manipulation from Robot-Free Demonstrations** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.06643) | [Project](https://humanoid-manipulation-interface.github.io)<br>[GitHub](https://github.com/Richard-coder-Nai/HuMI) |
| 2025 | 🌟️🌟️ **SONIC: Supersizing Motion Tracking for Natural Humanoid Whole-Body Control** | [arXiv 2025.11](https://www.alphaxiv.org/abs/2511.07820) | [Project](https://nvlabs.github.io/GEAR-SONIC/)<br>[GitHub](https://github.com/NVlabs/GR00T-WholeBodyControl) |
| 2025 | 🌟️ **TWIST2: Scalable, Portable, and Holistic Humanoid Data Collection System** | [arXiv 2025.11](https://www.alphaxiv.org/abs/2511.02832) | [Project](https://twist-data.github.io)<br>[GitHub](https://github.com/amazon-far/TWIST2) |
| 2025 | **Humanoid Everyday: A Comprehensive Robotic Dataset for Open-World Humanoid Manipulation** | [arXiv 2025.10](https://www.alphaxiv.org/abs/2510.08807) | [GitHub](https://github.com/physical-superintelligence-lab/Humanoid-Everyday) |
| 2025 | **LapSurgie: Humanoid Robots Performing Surgery via Teleoperated Handheld Laparoscopy** | [arXiv 2025.10](https://www.alphaxiv.org/abs/2510.03529) | — |
| 2025 | **HumanoidExo: Scalable Whole-Body Humanoid Manipulation via Wearable Exoskeleton** | [arXiv 2025.10](https://www.alphaxiv.org/abs/2510.03022) | — |
| 2025 | **TrajBooster: Boosting Humanoid Whole-Body Manipulation via Trajectory-Centric Learning** | [arXiv 2025.09](https://www.alphaxiv.org/abs/2509.11839) | [Project](https://jiachengliu3.github.io/TrajBooster/)<br>[GitHub](https://github.com/jiachengliu3/OpenTrajBooster)<br>[GitHub](https://github.com/jiachengliu3/OpenWBC) |
| 2025 | **CHILD (Controller for Humanoid Imitation and Live Demonstration): a Whole-Body Humanoid Teleoperation System** | [arXiv 2025.08](https://www.alphaxiv.org/abs/2508.00162) | [Project](https://uiuckimlab.github.io/CHILD-pages/)<br>[GitHub](https://github.com/uiuckimlab/CHILD) |
| 2025 | **CLONE: Closed-Loop Whole-Body Humanoid Teleoperation for Long-Horizon Tasks** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.08931) | [Project](https://humanoid-clone.github.io/)<br>[GitHub](https://github.com/humanoid-clone/CLONE/) |
| 2025 | **TeleOpBench: A Simulator-Centric Benchmark for Dual-Arm Dexterous Teleoperation** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.12748) | [Project](https://gorgeous2002.github.io/TeleOpBench/)<br>[GitHub](https://github.com/cyjdlhy/TeleOpBench) |
| 2025 | **JAEGER: Dual-Level Humanoid Whole-Body Controller** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.06584) | [Project](https://beingbeyond.github.io/Jaeger/)<br>[GitHub](https://github.com/BeingBeyond/Jaeger) |
| 2025 | 🌟️ **AMO: Adaptive Motion Optimization for Hyper-Dexterous Humanoid Whole-Body Control** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.03738) | [Project](https://amo-humanoid.github.io)<br>[GitHub](https://github.com/OpenTeleVision/AMO) |
| 2025 | **TWIST: Teleoperated Whole-Body Imitation System** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.02833) | [Project](https://humanoid-teleop.github.io)<br>[GitHub](https://github.com/YanjieZe/TWIST) |
| 2025 | **NuExo: A Wearable Exoskeleton Covering all Upper Limb ROM for Outdoor Data Collection and Teleoperation of Humanoid Robots** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.10554) | — |
| 2025 | 🌟️ **HOMIE: Humanoid Loco-Manipulation with Isomorphic Exoskeleton Cockpit** | [arXiv 2025.02](https://www.alphaxiv.org/abs/2502.13013) | [Project](https://homietele.github.io/)<br>[GitHub](https://github.com/OpenRobotLab/OpenHomie) |
| 2024 | 🌟️ **Mobile-TeleVision: Predictive Motion Priors for Humanoid Whole-Body Control** | [arXiv 2024.12](https://www.alphaxiv.org/abs/2412.07773) | [Project](https://mobile-tv.github.io/)<br>[GitHub](https://github.com/OpenTeleVision/TeleVision) |
| 2024 | **ALOHA Unleashed: A Simple Recipe for Robot Dexterity** | [arXiv 2024.10](https://www.alphaxiv.org/abs/2410.13126) | — |
| 2024 | 🌟️ **Generalizable Humanoid Manipulation with 3D Diffusion Policies** | [arXiv 2024.10](https://www.alphaxiv.org/abs/2410.10803) | [Project](https://humanoid-manipulation.github.io)<br>[GitHub](https://github.com/YanjieZe/Improved-3D-Diffusion-Policy)<br>[GitHub](https://github.com/YanjieZe/Humanoid-Teleoperation) |
| 2024 | **High-Speed and Impact Resilient Teleoperation of Humanoid Robots** | [arXiv 2024.09](https://www.alphaxiv.org/abs/2409.04639) | — |
| 2024 | 🌟️ **BiGym: A Demo-Driven Mobile Bi-Manual Manipulation Benchmark** | [arXiv 2024.07](https://www.alphaxiv.org/abs/2407.07788) | [Project](https://chernyadev.github.io/bigym/)<br>[GitHub](https://github.com/chernyadev/bigym) |
| 2024 | 🌟️ **HumanPlus: Humanoid Shadowing and Imitation from Humans** | [arXiv 2024.06](https://www.alphaxiv.org/abs/2406.10454) | [Project](https://humanoid-ai.github.io/)<br>[GitHub](https://github.com/MarkFzp/humanplus) |
| 2024 | 🌟️ **OmniH2O: Universal and Dexterous Human-to-Humanoid Whole-Body Teleoperation and Learning** | [arXiv 2024.06](https://www.alphaxiv.org/abs/2406.08858) | [Project](https://omni.human2humanoid.com/)<br>[GitHub](https://github.com/LeCAR-Lab/human2humanoid) |
| 2024 | 🌟️ **Learning Human-to-Humanoid Real-Time Whole-Body Teleoperation** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.04436) | [Project](https://human2humanoid.com/)<br>[GitHub](https://github.com/LeCAR-Lab/human2humanoid) |
| 2023 | **Deep Imitation Learning for Humanoid Loco-manipulation through Human Teleoperation** | [arXiv 2023.09](https://www.alphaxiv.org/abs/2309.01952) | [Project](https://ut-austin-rpl.github.io/TRILL/)<br>[GitHub](https://github.com/UT-Austin-RPL/TRILL) |
| 2023 | **EgoPoser: Robust Real-Time Egocentric Pose Estimation from Sparse and Intermittent Observations Everywhere** | [arXiv 2023.08](https://www.alphaxiv.org/abs/2308.06493) | [Project](https://siplab.org/projects/EgoPoser)<br>[GitHub](https://github.com/eth-siplab/EgoPoser) |
| 2022 | **AvatarPoser: Articulated Full-Body Pose Tracking from Sparse Motion Sensing** | [arXiv 2022.07](https://www.alphaxiv.org/abs/2207.13784) | [Project](https://siplab.org/projects/AvatarPoser)<br>[GitHub](https://github.com/eth-siplab/AvatarPoser) |
|   |   |   | [Back to top ↑](#table-of-contents) |

### 6.2.2 Retargeting

| Year | Title                                                                                                                        | Paper                                                    | GitHub                                                             |
| :--: | ---------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------- | ------------------------------------------------------------------ |
| 2026 | **WholeDex: Hand Pose as an Interface for Whole-Body Dexterous Interaction Generation from Human Videos** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.13359) | — |
| 2026 | **BeyondContact: Function-Aware Retargeting of Human-Object Interactions to Humanoids and New Objects** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.08389) | [Project](https://daydreamer-f.github.io/BeyondContact/)<br>[GitHub](https://github.com/Daydreamer-f/BeyondContact) |
| 2026 | **EMR: Efficient and High-Fidelity Motion Retargeting for Humanoids and Dexterous Hands** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.03948) | [Project](https://rcl-robotics.github.io/emr-project/)<br>[GitHub](https://github.com/Beat-in-our-hearts/EMR) |
| 2026 | **EmbodyHOI: Embodiment-Aware Generation of Hand-Object Interactions for Humanoid Dexterous Manipulation** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.27242) | [Project](https://embodyhoi.github.io) |
| 2026 | **ExMR: Extremity Motion Refinement for Monocular Human Motion Capture** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.26213) | [Project](https://twehrbein.github.io/exmr-website/)<br>[GitHub](https://github.com/twehrbein/ExMR) |
| 2026 | **PriMoRetarget: Humanoid Motion Transfer Through Prioritized Motion Retargeting** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.12642) | [Project](https://nickioan.github.io/primoretarget-page/) |
| 2026 | **Dense Temporal Motion Retargeting for Legged Robots** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.38617) | [Project](https://jaeryeongnicolekim.com/Dense-Temporal-Motion-Retargeting-For-Legged-Robots/)<br>[GitHub](https://github.com/nicolejrkim/DTMR) |
| 2026 | **OTRetarget: Joint Robot and Object Motion Retargeting via Optimal Transport** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.36602) | — |
| 2026 | 🌟️ **HOI-Retarget: Contact-Centric Retargeting for Human-Object Interaction**                                               | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.34674) | [Project](https://shinben0327.github.io/hoi-retarget/)<br>[GitHub](https://github.com/leggedrobotics/hoi-retarget) |
| 2026 | 🌟️ **UMR: Unified Motion Retargeting for Humanoids with Learned Point Cloud Correspondence**                                | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.02134) | [GitHub](https://github.com/hanyang9/UMR)                          |
| 2026 | **WARP: Whole-Body Retargeting for Learning from Offline Human Demonstrations** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.29940) | [Project](https://warp-retargeting.github.io)<br>[GitHub](https://github.com/Euler-Rodrigues-Lab/WARP_retargeting) |
| 2026 | **Human2Humanoid: Physics-Aware Cross-Morphology Motion Retargeting for Humanoid Robots**                                    | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.03476) | [Project](https://huangtc233.github.io/human2humanoid_website/) |
| 2026 | 🌟️ **Direct Dynamic Retargeting for Humanoid Imitation Learning from Videos**                                               | [arXiv 2026.05](https://www.alphaxiv.org/abs/2605.23762) | [Project](https://gepetto.github.io/robot-motion/ddr/) |
| 2026 | 🌟️ **ReActor: Reinforcement Learning for Physics-Aware Motion Retargeting**                                                 | [arXiv 2026.05](https://www.alphaxiv.org/abs/2605.06593) | —                                                                  |
| 2026 | 🌟️ **Make Tracking Easy: Neural Motion Retargeting for Humanoid Whole-body Control**                                        | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.22201) | [Project](https://nju3dv-humanoidgroup.github.io/nmr.github.io/)<br>[GitHub](https://github.com/NJU3DV-HumanoidGroup/MakeTrackingEasy) |
| 2026 | **SPARK: Skeleton-Parameter Aligned Retargeting on Humanoid Robots with Kinodynamic Trajectory Optimization**                | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.11480) | —                                                                  |
| 2026 | 🌟️ **Kinodynamic Motion Retargeting for Humanoid Locomotion via Multi-Contact Whole-Body Trajectory Optimization (KDMR)**   | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.09956) | —                                                                  |
| 2026 | 🌟️ **DynaRetarget: Dynamically-Feasible Retargeting using Sampling-Based Trajectory Optimization**                          | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.06827) | [Project](https://atarilab.github.io/dynaretarget.io/)<br>[GitHub](https://github.com/Atarilab/sbto) |
| 2026 | **PDF-HR: Pose Distance Fields for Humanoid Robots** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.04851) | [Project](https://gaoyukang33.github.io/PDF-HR/)<br>[GitHub](https://github.com/gaoyukang33/PDF_HR) |
| 2026 | **A Closed-Form Geometric Retargeting Solver for Upper Body Humanoid Robot Teleoperation** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.01632) | [Project](https://sew-mimic.com/) |
| 2026 | **AdaMorph: Unified Motion Retargeting via Embodiment-Aware Adaptive Transformers**                                          | [arXiv 2026.01](https://www.alphaxiv.org/abs/2601.07284) | —                                                                  |
| 2025 | **World-Coordinate Human Motion Retargeting via SAM 3D Body**                                                                | [arXiv 2025.12](https://www.alphaxiv.org/abs/2512.21573) | —                                                                  |
| 2025 | 🌟️ **SPIDER: Scalable Physics-Informed Dexterous Retargeting**                                                              | [arXiv 2025.11](https://www.alphaxiv.org/abs/2511.09484) | [Project](https://jc-bao.github.io/spider-project/)<br>[GitHub](https://github.com/facebookresearch/spider) |
| 2025 | **PHUMA: Physically Reliable Humanoid Locomotion Dataset**                                                                   | [arXiv 2025.10](https://www.alphaxiv.org/abs/2510.26236) | [Project](https://davian-robotics.github.io/PHUMA/)<br>[GitHub](https://github.com/DAVIAN-Robotics/PHUMA) |
| 2025 | 🌟️ **Retargeting Matters: General Motion Retargeting for Humanoid Motion Tracking (GMR)**                                   | [arXiv 2025.10](https://www.alphaxiv.org/abs/2510.02252) | [Project](https://jaraujo98.github.io/retargeting_matters/)<br>[GitHub](https://github.com/YanjieZe/GMR) |
| 2025 | **Implicit Kinodynamic Motion Retargeting for Human-to-humanoid Imitation Learning (IKMR)**                                  | [arXiv 2025.09](https://www.alphaxiv.org/abs/2509.15443) | [Project](https://cybercal.github.io/webpage.ikmr/)<br>[GitHub](https://github.com/Cybercal/IKMR) |
| 2025 | **PyRoki: A Modular Toolkit for Robot Kinematic Optimization** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.03728) | [Project](https://pyroki-toolkit.github.io)<br>[GitHub](https://github.com/chungmin99/pyroki) |




### 6.2.3 C-WBC

| Year | Title | Paper | GitHub |
|:----:|-------|-------|--------|
| 2026 | **PPATO: Whole-Body Trajectory Optimization with a Tracking-Policy Prior for Humanoid-Object Interaction** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.41247) | — |
| 2026 | **Emelia: An Exploration-Mastery-Distillation Loop for Generalizable Humanoid Locomanipulation** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.16207) | [Project](https://nangongyeee.github.io/Emelia/)<br>[GitHub](https://github.com/Nangongyeee/Emelia) |
| 2026 | **OneExo: From One Demonstration to Generalizable Humanoid Loco-Manipulation with Exocentric Imagination** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.10940) | [Project](https://zhuikicn.github.io/OneExo-project-page/) |
| 2026 | **AgentHOI: A Promptable Agentic Framework for Robust Humanoid-Object Interaction** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.07435) | [Project](https://agenthoi.github.io) |
| 2026 | **CURRY: A Vision-Conditioned Residual Learning Framework for Agile Whole-Body Loco-Manipulation** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.06923) | — |
| 2026 | **PGX: Physically Grounded Execution for Long-Horizon Humanoid Loco-Manipulation** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.26596) | [Project](https://kl-research.github.io/pgx/) |
| 2026 | **CHAMP: Coordinated Humanoid Loco-Manipulation with Whole-Body Motion Priors** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.30449) | [Project](https://han-li-jun.github.io/CHAMP/index.html)<br>[GitHub](https://github.com/han-li-jun/CHAMP-official) |
| 2026 | **Heave-Ho: Decentralized Long-Horizon Multi-Humanoid Collaboration** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.22275) | [Project](https://heaveho-humanoid.github.io)<br>[GitHub](https://github.com/heaveho-humanoid/Heave-Ho) |
| 2026 | **SUGARv2: Learning Diverse Visual Humanoid Loco-Manipulation Skills from Synthesized Interaction References** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.09266) | [Project](https://tianshuwu.github.io/sugarv2-humanoid/) |
| 2026 | **ReGATE: Recurrent Gated Visual Fusion for Reactive Humanoid-Object Interaction** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.02871) | — |
| 2026 | **HuG: Learning Humanoid Whole-Body Affordance-Aware Grasping with Active Perception** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.01659) | [Project](https://xuanbinpeng.com/hug/)<br>[GitHub](https://github.com/openrobokit/graspkit) |
| 2026 | **Anchor 1: Precise and Stable Humanoid Control for Whole-Body Manipulation** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.00193) | [Project](https://archonrobotics.github.io/anchor/)<br>[GitHub](https://github.com/ArchonRobotics/anchor) |
| 2026 | **Learning Multi-Phase Robot Loco-Manipulation via Phase-Conditioned Policy Optimization** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.36270) | — |
| 2026 | **Zero-HLM: Generalizable Humanoid Loco-Manipulation without Real Robot Data** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.35075) | [Project](https://young-bit.github.io/zero-hlm/)<br>[GitHub](https://github.com/BIGAI-General-Vision-Lab/Zero-HLM) |
| 2026 | **Humanoid Mobility via Attention-based Contacts** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.31608) | [Project](https://leggedrobotics.github.io/ACP/) |
| 2026 | **SP-HLM: Sparse-Pose-Driven Motion Generation and Whole-Body Control for Humanoid Loco-Manipulation** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.30044) | [Project](https://sp-hlm.github.io) |
| 2026 | **OmniInteract: Towards Unified Whole-Body Interaction Control for Dual Humanoids** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.26043) | [Project](https://calvinyhli.github.io/omniinteract.github.io/) |
| 2026 | **Humanoid SRL: Augmenting Humanoids with Supernumerary Limbs for Coordinated Loco-Manipulation** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.25628) | — |
| 2026 | **DiPLO: Self-distilled Diffusion Planning for Loco-manipulation** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.24847) | [Project](https://atarilab.github.io/diplo-website/) |
| 2026 | **Action-Aligned Latent Planning for Versatile Humanoid Loco-Manipulation** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.24675) | [Project](https://fiberaa.github.io)<br>[GitHub](https://github.com/Yutang-Lin/FIBER) |
| 2026 | 🌟️ **Whole-Body Dexterity** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.22184) | — |
| 2026 | **KinoGen: Customizable Humanoid Loco-Manipulation References via Kinematically Grounded Video Generation** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.20552) | [Project](https://kinogen-humanoid.github.io/) |
| 2026 | **PanTact: Teaching Whole-Body Dexterity with a Wearable Contact Interface** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.12558) | [Project](https://pantact.github.io) |
| 2026 | **Precise SE(3) End-Effector Tracking in Whole-Body Humanoid Control** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.09479) | [Project](https://resgac.github.io/ResGAC-website/) |
| 2026 | 🌟️ **Workhorse: Learning Robust Whole-Body Humanoid Loco-Manipulation from Human Data** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.09117) | [Project](https://hybridrobotics.github.io/workhorse/) |
| 2026 | 🌟️ **InterMimicGen: Scaling Humanoid Loco-Manipulation through Self-Evolving Motion Imitation** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.06850) | [Project](https://sirui-xu.github.io/InterMimicGen/) |
| 2026 | 🌟️ **Counterfactual Video Generation Enables Scalable Humanoid Loco-Manipulation** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.38172) | [Project](https://prism-real2sim2real.github.io/)<br>[GitHub](https://github.com/amazon-far/PRISM) |
| 2026 | 🌟️ **DexWeave: Learning Dexterous Humanoid Loco-Manipulation from Human Demonstrations** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.34724) | [Project](https://dexweave.github.io)<br>[GitHub](https://github.com/WU-CVGL/DexWeave) |
| 2026 | **HOTICE: Whole-Body Humanoid Object Transportation in Cluttered Environments** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.25363) | [Project](https://toannguyen1904.github.io/HOTICE/index.html) |
| 2026 | **STRIDER: Stepping-Enabled Multi-Gait Hierarchical 3D Loco-Manipulation Framework for Humanoid Robots** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.23483) | — |
| 2026 | **Learning Multi-Humanoid Pickup and Transport via Decentralized Object-Centric Control** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.17824) | — |
| 2026 | 🌟️ **Weave: Learning Whole-Body Dexterous Loco-Manipulation from Human-Object Interactions** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.16683) | [Project](https://xiaohu-art.github.io/Weave/)<br>[GitHub](https://github.com/xiaohu-art/Weave) |
| 2026 | **Video2DoorTraversal: Push Door Traversal via Simulated Door Twins** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.20251) | [Project](https://video2doortraversal.github.io)<br>[GitHub](https://github.com/Sivan666666/Video2DoorTraversal) |
| 2026 | 🌟️ **Blind Dexterity: Whole-Body Humanoid Manipulation via Pure Proprioception** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.29487) | [Project](https://aditya.bhatts.org/BlindDexterity/) |
| 2026 | 🌟️ **FetchMan: Learning Visual Humanoid Loco-Manipulation Policies from Simulated Experiences** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.17027) | [Project](https://orayyan.com/fetchman)<br>[GitHub](https://github.com/omarrayyann/FetchMan) |
| 2026 | 🌟️ **ContactMimic: Humanoid Object Interaction via Contact Control** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.08742) | [Project](https://lixinyao11.github.io/contactmimic-page/)<br>[GitHub](https://github.com/lixinyao11/ContactMimic) |
| 2026 | **Current as Touch: Proprioceptive Contact Feedback for Compliant Dexterous Manipulation** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.03529) | [Project](https://cat.chenyangma.com)<br>[GitHub](https://github.com/cublicma/current-as-touch) |
| 2026 | **Critic Architecture Matters: Dual vs. Unified Critics for Humanoid Loco-Manipulation** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.11891) | [Project](https://mturan33.github.io/critic-architecture-matters/)<br>[GitHub](https://github.com/mturan33/isaac-g1-ulc) |
| 2026 | **Accelerating and Scaling MPC-Guided Reinforcement Learning for Humanoid Locomotion and Manipulation** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.05687) | [GitHub](https://github.com/junhengl/mpc-rl) |
| 2026 | 🌟️ **SceneBot: Contact-Prompted General Humanoid Whole Body Tracking with Scene-Interaction** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.27581) | [Project](https://ericcsr.github.io/scenebot/) |
| 2026 | **Humanoid-DART: Humanoid Loco-Manipulation using Diffusion-guided Augmentation** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.26855) | [Project](https://pran-d.github.io/Humanoid-DART/)<br>[GitHub](https://github.com/Atarilab/humanoid-dart) |
| 2026 | **OmniContact: Chaining Meta-Skills via Contact Flow for Generalizable Humanoid Loco-Manipulation** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.26201) | [Project](https://omnicontact.github.io/)<br>[GitHub](https://github.com/Ingrid789/OmniContact_sim2sim) |
| 2026 | 🌟️ **CoorDex: Coordinating Body and Hand Priors for Continuous Dexterous Humanoid Loco-Manipulation** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.23680) | [Project](https://skevinci.github.io/coordex/)<br>[GitHub](https://github.com/Skevinci/CoorDex) |
| 2026 | **GenHOI: Contact-Aware Humanoid-Object Interaction by Imitating Generated Videos** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.12995) | — |
| 2026 | **MotionDisco: Motion Discovery for Extreme Humanoid Loco-Manipulation** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.06139) | — |
| 2026 | 🌟️ **GRAIL: Generating Humanoid Loco-Manipulation from 3D Assets and Video Priors** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.05160) | [Project](https://research.nvidia.com/labs/dair/grail/)<br>[GitHub](https://github.com/NVlabs/GRAIL) |
| 2026 | **SplitAdapter: Load-Aware Humanoid Loco-Manipulation via Factorized Adaptation** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.03297) | — |
| 2026 | **SUGAR: A Scalable Human-Video-Driven Generalizable Humanoid Loco-Manipulation Learning Framework** | [arXiv 2026.05](https://www.alphaxiv.org/abs/2605.20373) | [Project](https://tianshuwu.github.io/sugar-humanoid/)<br>[GitHub](https://github.com/tianshuwu/SUGAR) |
| 2026 | **VOFA: Visual Object Goal Pushing with Force-Adaptive Control for Humanoids** | [arXiv 2026.05](https://www.alphaxiv.org/abs/2605.01518) | [Project](https://amrl.cs.utexas.edu/VOFA/)<br>[GitHub](https://github.com/ut-amrl/VOFA) |
| 2026 | 🌟️ **Learning Versatile Humanoid Manipulation with Touch Dreaming** | [arXiv 2026.04](https://www.alphaxiv.org/abs/2604.13015) | [Project](https://humanoid-touch-dream.github.io/)<br>[GitHub](https://github.com/chrisyrniu/humanoid-touch-dream)<br>[GitHub](https://github.com/chrisyrniu/IsaacLab-Decoupled-WBC) |
| 2026 | **DreamControl-v2: Simpler and Scalable Autonomous Humanoid Skills via Trainable Guided Diffusion Priors** | [arXiv 2026.04](https://www.alphaxiv.org/abs/2604.00202) | [GitHub](https://github.com/GenRobo/DreamControl-v2) |
| 2026 | **AGILE: A Comprehensive Workflow for Humanoid Loco-Manipulation Learning** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.20147) | [GitHub](https://github.com/nvidia-isaac/WBC-AGILE) |
| 2026 | **REFINE-DP: Diffusion Policy Fine-tuning for Humanoid Loco-manipulation via Reinforcement Learning** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.13707) | [Project](https://refine-dp.github.io/REFINE-DP/) |
| 2026 | **SteadyTray: Learning Object Balancing Tasks in Humanoid Tray Transport** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.10306) | [Project](https://steadytray.github.io/)<br>[GitHub](https://github.com/AllenHuangGit/steadytray) |
| 2026 | **InterReal: A Unified Physics-Based Imitation Framework for Learning Human-Object Interaction Skills** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.07516) | — |
| 2026 | 🌟️ **ULTRA: Unified Multimodal Control for Autonomous Humanoid Whole-Body Loco-Manipulation** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.03279) | [Project](https://ultrahumanoid.github.io/)<br>[GitHub](https://github.com/Sirui-Xu/ULTRA) |
| 2026 | **Pro-HOI: Perceptive Root-guided Humanoid-Object Interaction** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.01126) | — |
| 2026 | **LessMimic: Long-Horizon Humanoid Interaction with Unified Distance Field Representations** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.21723) | [Project](https://lessmimic.github.io)<br>[GitHub](https://github.com/Yutang-Lin/LessMimic) |
| 2026 | **HERO: Learning Humanoid End-Effector Control for Visual Whole-Body Open-Vocabulary Object Grasping** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.16705) | [Project](https://hero-humanoid.github.io/)<br>[GitHub](https://github.com/RunpeiDong/HERO) |
| 2026 | **Humanoid Hanoi: Investigating Shared Whole-Body Control for Skill-Based Box Rearrangement** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.13850) | [Project](https://osudrl.github.io/Humanoid_Hanoi/)<br>[GitHub](https://github.com/osudrl/Humanoid_Hanoi) |
| 2026 | 🌟️ **HAIC: Humanoid Agile Object Interaction Control via Dynamics-Aware World Model** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.11758) | [Project](https://haic-humanoid.github.io)<br>[GitHub](https://github.com/ldt29/HAIC)<br>[GitHub](https://github.com/Cybercal/HOIC-baseline) |
| 2026 | **HiWET: Hierarchical World-Frame End-Effector Tracking for Long-Horizon Humanoid Loco-Manipulation** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.06341) | — |
| 2026 | **Learning Whole-Body Human-Humanoid Interaction from Human-Human Demonstrations** | [arXiv 2026.01](https://www.alphaxiv.org/abs/2601.09518) | — |
| 2025 | **Coordinated Humanoid Manipulation with Choice Policies** | [arXiv 2025.12](https://www.alphaxiv.org/abs/2512.25072) | [Project](https://choice-policy.github.io/)<br>[GitHub](https://github.com/x-robotics-lab/minbc) |
| 2025 | **Opening the Sim-to-Real Door for Humanoid Pixel-to-Action Policy Transfer** | [arXiv 2025.12](https://www.alphaxiv.org/abs/2512.01061) | [Project](https://doorman-humanoid.github.io/)<br>[GitHub](https://github.com/NVlabs/GR00T-VisualSim2Real) |
| 2025 | **VIRAL: Visual Sim-to-Real at Scale for Humanoid Loco-Manipulation** | [arXiv 2025.11](https://www.alphaxiv.org/abs/2511.15200) | [Project](https://viral-humanoid.github.io/)<br>[GitHub](https://github.com/NVlabs/GR00T-VisualSim2Real) |
| 2025 | **Learning Human-Humanoid Coordination for Collaborative Object Carrying** | [arXiv 2025.10](https://www.alphaxiv.org/abs/2510.14293) | [Project](https://yushi-du.github.io/COLA/)<br>[GitHub](https://github.com/Yushi-Du/COLA_Code) |
| 2025 | **Ego-Vision World Model for Humanoid Contact Planning** | [arXiv 2025.10](https://www.alphaxiv.org/abs/2510.11682) | [Project](https://ego-vcp.github.io/)<br>[GitHub](https://github.com/HybridRobotics/Ego-VCP) |
| 2025 | **DemoHLM: From One Demonstration to Generalizable Humanoid Loco-Manipulation** | [arXiv 2025.10](https://www.alphaxiv.org/abs/2510.11258) | [Project](https://beingbeyond.github.io/DemoHLM/)<br>[GitHub](https://github.com/BeingBeyond/DemoHLM) |
| 2025 | 🌟️ **PhysHSI: Towards a Real-World Generalizable and Natural Humanoid-Scene Interaction System** | [arXiv 2025.10](https://www.alphaxiv.org/abs/2510.11072) | [Project](https://why618188.github.io/physhsi/)<br>[GitHub](https://github.com/InternRobotics/PhysHSI) |
| 2025 | **DexMan: Learning Bimanual Dexterous Manipulation from Human and Generated Videos** | [arXiv 2025.10](https://www.alphaxiv.org/abs/2510.08475) | [Project](https://embodiedai-ntu.github.io/dexman/index.html)<br>[GitHub](https://github.com/EmbodiedAI-NTU/DexMan) |
| 2025 | 🌟️ **ResMimic: From General Motion Tracking to Humanoid Whole-body Loco-Manipulation via Residual Learning** | [arXiv 2025.10](https://www.alphaxiv.org/abs/2510.05070) | [Project](https://resmimic.github.io/)<br>[GitHub](https://github.com/amazon-far/ResMimic) |
| 2025 | **AHMP: Agile Humanoid Motion Planning with Contact Sequence Discovery** | [Paper 2025.09](https://doi.org/10.1109/humanoids65713.2025.11203211) | [GitHub](https://github.com/hucebot/ahmp) |
| 2025 | **SEEC: Stable End-Effector Control with Model-Enhanced Residual Learning for Humanoid Loco-Manipulation** | [arXiv 2025.09](https://www.alphaxiv.org/abs/2509.21231) | — |
| 2025 | 🌟️ **HDMI: Learning Interactive Humanoid Whole-Body Control from Human Videos** | [arXiv 2025.09](https://www.alphaxiv.org/abs/2509.16757) | [GitHub](https://github.com/LeCAR-Lab/HDMI) |
| 2025 | 🌟️ **DreamControl: Human-Inspired Whole-Body Humanoid Control for Scene Interaction via Guided Diffusion** | [arXiv 2025.09](https://www.alphaxiv.org/abs/2509.14353) | [Project](https://genrobo.github.io/DreamControl/)<br>[GitHub](https://github.com/GenRobo/DreamControl) |
| 2025 | **Embracing Bulky Objects with Humanoid Robots: Whole-Body Manipulation with Reinforcement Learning** | [arXiv 2025.09](https://www.alphaxiv.org/abs/2509.13534) | [GitHub](https://github.com/Chunx1nZHENG/Embracing-Bulky-Objects-with-Humanoid-Robots) |
| 2025 | **StageACT: Stage-Conditioned Imitation for Robust Humanoid Door Opening** | [arXiv 2025.09](https://www.alphaxiv.org/abs/2509.13200) | — |
| 2025 | **Task and Motion Planning for Humanoid Loco-manipulation** | [arXiv 2025.08](https://www.alphaxiv.org/abs/2508.14099) | — |
| 2025 | **ULC: A Unified and Fine-Grained Controller for Humanoid Loco-Manipulation** | [arXiv 2025.07](https://www.alphaxiv.org/abs/2507.06905) | [Project](https://hellod035.github.io/ULC/)<br>[GitHub](https://github.com/Hellod035/ULC) |
| 2025 | **HumanoidGen: Data Generation for Bimanual Dexterous Manipulation via LLM Reasoning** | [arXiv 2025.07](https://www.alphaxiv.org/abs/2507.00833) | [Project](https://openhumanoidgen.github.io)<br>[GitHub](https://github.com/TeleHuman/HumanoidGen) |
| 2025 | **SkillBlender: Towards Versatile Humanoid Whole-Body Loco-Manipulation via Skill Blending** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.09366) | [Project](https://usc-gvl.github.io/SkillBlender-web/)<br>[GitHub](https://github.com/Humanoid-SkillBlender/SkillBlender) |
| 2025 | **Hold My Beer: Learning Gentle Humanoid Locomotion and End-Effector Stabilization Control** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.24198) | [Project](https://lecar-lab.github.io/SoFTA/)<br>[GitHub](https://github.com/LeCAR-Lab/SoFTA) |
| 2025 | **H2-COMPACT: Human-Humanoid Co-Manipulation via Adaptive Contact Trajectory Policies** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.17627) | [Project](https://h2compact.github.io/h2compact/)<br>[GitHub](https://github.com/bethalageetachandraraju/h2_compact) |
| 2025 | 🌟️ **Unleashing Humanoid Reaching Potential via Real-world-Ready Skill Space** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.10918) | [Project](https://zzk273.github.io/R2S2/)<br>[GitHub](https://github.com/GalaxyGeneralRobotics/OpenWBT) |
| 2025 | **Physically Consistent Humanoid Loco-Manipulation using Latent Diffusion Models** | [arXiv 2025.04](https://www.alphaxiv.org/abs/2504.16843) | — |
| 2025 | **Whole-Body Model-Predictive Control of Legged Robots with MuJoCo** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.04613) | [Project](https://johnzhang3.github.io/mujoco_ilqr/)<br>[GitHub](https://github.com/johnzhang3/mujoco_mpc_deploy) |
| 2025 | **ToddlerBot: Open-Source ML-Compatible Humanoid Platform for Loco-Manipulation** | [arXiv 2025.02](https://www.alphaxiv.org/abs/2502.00893) | [Project](https://toddlerbot.github.io/)<br>[GitHub](https://github.com/hshi74/toddlerbot) |
| 2024 | **Human-Humanoid Robots Cross-Embodiment Behavior-Skill Transfer Using Decomposed Adversarial Learning** | [arXiv 2024.12](https://www.alphaxiv.org/abs/2412.15166) | — |
| 2024 | **Opt2Skill: Imitating Dynamically-feasible Whole-Body Trajectories for Versatile Humanoid Loco-Manipulation** | [arXiv 2024.09](https://www.alphaxiv.org/abs/2409.20514) | — |
| 2024 | **WoCoCo: Learning Whole-Body Humanoid Control with Sequential Contacts** | [arXiv 2024.06](https://www.alphaxiv.org/abs/2406.06005) | [Project](https://lecar-lab.github.io/wococo/)<br>[GitHub](https://github.com/LeCAR-Lab/wococo) |
| 2024 | 🌟️ **HumanoidBench: Simulated Humanoid Benchmark for Whole-Body Locomotion and Manipulation** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.10506) | [Project](https://humanoid-bench.github.io)<br>[GitHub](https://github.com/carlosferrazza/humanoidbench) |
| 2023 | **Dynamic Loco-manipulation on HECTOR: Humanoid for Enhanced ConTrol and Open-source Research** | [arXiv 2023.12](https://www.alphaxiv.org/abs/2312.11868) | [GitHub](https://github.com/DRCL-USC/Hector_Simulation) |
| 2021 | **A Unified MPC Framework for Whole-Body Dynamic Locomotion and Manipulation** | [arXiv 2021.03](https://www.alphaxiv.org/abs/2103.00946) | [GitHub](https://github.com/manumerous/wb_humanoid_mpc) |
| 2018 | **A Benchmarking of DCM Based Architectures for Position and Velocity Controlled Walking of Humanoid Robots** | [arXiv 2018.09](https://www.alphaxiv.org/abs/1809.02167) | [GitHub](https://github.com/gbionics/walking-controllers) |
|   |   |   | [Back to top ↑](#table-of-contents) |

### 6.2.4 Force-WBC

| Year | Title | Paper | GitHub |
|:----:|-------|-------|--------|
| 2026 | **Motion2Force: Motion-Conditioned Interaction-Force Augmentation for Humanoid Whole-Body Control** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.12764) | — |
| 2026 | **MuscleMan: Safe Humanoid Whole-Body Dexterous Loco-Manipulation of Heavy Objects** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.10181) | [Project](https://muscleman-robot.github.io) |
| 2026 | **Beyond Motion Priors: Adversarial Force Priors for Generalizable Humanoid Parkour** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.07133) | — |
| 2026 | **Thor2: Force-Aware Humanoid Whole-Body Control from Aligned Motion-Force Priors** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.05666) | [GitHub](https://github.com/BAAI-AETHER/Thor2) |
| 2026 | **TMA: Sim-to-Real Forceful Humanoid Manipulation via Tactile-Driven Motor Adaptation** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.18976) | [Project](https://humanoid-tma.github.io/) |
| 2026 | **FORGE: Force-Aware Multi-Granularity Control for Efficient Humanoid Loco-Manipulation** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.17142) | [Project](https://bb0928.github.io/forge/)<br>[GitHub](https://github.com/bb0928/FORGE) |
| 2026 | **Ctrl-F: Force as an Interface for Humanoid Loco-Manipulation** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.05507) | [Project](https://forcectrl.github.io) |
| 2026 | **ReflexArc: Bottom-Up Integration of Instantaneous Tactile Reflexes into Whole-Body Humanoid Control** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.04424) | [Project](https://minusmodulo.github.io/reflexarc-website/) |
| 2026 | **Learning Force-Reactive Humanoid Loco-Manipulation** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.35862) | [Project](https://louis-leee.github.io/FLoRe/)<br>[GitHub](https://github.com/amazon-far/FLoRe) |
| 2026 | **Contact-UAN: Unsupervised Actuator Networks as a Residual World Model for Humanoid Control** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.18991) | [Project](https://contact-uan.csail.mit.edu/)<br>[GitHub](https://github.com/nolie-rolie/contact-uan) |
| 2026 | **Compliant GMT: Making General Motion Tracking Compliant via Residual Reference Adaptation** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.22119) | [Project](https://venki1899.github.io/c-gmt/) |
| 2026 | **HULK: Learning Whole-Body Forceful Loco-Manipulation for Humanoids** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.08970) | — |
| 2026 | 🌟️ **BRACE: Adapting Whole-Body References for Force and Terrain Aware Humanoid Motion Tracking** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.07052) | [Project](https://multiplylabs.github.io/brace/)<br>[GitHub](https://github.com/multiplylabs/brace) |
| 2026 | **Dataset-Free Compliant Humanoid Loco-Manipulation with Dynamic Online Posture** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.05678) | [Project](https://oclo-humanoid.github.io/) |
| 2026 | **FWBC-VLA: Force-Aware Whole-Body Compensation for Contact-Rich Loco-Manipulation** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.03889) | — |
| 2026 | **CEER2: Directional and Tunable End-Effector and Root Compliance for Humanoid Loco-Manipulation** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.38709) | — |
| 2026 | **KPI: A Promptable Kernel for Physical Interaction on Humanoids** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.36151) | [Project](https://kpi-robot.github.io/) |
| 2026 | **FAME: Force-Adaptive RL for Expanding the Manipulation Envelope of a Full-Scale Humanoid** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.08961) | [Project](https://correlllab.github.io/fame_website/)<br>[GitHub](https://github.com/correlllab/h12_adaptive_policy) |
| 2025 | **CHIP: Adaptive Compliance for Humanoid Control through Hindsight Perturbation** | [arXiv 2025.12](https://www.alphaxiv.org/abs/2512.14689) | [Project](https://nvlabs.github.io/CHIP/) |
| 2025 | **Kinematics-Aware Multi-Policy Reinforcement Learning for Force-Capable Humanoid Loco-Manipulation** | [arXiv 2025.11](https://www.alphaxiv.org/abs/2511.21169) | — |
| 2025 | **HAFO: A Force-Adaptive Control Framework for Humanoid Robots in Intense Interaction Environments** | [arXiv 2025.11](https://www.alphaxiv.org/abs/2511.20275) | — |
| 2025 | **HMC: Learning Heterogeneous Meta-Control for Contact-Rich Loco-Manipulation** | [arXiv 2025.11](https://www.alphaxiv.org/abs/2511.14756) | — |
| 2025 | 🌟️ **GentleHumanoid: Learning Upper-body Compliance for Contact-rich Human and Object Interaction** | [arXiv 2025.11](https://www.alphaxiv.org/abs/2511.04679) | [Project](https://gentle-humanoid.axell.top)<br>[GitHub](https://github.com/Axellwppr/gentle-humanoid-training)<br>[GitHub](https://github.com/Axellwppr/gentle-humanoid) |
| 2025 | **Thor: Towards Human-Level Whole-Body Reactions for Intense Contact-Rich Environments** | [arXiv 2025.10](https://www.alphaxiv.org/abs/2510.26280) | [Project](https://baai-aether.github.io/baai-thor/) |
| 2025 | 🌟️ **SoftMimic: Learning Compliant Whole-body Control from Examples** | [arXiv 2025.10](https://www.alphaxiv.org/abs/2510.17792) | [Project](https://gmargo11.github.io/softmimic/)<br>[GitHub](https://github.com/Improbable-AI/softmimic) |
| 2025 | **Whole-body Multi-contact Motion Control for Humanoid Robots Based on Distributed Tactile Sensors** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.19580) | — |
| 2025 | 🌟️ **FALCON: Learning Force-Adaptive Humanoid Loco-Manipulation** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.06776) | [Project](https://lecar-lab.github.io/falcon-humanoid/)<br>[GitHub](https://github.com/LeCAR-Lab/FALCON) |
| 2023 | **Multi-Contact Whole-Body Force Control for Position-Controlled Robots** | [arXiv 2023.12](https://www.alphaxiv.org/abs/2312.16465) | [Project](https://hucebot.github.io/seiko_controller_website/)<br>[GitHub](https://github.com/hucebot/seiko_controller_code) |
|   |   |   | [Back to top ↑](#table-of-contents) |

### 6.2.5 VLA（Vision-Language-Action）

| Year | Title | Paper | GitHub |
|:----:|-------|-------|--------|
| 2026 | **$Ψ_{0.1}$: A Steerable Humanoid VLA Model for Long-Horizon Loco-Manipulation** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.06431) | [Project](https://psi-lab.ai/Psi01/) |
| 2026 | **ALV: Advancing Whole-Body Intelligence in Reverse, from Action to Language to Vision** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.37854) | [Project](https://galaxygeneralrobotics.github.io/alv/)<br>[GitHub](https://github.com/GalaxyGeneralRobotics/ALV) |
| 2026 | **VIRGO: A Visuomotor Generalist for Whole-Body Humanoid Interaction** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.35328) | [Project](https://virgo-humanoid.github.io)<br>[GitHub](https://github.com/isabella4444x/OHM) |
| 2026 | **DiffGR00T: Execution-Aware Differentiable Training for Humanoid Whole-Body Vision-Language-Action Models** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.32665) | — |
| 2026 | **HITCH: Teaching a Vision-Language Model to Operate a Humanoid through a Whole-Body Harness** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.08039) | [Project](https://hitch.axell.top)<br>[GitHub](https://github.com/Axellwppr/HITCH) |
| 2026 | **RoboRSI: Stable, efficient, and reusable robot self-evolution in complex real-world environments** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.12424) | [Project](https://lab.noematrix.ai/blog/2-roborsi/)<br>[GitHub](https://github.com/nssmd/RoboRSI) |
| 2026 | **HumanoidToolBench: Benchmarking Humanoid Tool Use from Selection to Mobile Execution** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.02089) | [Project](https://snu-pi.github.io/HumanoidToolBench/)<br>[GitHub](https://github.com/SNU-PI/HumanoidToolBench) |
| 2026 | **Towards a General Humanoid Loco-Manipulation Model via Egocentric Whole-Body Human Data Pretraining** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.00438) | — |
| 2026 | **Uni-VLaT: Whole-Body Tactile Adaptation of VLA Policies for Humanoid Loco-Manipulation** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.35450) | [Project](https://ggkiller-air.github.io/Uni-VLaT/) |
| 2026 | **TANGO: Humanoid Navigation in Cluttered Environments with a Whole-Body Vision-Language-Action Model** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.09158) | [Project](https://tango-vla.github.io/) |
| 2026 | **TemporalFlow-VLA: Learning Physically Grounded Execution History for Long-Horizon Robot Manipulation** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.26821) | — |
| 2026 | 🌟️ **V-Link: Recovering Lost Visual Representations in Action DiT for Vision-Language-Action Models** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.25308) | — |
| 2026 | **HAF: Adapting Generalist VLAs to Humanoid Whole-Body Loco-manipulation via Hierarchical Action Flow and Spectral Latent RL** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.16837) | [Project](https://grange007.github.io/HAF/) |
| 2026 | **Multi-View Unified Camera Fields: Geometry-Shaped Action-Facing Representations for RGB-Only Multi-Camera VLA Policies** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.01826) | — |
| 2026 | **CLIFT: Turning Gemini Robotics On-Device into Humanoid Specialists via Non-Invasive Closed-Loop Iterative Fine-Tuning** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.29172) | — |
| 2026 | **Closing the Loop in Humanoid VLA: Persistent 3D Object Tokens for Verifiable Loco-Manipulation** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.18016) | — |
| 2026 | 🌟️ **VLK: Learning Humanoid Loco-Manipulation from Synthetic Interactions in Reconstructed Scenes** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.30645) | [Project](https://vision-language-kinematics.github.io/) |
| 2026 | **WOLF-VLA: Whole-Body Humanoid Optimal Locomotion Framework for Vision-Language-Action Learning** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.25591) | — |
| 2026 | 🌟️ **OpenHLM: An Empirical Recipe for Whole-Body Humanoid Loco-Manipulation** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.22174) | [Project](https://openhlm-project.github.io/)<br>[GitHub](https://github.com/OpenHLM-project/OpenHLM) |
| 2026 | **HumanoidArena: Benchmarking Egocentric Hierarchical Whole-body Learning** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.17833) | [Project](https://humanoidarena.github.io/)<br>[GitHub](https://github.com/William-wAng618/HumanoidArena) |
| 2026 | **HANDOFF: Humanoid Agentic Task-Space Whole-Body Control via Distilled Complementary Teachers** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.06493) | [Project](https://lzyang2000.github.io/HANDOFF/)<br>[GitHub](https://github.com/lzyang2000/HANDOFF) |
| 2026 | **HumanoidMimicGen: Data Generation for Loco-Manipulation via Whole-Body Planning** | [arXiv 2026.05](https://www.alphaxiv.org/abs/2605.27724) | [Project](https://humanoidmimicgen.github.io/)<br>[GitHub](https://github.com/NVlabs/humanoidmimicgen) |
| 2026 | **HEX: Humanoid-Aligned Experts for Cross-Embodiment Whole-Body Manipulation** | [arXiv 2026.04](https://www.alphaxiv.org/abs/2604.07993) | [Project](https://hex-humanoid.github.io/)<br>[GitHub](https://github.com/Open-X-Humanoid/HEX) |
| 2026 | 🌟️ **Ψ₀: An Open Foundation Model Towards Universal Humanoid Loco-Manipulation** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.12263) | [Project](https://psi-lab.ai/Psi0/)<br>[GitHub](https://github.com/physical-superintelligence-lab/Psi0) |
| 2026 | **PhysiFlow: Physics-Aware Humanoid Whole-Body VLA via Multi-Brain Latent Flow Matching and Robust Tracking** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.05410) | — |
| 2025 | **WholeBodyVLA: Towards Unified Latent VLA for Whole-Body Loco-Manipulation Control** | [arXiv 2025.12](https://www.alphaxiv.org/abs/2512.11047) | [GitHub](https://github.com/OpenDriveLab/WholebodyVLA) |
| 2025 | **Humanoid Agent via Embodied Chain-of-Action Reasoning with Multimodal Foundation Models for Zero-Shot Loco-Manipulation** | [arXiv 2025.04](https://www.alphaxiv.org/abs/2504.09532) | [Project](https://humanoid-coa.github.io/) |
| 2025 | **Being-0: A Humanoid Robotic Agent with Vision-Language Models and Modular Skills** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.12533) | [Project](https://beingbeyond.github.io/Being-0/)<br>[GitHub](https://github.com/BeingBeyond/Being-0) |
| 2025 | **Trinity: A Modular Humanoid Robot AI System** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.08338) | — |
| 2024 | **HumanVLA: Towards Vision-Language Directed Object Rearrangement by Physical Humanoid** | [arXiv 2024.06](https://www.alphaxiv.org/abs/2406.19972) | [GitHub](https://github.com/AllenXuuu/HumanVLA) |
|   |   |   | [Back to top ↑](#table-of-contents) |

### 6.2.6 WAM（World Action Models）

| Year | Title | Paper | GitHub |
|:----:|-------|-------|--------|
| 2026 | **SomaWAM: Learning How the Body Meets the World** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.04358) | [Project](https://wang-yinxi.github.io/SomaWAM/) |
| 2026 | **Being-M0.7: A Latent World-Action Model for Humanoid Robots** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.11283) | — |
| 2026 | **Long-WAM: Scaling the Context of World-Action Models** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.10528) | [Project](https://nvlabs.github.io/LongLive/Long-WAM/)<br>[GitHub](https://github.com/NVlabs/LongLive/tree/main/Long-WAM) |
| 2026 | **WB-WAM: Heterogeneous Body-Hand Pre-training for Humanoid Loco-Manipulation** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.34199) | [Project](https://wb-wam.github.io)<br>[GitHub](https://github.com/WB-WaM/WB-WAM-Official) |
| 2026 | **ω-0: A Latent Predictive World Action Model for Concurrent Humanoid Loco-Manipulation** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.06375) | [Project](https://gentlefress.github.io/OMEGA-0_page/)<br>[GitHub](https://github.com/gentlefress/OMEGA-0) |
| 2026 | 🌟️ **MotionWAM: Towards Foundation World Action Models for Real-Time Humanoid Loco-Manipulation** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.09215) | — |
| 2026 | 🌟️ **DiT4DiT: Jointly Modeling Video Dynamics and Actions for Generalizable Robot Control** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.10448) | [Project](https://dit4dit.github.io/)<br>[GitHub](https://github.com/Mondo-Robotics/DiT4DiT) |
| 2026 | **Coupled Local and Global World Models for Efficient First Order RL** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.06219) | [Project](https://coupled-global-local-wm-rl.pages.dev/)<br>[GitHub](https://github.com/Jogima-cyber/coupled-wm) |
|   |   |   | [Back to top ↑](#table-of-contents) |

### [6.3 Real2Sim & Parkour](#73-meshmimic)

视觉感知 locomotion 与全身场景交互统一整理于以下四节，按部署输入及主要贡献分类。

#### 6.3.1 Elevation Map Locomotion

部署时以显式 elevation / height map、地形扫描点或台阶几何参数驱动落足规划与 locomotion，包含相应的在线建图与地图编码方法。

| Year | Title | Paper | GitHub |
|:----:|-------|-------|--------|
| 2026 | **DELTA: Deformable Elevation-Based Local Terrain Attention Encoder for Sparse-Terrain Quadrupedal Locomotion** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.22033) | — |
| 2026 | **TAGA: Terrain-aware Active Gaze Learning for Generalizable Agile Humanoid Locomotion** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.05880) | — |
| 2026 | **Global-Local Attention Decomposition for Terrain Encoding in Humanoid Perceptive Locomotion** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.00637) | — |
| 2026 | **Explicit Stair Geometry Conditioning for Robust Humanoid Locomotion** | [arXiv 2026.05](https://www.alphaxiv.org/abs/2605.09944) | — |
| 2026 | **Learning Locomotion on Complex Terrain for Quadrupedal Robots with Foot Position Maps and Stability Rewards** | [arXiv 2026.04](https://www.alphaxiv.org/abs/2604.02744) | [Project](https://mhwang003.github.io/footmaplocomotion/) |
| 2026 | **Omnidirectional Humanoid Locomotion on Stairs via Unsafe Stepping Penalty and Sparse LiDAR Elevation Mapping** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.07928) | — |
| 2026 | **CMoE: Contrastive Mixture of Experts for Motion Control and Terrain Adaptation of Humanoid Robots** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.03067) | [GitHub](https://github.com/Anonymous-ICRA2026/Anonymous-ICRA2026.github.io) |
| 2026 | **Watch Your Step: Learning Semantically-Guided Locomotion in Cluttered Environment** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.02657) | — |
| 2026 | **CMR: Contractive Mapping Embeddings for Robust Humanoid Locomotion on Unstructured Terrains** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.03511) | — |
| 2026 | **FastStair: Learning to Run Up Stairs with Humanoid Robots** | [arXiv 2026.01](https://www.alphaxiv.org/abs/2601.10365) | — |
| 2026 | **AME-2: Agile and Generalized Legged Locomotion via Attention-Based Neural Map Encoding** | [arXiv 2026.01](https://www.alphaxiv.org/abs/2601.08485) | [GitHub](https://github.com/Kitjesen/ame2)<br>[GitHub](https://github.com/leggedrobotics/ame2_minimal) |
| 2026 | **Walk the PLANC: Physics-Guided RL for Agile Humanoid Locomotion on Constrained Footholds** | [arXiv 2026.01](https://www.alphaxiv.org/abs/2601.06286) | — |
| 2025 | **Gait-Adaptive Perceptive Humanoid Locomotion with Real-Time Under-Base Terrain Reconstruction** | [arXiv 2025.12](https://www.alphaxiv.org/abs/2512.07464) | [Project](https://ga-phl.github.io/) |
| 2025 | **MARG: MAstering Risky Gap Terrains for Legged Robots with Elevation Mapping** | [arXiv 2025.09](https://www.alphaxiv.org/abs/2509.20036) | — |
| 2025 | **Attention-Based Map Encoding for Learning Generalized Legged Locomotion** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.09588) | — |
| 2025 | **DreamPolicy: A Unified World-model Policy for Scalable Humanoid Locomotion** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.18780) | — |
| 2025 | **Robust Reinforcement Learning-Based Locomotion for Resource-Constrained Quadrupeds with Exteroceptive Sensing** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.12537) | [GitHub](https://github.com/ETH-PBL/elmap-rl-controller) |
| 2025 | **Learning Perceptive Humanoid Locomotion over Challenging Terrain** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.00692) | — |
| 2025 | **VB-Com: Learning Vision-Blind Composite Humanoid Locomotion Against Deficient Perception** | [arXiv 2025.02](https://www.alphaxiv.org/abs/2502.14814) | — |
| 2025 | **BeamDojo: Learning Agile Humanoid Locomotion on Sparse Footholds** | [arXiv 2025.02](https://www.alphaxiv.org/abs/2502.10363) | [Project](https://why618188.github.io/beamdojo/) |
| 2024 | **Learning Humanoid Locomotion with Perceptive Internal Model** | [arXiv 2024.11](https://www.alphaxiv.org/abs/2411.14386) | — |
| 2024 | **CaT: Constraints as Terminations for Legged Locomotion Reinforcement Learning** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.18765) | [Project](https://constraints-as-terminations.github.io)<br>[GitHub](https://github.com/Gepetto/constraints-as-terminations) |
| 2023 | **Learning Agile Locomotion on Risky Terrains** | [arXiv 2023.11](https://www.alphaxiv.org/abs/2311.10484) | — |
| 2023 | 🌟️ **MEM: Multi-Modal Elevation Mapping for Robotics and Learning** | [arXiv 2023.09](https://www.alphaxiv.org/abs/2309.16818) | — |
| 2023 | **DTC: Deep Tracking Control** | [arXiv 2023.09](https://www.alphaxiv.org/abs/2309.15462) | [GitHub](https://github.com/priest-yang/Deep-Tracking-Control) |
| 2023 | **Perceptive Locomotion through Whole-Body MPC and Optimal Region Selection** | [arXiv 2023.05](https://www.alphaxiv.org/abs/2305.08926) | — |
| 2022 | **Perceptive Locomotion through Nonlinear Model Predictive Control** | [arXiv 2022.08](https://www.alphaxiv.org/abs/2208.08373) | — |
| 2022 | 🌟️ **Elevation Mapping for Locomotion and Navigation using GPU** | [arXiv 2022.04](https://www.alphaxiv.org/abs/2204.12876) | [GitHub](https://github.com/leggedrobotics/elevation_mapping_cupy) |
| 2022 | 🌟️ **Learning robust perceptive locomotion for quadrupedal robots in the wild** | [arXiv 2022.01](https://www.alphaxiv.org/abs/2201.08117) | [GitHub](https://github.com/awesomericky/quadruped-robot-belief-encoder) |
| 2020 | **GEM: Online Globally Consistent Dense Elevation Mapping for Unstructured Terrain** | [Paper 2020.12](https://doi.org/10.1109/tim.2020.3044338) | [Project](https://maverickpeter.github.io/2022/03/15/GEM-tutorial/)<br>[GitHub](https://github.com/ZJU-Robotics-Lab/GEM) |
| 2020 | **RLOC: Terrain-Aware Legged Locomotion using Reinforcement Learning and Optimal Control** | [arXiv 2020.12](https://www.alphaxiv.org/abs/2012.03094) | — |
| 2020 | **Motion Planning for Quadrupedal Locomotion: Coupled Planning, Terrain Mapping and Whole-Body Control** | [arXiv 2020.03](https://www.alphaxiv.org/abs/2003.05481) | — |
| 2018 | **Probabilistic Terrain Mapping for Mobile Robots with Uncertain Localization** | [Paper 2018.10](https://doi.org/10.1109/LRA.2018.2849506) | [GitHub](https://github.com/ANYbotics/elevation_mapping) |
| 2014 | **Robot-Centric Elevation Mapping with Uncertainty Estimates** | [Paper 2014.07](https://doi.org/10.1142/9789814623353_0051) | [GitHub](https://github.com/ANYbotics/elevation_mapping) |
|   |   |   | [Back to top ↑](#table-of-contents) |

#### 6.3.2 Depth Locomotion

以机载 depth / RGB 视觉策略为主，兼收原始 LiDAR、三维几何表征与近距测距；仅在教师训练或辅助监督中使用 height map 的视觉学生策略也放在此处。

| Year | Title | Paper | GitHub |
|:----:|-------|-------|--------|
| 2026 | **Terrain-Grounded Imagination: A Recipe for Training Perceptive Legged Locomotion through a World Model** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.41771) | [GitHub](https://github.com/leggedrobotics/terrain-grounded-imagination) |
| 2026 | **STEP: Spatiotemporal Training with Explicit Prediction for Perceptive Humanoid Locomotion** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.08097) | — |
| 2026 | **Perceptive SONIC: Terrain-Aware Residual Adaptation of a Frozen Behavior Foundation Model** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.35752) | [Project](https://perceptive-sonic.github.io)<br>[GitHub](https://github.com/perceptive-sonic/Perceptive-SONIC) |
| 2026 | **Watch Your Step: Anticipated Perception for Humanoid Locomotion** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.29612) | [Project](https://leggedrobotics.github.io/watch-your-step/)<br>[GitHub](https://github.com/leggedrobotics/foothold-prediction-model) |
| 2026 | **CAP: Continuously Adaptive Perception-Blind Humanoid Locomotion via Learned Denoising** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.11553) | [Project](https://hoshi-no-ai.github.io/CAP/) |
| 2026 | **World-Model-Augmented Visual Locomotion for Humanoids on Foothold-Constrained Terrain** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.02542) | — |
| 2026 | **SOLO: Stable Omni-terrain Long-Horizon Perceptive Humanoid Locomotion** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.26583) | [Project](https://sunpihai-up.github.io/solo/) |
| 2026 | **Agile perceptive multi-skill locomotion for quadrupedal robots in the wild** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.13579) | [Project](https://skillquadsr.github.io/) |
| 2026 | **Learning Locomotion on Discrete Terrain via Minimal Proximity Sensing** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.31912) | — |
| 2026 | **StairMaster: Learning to Conquer Risky Hollow Stairs for Agile Quadrupedal Robots** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.25765) | [Project](https://sivan666666.github.io/StairMaster/) |
| 2026 | **CTS-MoE: Implicit Terrain Adaptation via Mixture-of-Experts for Perceptive Locomotion** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.19633) | [Project](https://cts-moe.github.io/) |
| 2026 | **MARCH: Model-Assisted Reinforcement Learning for the Perceptive Control of Humanoids over Sparse Footholds** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.10288) | — |
| 2026 | **CoRe-MoE: Contrastive Reweighted Mixture of Experts for Multi-Terrain Humanoid Locomotion with Gait Adaptation** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.04718) | — |
| 2026 | **SSR: Scaling Surefooted and Symmetric Humanoid Traversal to the Open World** | [arXiv 2026.05](https://www.alphaxiv.org/abs/2605.30770) | [Project](https://ssr-humanoid.github.io/) |
| 2026 | **ParkourFormer: Integrating Predictive Supervision and Sequence Modeling into Parkour Locomotion** | [arXiv 2026.05](https://www.alphaxiv.org/abs/2605.25782) | [Project](https://mronaldo-gif.github.io/parkourformer.github.io/) |
| 2026 | **CReF: Cross-modal and Recurrent Fusion for Depth-conditioned Humanoid Locomotion** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.29452) | [GitHub](https://github.com/cometlogic/cref.github.io) |
| 2026 | **PRIOR: Perceptive Learning for Humanoid Locomotion with Reference Gait Priors** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.18979) | — |
| 2026 | **GeoLoco: Leveraging 3D Geometric Priors from Visual Foundation Model for Robust RGB-Only Humanoid Locomotion** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.07624) | [Project](https://geoloco-rgb.github.io/)<br>[GitHub](https://github.com/liuyufei-nubot/GeoLoco) |
| 2026 | **Now You See That: Learning End-to-End Humanoid Locomotion from Raw Pixels** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.06382) | [Project](https://hellod035.github.io/Now_You_See_That/)<br>[GitHub](https://github.com/Hellod035/Now_You_See_That) |
| 2026 | **RPL: Learning Robust Humanoid Perceptive Locomotion on Challenging Terrains** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.03002) | — |
| 2026 | **PUMA: Perception-driven Unified Foothold Prior for Mobility Augmented Quadruped Parkour** | [arXiv 2026.01](https://www.alphaxiv.org/abs/2601.15995) | — |
| 2026 | 🌟️ **Hiking in the Wild: A Scalable Perceptive Parkour Framework for Humanoids** | [arXiv 2026.01](https://www.alphaxiv.org/abs/2601.07718) | [Project](https://project-instinct.github.io/hiking-in-the-wild/)<br>[GitHub](https://github.com/project-instinct/InstinctLab) |
| 2025 | **START: Traversing Sparse Footholds with Terrain Reconstruction** | [arXiv 2025.12](https://www.alphaxiv.org/abs/2512.13153) | — |
| 2025 | **Gallant: Voxel Grid-based Humanoid Locomotion and Local-navigation across 3D Constrained Terrains** | [arXiv 2025.11](https://www.alphaxiv.org/abs/2511.14625) | [Project](https://gallantloco.github.io/)<br>[GitHub](https://github.com/InternRobotics/Gallant) |
| 2025 | **PGTT: Phase-Guided Terrain Traversal for Perceptive Legged Locomotion** | [arXiv 2025.10](https://www.alphaxiv.org/abs/2510.18348) | [GitHub](https://github.com/NtagkasAlex/phase_guided_terrain_traversal) |
| 2025 | **DPL: Depth-only Perceptive Humanoid Locomotion via Realistic Depth Synthesis and Cross-Attention Terrain Reconstruction** | [arXiv 2025.10](https://www.alphaxiv.org/abs/2510.07152) | — |
| 2025 | **KiVi: Kinesthetic-Visuospatial Integration for Dynamic and Safe Egocentric Legged Locomotion** | [arXiv 2025.09](https://www.alphaxiv.org/abs/2509.23650) | [Project](https://marmotlab.github.io/kivi-quadruped/) |
| 2025 | **RENet: Fault-Tolerant Motion Control for Quadruped Robots via Redundant Estimator Networks under Visual Collapse** | [arXiv 2025.09](https://www.alphaxiv.org/abs/2509.09283) | [Project](https://RENet-Loco.github.io/) |
| 2025 | **MoRE: Mixture of Residual Experts for Humanoid Lifelike Gaits Learning on Complex Terrains** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.08840) | [Project](https://more-humanoid.github.io/)<br>[GitHub](https://github.com/TeleHuman/MoRE) |
| 2025 | **Omni-Perception: Omnidirectional Collision Avoidance for Legged Locomotion in Dynamic Environments** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.19214) | [GitHub](https://github.com/aCodeDog/OmniPerception) |
| 2025 | **Parkour in the Wild: Learning a General and Extensible Agile Locomotion Policy Using Multi-expert Distillation and RL Fine-tuning** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.11164) | — |
| 2024 | **Real-Time Polygonal Semantic Mapping for Humanoid Robot Stair Climbing** | [arXiv 2024.11](https://www.alphaxiv.org/abs/2411.01919) | [GitHub](https://github.com/BTFrontier/polygon_mapping) |
| 2024 | **Eurekaverse: Environment Curriculum Generation via Large Language Models** | [arXiv 2024.11](https://www.alphaxiv.org/abs/2411.01775) | [Project](https://eureka-research.github.io/eurekaverse/)<br>[GitHub](https://github.com/eureka-research/eurekaverse) |
| 2024 | **DreamWaQ++: Obstacle-Aware Quadrupedal Locomotion With Resilient Multi-Modal Reinforcement Learning** | [arXiv 2024.09](https://www.alphaxiv.org/abs/2409.19709) | [Project](https://dreamwaqpp.github.io) |
| 2024 | **Walking with Terrain Reconstruction: Learning to Traverse Risky Sparse Footholds** | [arXiv 2024.09](https://www.alphaxiv.org/abs/2409.15692) | — |
| 2024 | **Agile Continuous Jumping in Discontinuous Terrains** | [arXiv 2024.09](https://www.alphaxiv.org/abs/2409.10923) | [Project](https://yxyang.github.io/jumping_cod/)<br>[GitHub](https://github.com/yxyang/jumping_cod) |
| 2024 | **Identifying Terrain Physical Parameters From Vision - Towards Physical-Parameter-Aware Locomotion and Navigation** | [arXiv 2024.08](https://www.alphaxiv.org/abs/2408.16567) | [GitHub](https://github.com/leggedrobotics/physical_terrain_parameter_learning) |
| 2024 | **PIE: Parkour with Implicit-Explicit Learning Framework for Legged Robots** | [arXiv 2024.08](https://www.alphaxiv.org/abs/2408.13740) | — |
| 2024 | **Agile But Safe: Learning Collision-Free High-Speed Legged Locomotion** | [arXiv 2024.01](https://www.alphaxiv.org/abs/2401.17583) | [Project](https://agile-but-safe.github.io/)<br>[GitHub](https://github.com/LeCAR-Lab/ABS) |
| 2023 | **Learning Vision-Based Bipedal Locomotion for Challenging Terrain** | [arXiv 2023.09](https://www.alphaxiv.org/abs/2309.14594) | — |
| 2023 | **Learning Perceptive Bipedal Locomotion over Irregular Terrain** | [arXiv 2023.04](https://www.alphaxiv.org/abs/2304.07236) | [GitHub](https://github.com/b-vm/bipedal_walker_terrain) |
| 2022 | 🌟️ **Legged Locomotion in Challenging Terrains using Egocentric Vision** | [arXiv 2022.11](https://www.alphaxiv.org/abs/2211.07638) | [Project](https://vision-locomotion.github.io) |
| 2022 | 🌟️ **Learning Visual Locomotion with Cross-Modal Supervision** | [arXiv 2022.11](https://www.alphaxiv.org/abs/2211.03785) | [Project](https://antonilo.github.io/vision_locomotion/)<br>[GitHub](https://github.com/antonilo/vision_locomotion) |
| 2022 | **Generating a Terrain-Robustness Benchmark for Legged Locomotion: A Prototype via Terrain Authoring and Active Learning** | [arXiv 2022.08](https://www.alphaxiv.org/abs/2208.07681) | [GitHub](https://github.com/zita-ch/terrain_benchmark) |
| 2022 | **Neural Scene Representation for Locomotion on Structured Terrain** | [arXiv 2022.06](https://www.alphaxiv.org/abs/2206.08077) | — |
| 2022 | **Visual-Locomotion: Learning to Walk on Complex Terrains with Vision** | [Paper 2022.11](https://proceedings.mlr.press/v164/yu22a.html) | — |
| 2021 | **Vision-Guided Quadrupedal Locomotion in the Wild with Multi-Modal Delay Randomization** | [arXiv 2021.09](https://www.alphaxiv.org/abs/2109.14549) | [Project](https://mehooz.github.io/mmdr-wild/)<br>[GitHub](https://github.com/Mehooz/vision4leg) |
| 2021 | **Learning Perceptual Locomotion on Uneven Terrains using Sparse Visual Observations** | [arXiv 2021.09](https://www.alphaxiv.org/abs/2109.14026) | — |
| 2021 | 🌟️ **Learning Vision-Guided Quadrupedal Locomotion End-to-End with Cross-Modal Transformers** | [arXiv 2021.07](https://www.alphaxiv.org/abs/2107.03996) | [Project](https://rchalyang.github.io/LocoTransformer/)<br>[GitHub](https://github.com/Mehooz/vision4leg) |
| 2020 | **Robust Quadrupedal Locomotion on Sloped Terrains: A Linear Policy Approach** | [arXiv 2020.10](https://www.alphaxiv.org/abs/2010.16342) | [GitHub](https://github.com/StochLab/SlopedTerrainLinearPolicy) |
|   |   |   | [Back to top ↑](#table-of-contents) |

#### 6.3.3 Parkour

重点收录场景相关的全身感知运控、多接触穿越、技能生成与追踪，以及支持这些技能的交互保持数据生成，例如 APEX、PHP、OmniRetarget。以多技能全身姿态和接触协调为主，普通落足与步态适应放在前两节。

| Year | Title | Paper | GitHub |
|:----:|-------|-------|--------|
| 2026 | **Terrain-Indexed Motion Priors and Geometric Support for Extreme Humanoid Parkour** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.08056) | — |
| 2026 | **MulDP: Multimodal Diffusion Policy for Autonomous Quadruped Parkour Navigation across Complex Terrains** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.03984) | — |
| 2026 | **Echo in the Steps: Learning Perceptive Humanoid Parkour with Gated Memory** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.28960) | [Project](https://echo-in-the-steps.github.io/) |
| 2026 | 🌟️ **PASSAGE: Scaling Scene-Aligned Motion Learning for Perceptive Humanoid Traversal in Cluttered Environments** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.18732) | — |
| 2026 | **Learning Agile Perceptive Traversal of Sparse 3D Structures for Humanoids** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.29769) | — |
| 2026 | **Whole-Body Planning for Humanoids Navigating Confined Spaces via Self-Collision Avoidance References** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.10220) | — |
| 2026 | 🌟️ **Light-Loco-Parkour: Versatile Perceptive Whole-Body Locomotion via Multi-Skill Distillation** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.02653) | [Project](https://light-loco-parkour.github.io/) |
| 2026 |  🌟️ **LadderMan: Learning Humanoid Perceptive Ladder Climbing** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.05873) | [Project](https://ladderman-robot.github.io)<br>[GitHub](https://github.com/amazon-far/LadderMan) |
| 2026 | **Learning Whole-Body Humanoid Locomotion via Motion Generation and Motion Tracking** | [arXiv 2026.04](https://www.alphaxiv.org/abs/2604.17335) | — |
| 2026 | **X-Loco: Towards Generalist Humanoid Locomotion Control via Synergetic Policy Distillation** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.03733) | [Project](https://x-loco-humanoid.github.io/) |
| 2026 | 🌟️ **Generalizing from References using a Multi-Task Reference and Goal-Driven RL Framework** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.20375) | [Project](https://jiashunwang.github.io/GfR/)<br>[GitHub](https://github.com/jiashunwang/Hybrid-Motion-Imitation) |
| 2026 | 🌟️ **Perceptive Humanoid Parkour: Chaining Dynamic Human Skills via Motion Matching** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.15827) | [Project](https://php-parkour.github.io/)<br>[GitHub](https://github.com/amazon-far/php_parkour) |
| 2026 | **APEX: Learning Adaptive High-Platform Traversal for Humanoid Robots** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.11143) | [Project](https://apex-humanoid.github.io/)<br>[GitHub](https://github.com/apex-humanoid/APEX-humanoid) |
| 2026 | **PILOT: A Perceptive Integrated Low-level Controller for Loco-manipulation over Unstructured Scenes** | [arXiv 2026.01](https://www.alphaxiv.org/abs/2601.17440) | — |
| 2026 |  🌟️ **Deep Whole-body Parkour** | [arXiv 2026.01](https://www.alphaxiv.org/abs/2601.07701) | [Project](https://project-instinct.github.io/deep-whole-body-parkour/)<br>[GitHub](https://github.com/project-instinct/InstinctLab) |
| 2026 | **Locomotion Beyond Feet** | [arXiv 2026.01](https://www.alphaxiv.org/abs/2601.03607) | [Project](https://locomotion-beyond-feet.github.io/)<br>[GitHub](https://github.com/locomotion-beyond-feet/locomotion-beyond-feet.github.io) |
| 2025 | 🌟️ **OmniRetarget: Interaction-Preserving Data Generation for Humanoid Whole-Body Loco-Manipulation and Scene Interaction** | [arXiv 2025.09](https://www.alphaxiv.org/abs/2509.26633) | [Project](https://omniretarget.github.io)<br>[GitHub](https://github.com/amazon-far/holosoma) |
| 2025 | **Learning Diverse Natural Behaviors for Enhancing the Agility of Quadrupedal Robots** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.09979) | [Project](https://nju-rlc.github.io/quadrupedal_agility/)<br>[GitHub](https://github.com/NJU-RLC/quadrupedal-agility) |
| 2024 | **MOVE: Multi-skill Omnidirectional Legged Locomotion with Limited View in 3D Environments** | [arXiv 2024.12](https://www.alphaxiv.org/abs/2412.03353) | — |
| 2024 | **SoloParkour: Constrained Reinforcement Learning for Visual Locomotion from Privileged Experience** | [arXiv 2024.09](https://www.alphaxiv.org/abs/2409.13678) | [Project](https://gepetto.github.io/SoloParkour/)<br>[GitHub](https://github.com/Gepetto/SoloParkour) |
| 2024 | **Humanoid Parkour Learning** | [arXiv 2024.06](https://www.alphaxiv.org/abs/2406.10759) | [Project](https://humanoid4parkour.github.io) |
| 2024 | **Learning to walk in confined spaces using 3D representation** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.00187) | — |
| 2023 | 🌟️ **Extreme Parkour with Legged Robots** | [arXiv 2023.09](https://www.alphaxiv.org/abs/2309.14341) | [Project](https://extreme-parkour.github.io/)<br>[GitHub](https://github.com/chengxuxin/extreme-parkour) |
| 2023 | 🌟️ **Robot Parkour Learning** | [arXiv 2023.09](https://www.alphaxiv.org/abs/2309.05665) | [Project](https://robot-parkour.github.io)<br>[GitHub](https://github.com/ZiwenZhuang/parkour) |
|   |   |   | [Back to top ↑](#table-of-contents) |

#### 6.3.4 Real2Sim

从视频、RGB-D 或扫描恢复可仿真的场景几何与动作，或构建高保真视觉渲染、生成式仿真和场景适配流程；普通在线地形重建与通用 sim-to-real 训练按控制输入归入前两节。

| Year | Title | Paper | GitHub |
|:----:|-------|-------|--------|
| 2026 | **Scalable Simulation of Humanoid Walking on Sand with Learned Contact** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.12146) | — |
| 2026 | **R2S-EGO: Dual-Proxy Refinement for Sparse-Capture Real-to-Sim** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.06827) | — |
| 2026 | 🌟️ **EgoHTR: Egocentric 4D Demonstrations of Human Terrain Traversal** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.13472) | [Project](https://egohtr.github.io)<br>[GitHub](https://github.com/leggedrobotics/egohtr) |
| 2026 | 🌟️ **LEGS: Fine-Tuning Teleop-Free VLAs for Humanoid Loco-manipulation in an Embodied Gaussian Splatting World** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.01458) | [Project](https://hojjunekim.github.io/legs/)<br>[GitHub](https://github.com/hojjunekim/LEGS) |
| 2026 | 🌟️ **MeshMimic: Geometry-Aware Humanoid Motion Learning through 3D Scene Reconstruction** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.15733) | — |
| 2026 | 🌟️ **TTT-Parkour: Rapid Test-Time Training for Perceptive Robot Parkour** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.02331) | [Project](https://ttt-parkour.github.io/) |
| 2025 |  🌟️ **CRISP: Contact-Guided Real2Sim from Monocular Video with Planar Scene Primitives** | [arXiv 2025.12](https://www.alphaxiv.org/abs/2512.14696) | [Project](https://crisp-real2sim.github.io/CRISP-Real2Sim/)<br>[GitHub](https://github.com/Z1hanW/CRISP-Real2Sim) |
| 2025 | **GaussGym: An open-source real-to-sim framework for learning locomotion from pixels** | [arXiv 2025.10](https://www.alphaxiv.org/abs/2510.15352) | [Project](https://escontrela.me/gauss_gym/)<br>[GitHub](https://github.com/escontra/gauss_gym) |
| 2025 | 🌟️ **VideoMimic: Visual Imitation Enables Contextual Humanoid Control** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.03729) | [Project](https://www.videomimic.net/)<br>[GitHub](https://github.com/hongsukchoi/VideoMimic) |
| 2025 | **VR-Robo: A Real-to-Sim-to-Real Framework for Visual Robot Navigation and Locomotion** | [arXiv 2025.02](https://www.alphaxiv.org/abs/2502.01536) | [Project](https://vr-robo.github.io/)<br>[GitHub](https://github.com/zst1406217/VR-Robo) |
| 2024 | **Learning Visual Parkour from Generated Images** | [arXiv 2024.11](https://www.alphaxiv.org/abs/2411.00083) | [Project](https://lucidsim.github.io)<br>[GitHub](https://github.com/lucidsim/lucidsim) |
| 2022 | **NeRF2Real: Sim2real Transfer of Vision-guided Bipedal Motion Skills using Neural Radiance Fields** | [arXiv 2022.10](https://www.alphaxiv.org/abs/2210.04932) | — |
|   |   |   | [Back to top ↑](#table-of-contents) |

### [6.4 Behavior Foundation Models (BFM)](#74-mimicgen)

| Year | Title | Paper | GitHub |
|:----:|-------|-------|--------|
| 2026 | **Ada-BFM: Adapting Behavior Foundation Models for Humanoid Scene Interaction** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.31863) | [Project](https://ada-bfm.github.io/)<br>[GitHub](https://github.com/freejager/Ada-BFM) |
| 2026 | **Awaken-HI: Scaling Humanoid Intelligence with Whole-Body Human Experience** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.26420) | [Project](https://engineai-robotics.github.io/Awaken-HI/)<br>[GitHub](https://github.com/engineai-robotics/Awaken-HI) |
| 2026 | **ECHO: In-Context Behavior foundation model for Humanoid Whole-Body Control** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.25778) | [Project](https://mwondering.github.io/echo-bfm/)<br>[GitHub](https://github.com/Gamma-Robot/ECHO) |
| 2026 | **TRACE: Efficient Transfer Learning for Neural Whole-Body Control Across Humanoid Embodiments** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.17999) | — |
| 2026 | 🌟️ **P-BFM: Perceptive Behavioral Foundation Models for Humanoid Control via Unsupervised Reinforcement Learning** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.15833) | [Project](https://roboparty.github.io/P-BFM/)<br>[GitHub](https://github.com/Roboparty/P-BFM) |
| 2026 | 🌟️ **I-BFM: Reward-Conditioned Robust Humanoid Interaction via Unsupervised Reinforcement Learning** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.06129) | [Project](https://iamhardworking.github.io/I-BFM/)<br>[GitHub](https://github.com/Roboparty/I-BFM-Code) |
| 2026 | **ECHO-G: Embodied Co-speech Humanoid mOtion Generation** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.39575) | [Project](https://echo-g-project.github.io/) |
| 2026 | **CrossBFM: Distilling a Shared Latent Behavior Space Across Humanoid Embodiments** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.38087) | [Project](https://dotandung.github.io/crossbfm/) |
| 2026 | **X-WBC: A Cross-Embodiment Foundation Model for Humanoid Whole-Body Control** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.15213) | [Project](https://logosintelligencelab.github.io/x-wbc/) |
| 2026 | 🌟️ **ViBe: Visual Behavior Adaptation for Perceptive Humanoid Whole-Body Control** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.09918) | [Project](https://lok-i.github.io/vibe-control/)<br>[GitHub](https://github.com/lok-i/vibe) |
| 2026 | 🌟️ **PGMT: Perceptive General Motion Tracking for Humanoid Robots** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.08511) | [Project](https://luyili.github.io/pgmt/) |
| 2026 | **ADAPT: Agile Diffusion Action Priors for Robust and Steerable Online Text-Driven Humanoid Control** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.00677) | [Project](https://wuyan01.github.io/ADAPT-project/) |
| 2026 | **GigaBrain-WBC-0.5: A Behavior World Model for Robust Humanoid Whole-Body Tracking with Environment Interaction** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.18234) | [Project](https://shepherd1226.github.io/gigabrain-wbc-0.5/)<br>[GitHub](https://github.com/open-gigaai/giga-brain-wbc) |
| 2026 | 🌟️ **Scaling Behavior Foundation Model for Humanoid Robots** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.15163) | [Project](https://scalebfm.github.io/)<br>[GitHub](https://github.com/zengweishuai/ScaleBFM) |
| 2026 | **ReactiveBFM: Reactive Closed-Loop Motion Planning Towards Universal Humanoid Whole-Body Control** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.30362) | [Project](https://xiao-chen.tech/reactivebfm/)<br>[GitHub](https://github.com/zjwzcx/ReactiveBFM) |
| 2026 | **FADA: Few-Shot Domain Adaptation via Dynamics Alignment for Humanoid Control** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.28476) | [Project](https://lecar-lab.github.io/FADA-humanoid/)<br>[GitHub](https://github.com/lecar-lab/FADA-humanoid) |
| 2026 | **BFMTrack: Latent Sequence Optimization for Physics-Based Motion Tracking with Behavioral Foundation Models** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.25056) | — |
| 2026 | **TEXEDO: Test Time Scaling for Controller-aware Language-conditioned Humanoid Motion Generation** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.22998) | [Project](https://jianuocao.github.io/TEXEDO/)<br>[GitHub](https://github.com/JianuoCao/TEXEDO) |
| 2026 | 🌟️ **OMG: Omni-Modal Motion Generation for Generalist Humanoid Control** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.10340) | [Project](https://tsinghua-mars-lab.github.io/OMG/)<br>[GitHub](https://github.com/Tsinghua-MARS-Lab/OMG) |
| 2026 | 🌟️ **Perceptive Behavior Foundation Model: Adapting Human Motion Priors to Robot-Centric Terrain** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.08059) | [Project](https://acodedog.github.io/perceptive-bfm/)<br>[GitHub](https://github.com/Mondo-Robotics/PMT) |
| 2026 | 🌟️ **Humanoid-GPT: Scaling Data and Structure for Zero-Shot Motion Tracking** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.03985) | [Project](https://qizekun.github.io/Humanoid-GPT/)<br>[GitHub](https://github.com/GalaxyGeneralRobotics/Humanoid-GPT) |
| 2026 | **CLAW: Composable Language-Annotated Whole-body Motion Generation** | [arXiv 2026.04](https://www.alphaxiv.org/abs/2604.11251) | [GitHub](https://github.com/JianuoCao/CLAW) |
| 2026 | **SafeFlow: Real-Time Text-Driven Humanoid Whole-Body Control via Physics-Guided Rectified Flow and Selective Safety Gating** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.23983) | [Project](https://hanbyelcho.info/safeflow/) |
| 2026 | **ZeroWBC: Learning Natural Whole-Body Humanoid Interaction from Human Egocentric Data** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.09170) | — |
| 2026 | **Iterative Closed-Loop Motion Synthesis for Scaling the Capabilities of Humanoid Control** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.21599) | — |
| 2026 | 🌟️ **TextOp: Real-time Interactive Text-Driven Humanoid Robot Motion Generation and Control** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.07439) | [Project](https://text-op.github.io/)<br>[GitHub](https://github.com/TeleHuman/TextOp) |
| 2026 | **FRoM-W1: Towards General Humanoid Whole-Body Control with Language Instructions** | [arXiv 2026.01](https://www.alphaxiv.org/abs/2601.12799) | [Project](https://openmoss.ai/FRoM-W1/)<br>[GitHub](https://github.com/OpenMOSS/FRoM-W1) |
| 2025– | **HumanoidVerse** | [arXiv 2025](https://www.alphaxiv.org/search?q=HumanoidVerse) | [GitHub](https://github.com/LeCAR-Lab/HumanoidVerse) |
| 2025 | **UniAct: Unified Motion Generation and Action Streaming for Humanoid Robots** | [arXiv 2025.12](https://www.alphaxiv.org/abs/2512.24321) | [Project](https://jnnan.github.io/uniact/)<br>[GitHub](https://github.com/jnnan/uniact-code) |
| 2025 | **RoboMirror: Understand Before You Imitate for Video to Humanoid Locomotion** | [arXiv 2025.12](https://www.alphaxiv.org/abs/2512.23649) | — |
| 2025 | **Commanding Humanoid by Free-form Language: A Large Language Action Model with Unified Motion Vocabulary** | [arXiv 2025.11](https://www.alphaxiv.org/abs/2511.22963) | [Project](https://humanoidlla.github.io/) |
| 2025 | **SENTINEL: A Fully End-to-End Language-Action Model for Humanoid Whole Body Control** | [arXiv 2025.11](https://www.alphaxiv.org/abs/2511.19236) | — |
| 2025 | **Unveiling the Impact of Data and Model Scaling on High-Level Control for Humanoid Robots** | [arXiv 2025.11](https://www.alphaxiv.org/abs/2511.09241) | — |
| 2025 | **Towards Adaptive Humanoid Control via Multi-Behavior Distillation and Reinforced Fine-Tuning** | [arXiv 2025.11](https://www.alphaxiv.org/abs/2511.06371) | [Project](https://ahc-humanoid.github.io) |
| 2025 | 🌟️ **BFM-Zero: A Promptable Behavioral Foundation Model for Humanoid Control Using Unsupervised Reinforcement Learning** | [arXiv 2025.11](https://www.alphaxiv.org/abs/2511.04131) | [Project](https://lecar-lab.github.io/BFM-Zero/)<br>[GitHub](https://github.com/LeCAR-Lab/BFM-Zero) |
| 2025 | **From Language to Locomotion: Retargeting-free Humanoid Control via Motion Latent Guidance** | [arXiv 2025.10](https://www.alphaxiv.org/abs/2510.14952) | [Project](https://gentlefress.github.io/roboghost-proj/)<br>[GitHub](https://github.com/gentlefress/RoboGhost) |
| 2025 | 🌟️ **Behavior Foundation Model for Humanoid Robots** | [arXiv 2025.09](https://www.alphaxiv.org/abs/2509.13780) | — |
| 2025 |  🌟️ **BeyondMimic: From Motion Tracking to Versatile Humanoid Control via Guided Diffusion** | [arXiv 2025.08](https://www.alphaxiv.org/abs/2508.08241) | [Project](https://beyondmimic.github.io/)<br>[GitHub](https://github.com/HybridRobotics/whole_body_tracking) |
| 2025 | **LeVERB: Humanoid Whole-Body Control with Latent Vision-Language Instruction** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.13751) | — |
| 2025 | **RL from Physical Feedback: Aligning Large Motion Models with Humanoid Control** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.12769) | [Project](https://beingbeyond.github.io/RLPF/)<br>[GitHub](https://github.com/BeingBeyond/RLPF) |
| 2025 | **From Motion to Behavior: Hierarchical Modeling of Humanoid Generative Behavior Control** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.00043) | [GitHub](https://github.com/jushengzhang/PHYLOMAN) |
| 2025 | **Zero-Shot Adaptation of Behavioral Foundation Models to Unseen Dynamics** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.13150) | [GitHub](https://github.com/skylooop/BeliefConditionedFB) |
| 2025 | **LangWBC: Language-directed Humanoid Whole-Body Control via End-to-end Learning** | [arXiv 2025.04](https://www.alphaxiv.org/abs/2504.21738) | [Project](https://langwbc.github.io)<br>[GitHub](https://github.com/YiyangShao2003/LangWBC) |
| 2025 | 🌟️🌟️ **Zero-Shot Whole-Body Humanoid Control via Behavioral Foundation Models** | [arXiv 2025.04](https://www.alphaxiv.org/abs/2504.11054) | [GitHub](https://github.com/facebookresearch/metamotivo) |
| 2025 | **Fast Adaptation with Behavioral Foundation Models** | [arXiv 2025.04](https://www.alphaxiv.org/abs/2504.07896) | — |
| 2025 | **Task Tokens: A Flexible Approach to Adapting Behavior Foundation Models** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.22886) | [GitHub](https://github.com/rvainshtein/task-tokens) |
| 2024 | **Finer Behavioral Foundation Models via Auto-Regressive Features and Advantage Weighting** | [arXiv 2024.12](https://www.alphaxiv.org/abs/2412.04368) | — |
| 2024 | **Harmon: Whole-Body Motion Generation of Humanoid Robots from Language Descriptions** | [arXiv 2024.10](https://www.alphaxiv.org/abs/2410.12773) | [Project](https://ut-austin-rpl.github.io/Harmon/) |
| 2022 | **Does Zero-Shot Reinforcement Learning Exist?** | [arXiv 2022.09](https://www.alphaxiv.org/abs/2209.14935) | [GitHub](https://github.com/facebookresearch/controllable_agent) |
|   |   |   | [Back to top ↑](#table-of-contents) |

### 6.5 VisionMimic / Sports

| Year | Title | Paper | GitHub |
|:----:|-------|-------|--------|
| 2026 | **The Blind Skateboarder: Unlocking Dexterous Robotic Skateboarding via Interactive Perception** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.11084) | [Project](https://aditya.bhatts.org/TheBlindSkateboarder/) |
| 2026 | **Learning Agile Humanoid Dodgeball with Onboard Monocular Vision** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.01197) | — |
| 2026 | **Reflex: Visually Grounded Reactive Humanoid Control** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.12772) | [Project](https://toberj.github.io/reflex/)<br>[GitHub](https://github.com/ToberJ/reflex) |
| 2026 | **RoboStriker: Latent-Space Strategic Games for Autonomous Humanoid Boxing** | [alphaXiv 2026.08](https://www.alphaxiv.org/abs/2608.16195) | — |
| 2026 | **PAC-MAN: Perception-Aware CBF-RL for Whole-Body Safety in Humanoid Dodgeball** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.28623) | [Project](https://lzyang2000.github.io/perceptive_cbf_rl/)<br>[GitHub](https://github.com/lzyang2000/perceptive_cbf_rl) |
| 2026 | **Cooperative Long Rope Skipping via Multi-Agent Reinforcement Learning** | [alphaXiv 2026.06](https://www.alphaxiv.org/abs/2606.08064) | — |
| 2026 | 🌟️ **HumanX: Toward Agile and Generalizable Humanoid Interaction Skills from Human Videos** | [alphaXiv 2026.02](https://www.alphaxiv.org/abs/2602.02473) | [Project](https://wyhuai.github.io/human-x/)<br>[GitHub](https://github.com/wyhuai/human-x)<br>[GitHub](https://github.com/wyhuai/HumanX) |
| 2025 | 🌟️ **VisualMimic: Visual Humanoid Loco-Manipulation via Motion Tracking and Generation** | [alphaXiv 2025.09](https://www.alphaxiv.org/abs/2509.20322) | [Project](https://visualmimic.github.io)<br>[GitHub](https://github.com/visualmimic/VisualMimic) |
| 2025 | **MotionLab: Unified Human Motion Generation and Editing via the Motion-Condition-Motion Paradigm** | [alphaXiv 2025.02](https://www.alphaxiv.org/abs/2502.02358) | [Project](https://diouo.github.io/motionlab.github.io/)<br>[GitHub](https://github.com/Diouo/MotionLab) |
| 2024 | 🌟️ **SMPLOlympics: Sports Environments for Physically Simulated Humanoids** | [alphaXiv 2024.07](https://www.alphaxiv.org/abs/2407.00187) | [GitHub](https://github.com/SMPLOlympics/SMPLOlympics) |
| 2022 | **VaRSM: Versatile Autonomous Racquet Sports Machine** | [alphaXiv 检索](https://www.alphaxiv.org/search?q=VaRSM%3A+Versatile+Autonomous+Racquet+Sports+Machine) · [DOI](https://doi.org/10.1109/iccps54341.2022.00025) | — |
|   |   |   | [Back to top ↑](#table-of-contents) |

#### 6.5.1 Pingpong

| Year | Title | Paper | GitHub |
|:----:|-------|-------|--------|
| 2026 | 🌟️ **PingpongDuo: Agile Humanoid Table Tennis Doubles with Safe Team Coordination** | [alphaXiv 2026.10](https://www.alphaxiv.org/abs/2610.20579) | [Project](https://www.archon.tech/research/pingpongduo) |
| 2026 | **From Hitter to Player: Separating Motor Execution and Strategy in Competitive Humanoid Table Tennis** | [alphaXiv 2026.10](https://www.alphaxiv.org/abs/2610.14067) | [Project](https://mufanmufan.github.io/hitter-to-player/)<br>[GitHub（项目页）](https://github.com/mufanmufan/hitter-to-player) |
| 2026 | **Hardware Design for Table Tennis Robot Capable of Beating Professional Players** | [alphaXiv 2026.06](https://www.alphaxiv.org/abs/2606.26643) | — |
| 2026 | **1000 Rallies: An Event-Camera Dataset and Real-Time Learned Ball-State Estimation for Robotic Table Tennis** | [alphaXiv 2026.06](https://www.alphaxiv.org/abs/2606.25620) | — |
| 2026 | 🌟️ **SMASH: Mastering Scalable Whole-Body Skills for Humanoid Ping-Pong with Egocentric Vision** | [alphaXiv 2026.04](https://www.alphaxiv.org/abs/2604.01158) | [Project](https://mmlab.hk/Smash/) |
| 2026 | **Diff-Muscle: Efficient Learning for Musculoskeletal Robotic Table Tennis** | [alphaXiv 2026.03](https://www.alphaxiv.org/abs/2603.08617) | [GitHub](https://github.com/TaoshuaiZ/Diff-Muscle) |
| 2026 | 🌟️ **Ace: Outplaying Elite Table Tennis Players with an Autonomous Robot** | [alphaXiv 检索](https://www.alphaxiv.org/search?q=Outplaying+Elite+Table+Tennis+Players+with+an+Autonomous+Robot) · [DOI](https://doi.org/10.1038/s41586-026-10338-5) | [GitHub（数据 / 伪代码）](https://github.com/SonyResearch/ace_public) |
| 2025 | **Whole Body Model Predictive Control for Spin-Aware Quadrupedal Table Tennis** | [alphaXiv 2025.10](https://www.alphaxiv.org/abs/2510.08754) | — |
| 2025 | 🌟️ **PACE: Physics Augmentation for Coordinated End-to-end Reinforcement Learning toward Versatile Humanoid Table Tennis** | [alphaXiv 2025.09](https://www.alphaxiv.org/abs/2509.21690) | [Project](https://purdue-tracelab.github.io/ttrobot.github.io/)<br>[GitHub](https://github.com/purdue-tracelab/TTRL-ICRA2026) |
| 2025 | 🌟️ **HITTER: A HumanoId Table TEnnis Robot via Hierarchical Planning and Learning** | [alphaXiv 2025.08](https://www.alphaxiv.org/abs/2508.21043) | — |
| 2025 | **SpikePingpong: High-Frequency Spike Vision-based Robot Learning for Precise Striking in Table Tennis Game** | [alphaXiv 2025.06](https://www.alphaxiv.org/abs/2506.06690) | [Project](https://pkuhaowang.github.io/SpikePingpong/)<br>[GitHub](https://github.com/PKUHaoWang/SpikePingpong) |
| 2025 | **Towards Ball Spin and Trajectory Analysis in Table Tennis Broadcast Videos via Physically Grounded Synthetic-to-Real Transfer** | [alphaXiv 2025.04](https://www.alphaxiv.org/abs/2504.19863) | [Project](https://kiedani.github.io/CVPRW2025/)<br>[GitHub](https://github.com/KieDani/SpinAndTrajectoryTableTennis) |
| 2025 | **LATTE-MV: Learning to Anticipate Table Tennis Hits from Monocular Videos** | [alphaXiv 2025.03](https://www.alphaxiv.org/abs/2503.20936) | [Project](https://sastry-group.github.io/LATTE-MV/)<br>[GitHub](https://github.com/sastry-group/LATTE-MV) |
| 2025 | **Catching Spinning Table Tennis Balls in Simulation with End-to-End Curriculum Reinforcement Learning** | [alphaXiv 检索](https://www.alphaxiv.org/search?q=Catching+Spinning+Table+Tennis+Balls+in+Simulation+with+End-to-End+Curriculum+Reinforcement+Learning) · [DOI](https://doi.org/10.1016/j.engappai.2025.111285) | — |
| 2024 | 🌟️ **Achieving Human Level Competitive Robot Table Tennis** | [alphaXiv 2024.08](https://www.alphaxiv.org/abs/2408.03906) | [GitHub](https://github.com/google-deepmind/competitive_robot_table_tennis) |
| 2024 | **Strategy and Skill Learning for Physics-based Table Tennis Animation** | [alphaXiv 2024.07](https://www.alphaxiv.org/abs/2407.16210) | [GitHub](https://github.com/jiashunwang/PhysicsPingPong) |
| 2023 | 🌟️ **Robotic Table Tennis: A Case Study into a High Speed Learning System** | [alphaXiv 2023.09](https://www.alphaxiv.org/abs/2309.03315) | — |
| 2023 | **Data-Efficient Online Learning of Ball Placement in Robot Table Tennis** | [alphaXiv 2023.08](https://www.alphaxiv.org/abs/2308.14562) | — |
| 2023 | **Safe & Accurate at Speed with Tendons: A Robot Arm for Exploring Dynamic Motion** | [alphaXiv 2023.07](https://www.alphaxiv.org/abs/2307.02654) | — |
| 2023 | **Reinforcement Learning with Model-based Feedforward Inputs for Robotic Table Tennis** | [alphaXiv 检索](https://www.alphaxiv.org/search?q=Reinforcement+Learning+with+Model-based+Feedforward+Inputs+for+Robotic+Table+Tennis) · [DOI](https://doi.org/10.1007/s10514-023-10140-6) | — |
| 2023 | **A Table-Tennis Robot Control Strategy for Returning High-Speed Spinning Ball** | [alphaXiv 检索](https://www.alphaxiv.org/search?q=A+Table-Tennis+Robot+Control+Strategy+for+Returning+High-Speed+Spinning+Ball) · [DOI](https://doi.org/10.1109/tmech.2023.3316165) | — |
| 2022 | **GoalsEye: Learning High Speed Precision Table Tennis on a Physical Robot** | [alphaXiv 2022.10](https://www.alphaxiv.org/abs/2210.03662) | — |
| 2022 | **i-Sim2Real: Reinforcement Learning of Robotic Policies in Tight Human-Robot Interaction Loops** | [alphaXiv 2022.07](https://www.alphaxiv.org/abs/2207.06572) | — |
| 2020 | **Sample-efficient Reinforcement Learning in Robotic Table Tennis** | [alphaXiv 2020.11](https://www.alphaxiv.org/abs/2011.03275) | — |
| 2020 | **Learning to Play Table Tennis From Scratch using Muscular Robots** | [alphaXiv 2020.06](https://www.alphaxiv.org/abs/2006.05935) | [Project](https://muscularTT.embodied.ml)<br>[GitHub](https://github.com/intelligent-soft-robots/learning_table_tennis_from_scratch) |
| 2020 | **Robotic Table Tennis with Model-Free Reinforcement Learning** | [alphaXiv 2020.03](https://www.alphaxiv.org/abs/2003.14398) | — |
|   |   |   | [Back to top ↑](#table-of-contents) |

#### 6.5.2 Tennis

| Year | Title | Paper | GitHub |
|:----:|-------|-------|--------|
| 2026 | **ATHLETE: Learning Reactive Humanoid Tennis via Trajectory-Guided Motion Matching** | [alphaXiv 2026.10](https://www.alphaxiv.org/abs/2610.13572) | [Project](https://hazintihoa.github.io/ATHLETE/)<br>[GitHub](https://github.com/HazinTihoa/athlete-humanoid-tennis) |
| 2026 | 🌟️ **AdaPT: Towards Professional Tennis Styles for Humanoid Robots with Adaptive Motion Planning and Tracking** | [alphaXiv 2026.08](https://www.alphaxiv.org/abs/2608.20087) | [Project](https://humanoidtennis.github.io/AdaPT/)<br>[GitHub](https://github.com/noitom-robotics/AdaPT) |
| 2026 | 🌟️ **TaskNPoint: How to Teach Your Humanoid to Hit a Backhand in Minutes** | [alphaXiv 2026.06](https://www.alphaxiv.org/abs/2606.26215) | [Project](https://ilonadem.github.io/tasknpoint_website/)<br>[GitHub](https://github.com/wernerb43/tasknpoint) |
| 2026 | **CyboRacket: A Perception-to-Action Framework for Humanoid Racket Sports** | [alphaXiv 2026.03](https://www.alphaxiv.org/abs/2603.14605) | — |
| 2026 | 🌟️ **Learning Athletic Humanoid Tennis Skills from Imperfect Human Motion Data** | [alphaXiv 2026.03](https://www.alphaxiv.org/abs/2603.12686) | [Project](https://zzk273.github.io/LATENT/)<br>[GitHub](https://github.com/GalaxyGeneralRobotics/LATENT) |
| 2023 | **Vid2Player3D: Learning Physically Simulated Tennis Skills from Broadcast Videos** | [alphaXiv 检索](https://www.alphaxiv.org/search?q=Learning+Physically+Simulated+Tennis+Skills+from+Broadcast+Videos) · [DOI](https://doi.org/10.1145/3592408) | [Project](https://research.nvidia.com/labs/toronto-ai/vid2player3d/)<br>[GitHub](https://github.com/nv-tlabs/vid2player3d) |
| 2023 | **Ball Tracking and Trajectory Prediction System for Tennis Robots** | [alphaXiv 检索](https://www.alphaxiv.org/search?q=Ball+Tracking+and+Trajectory+Prediction+System+for+Tennis+Robots) · [DOI](https://doi.org/10.1093/jcde/qwad054) | — |
| 2022 | **ESTHER: Athletic Mobile Manipulator System for Robotic Wheelchair Tennis** | [alphaXiv 2022.10](https://www.alphaxiv.org/abs/2210.02517) | — |
|   |   |   | [Back to top ↑](#table-of-contents) |

#### 6.5.3 Badminton

| Year | Title | Paper | GitHub |
|:----:|-------|-------|--------|
| 2026 | **Beyond Hitting: Learning Diverse Humanoid Badminton Skills with Targeted Return Control** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.03794) | — |
| 2026 | **Humanoid Badminton: Learning Dynamic Racket Skills from Limited Human Motion Data** | [alphaXiv 2026.09](https://www.alphaxiv.org/abs/2609.31840) | [Project](https://sunlight02.github.io/humanoid-badminton/) |
| 2026 | **Learning Human-Like Badminton Skills for Humanoid Robots** | [alphaXiv 2026.02](https://www.alphaxiv.org/abs/2602.08370) | — |
| 2025 | **Humanoid Whole-Body Badminton via an Annealed Reinforcement Learning Curriculum** | [alphaXiv 2025.11](https://www.alphaxiv.org/abs/2511.11218) | [Project](https://humanoid-badminton.github.io/Humanoid-Whole-Body-Badminton-via-Multi-Stage-Reinforcement-Learning/)<br>[GitHub（项目页）](https://github.com/Humanoid-Badminton/Humanoid-Whole-Body-Badminton-via-Multi-Stage-Reinforcement-Learning) |
| 2025 | 🌟️ **Learning Coordinated Badminton Skills for Legged Manipulators** | [alphaXiv 2025.05](https://www.alphaxiv.org/abs/2505.22974) | [GitHub](https://github.com/nolie-rolie/athletic-loco-manipulation) |
| 2025 | **Integrating Learning-Based Manipulation and Physics-Based Locomotion for Whole-Body Badminton Robot Control** | [alphaXiv 2025.04](https://www.alphaxiv.org/abs/2504.17771) | [Project](https://dreamstarring.github.io/HAMLET/) |
| 2025 | **Imitation-relaxation Reinforcement Learning for Sparse Badminton Strikes via Dynamic Trajectory Generation** | [alphaXiv 检索](https://www.alphaxiv.org/search?q=Imitation-relaxation+Reinforcement+Learning+for+Sparse+Badminton+Strikes+via+Dynamic+Trajectory+Generation) · [DOI](https://doi.org/10.3389/fnbot.2025.1649870) | — |
| 2022 | **A Novel Method of Shuttlecock Trajectory Tracking and Prediction for a Badminton Robot** | [alphaXiv 检索](https://www.alphaxiv.org/search?q=A+Novel+Method+of+Shuttlecock+Trajectory+Tracking+and+Prediction+for+a+Badminton+Robot) · [DOI](https://doi.org/10.1017/s0263574721001053) | — |
|   |   |   | [Back to top ↑](#table-of-contents) |

#### 6.5.4 Football

| Year | Title | Paper | GitHub |
|:----:|-------|-------|--------|
| 2026 | **Joga: Learning Agile Humanoid Soccer Skills with Active Vision** | [Paper 2026.11](https://www.alphaxiv.org/abs/2611.joga-humanoid-soccer) | [Project](https://joga.csail.mit.edu/) |
| 2026 | **Playing Soccer Like Humans Do: Learning Versatile and Agile Humanoid Soccer via Latent Motion Priors** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.06564) | — |
| 2026 | **DAVIS: A Depth-Only End-to-End Active-Vision Framework for Humanoid Soccer Skills** | [alphaXiv 2026.09](https://www.alphaxiv.org/abs/2609.28175) | [Project](https://thusi-lab.github.io/DAVIS/) |
| 2026 | 🌟️ **SkillX: Unified Multi-Skill Policy Learning for Humanoid Soccer** | [alphaXiv 2026.09](https://www.alphaxiv.org/abs/2609.06718) | [Project](https://yzc0731.github.io/SkillX/) |
| 2026 | **RoboNaldo: Accurate, Stable and Powerful Humanoid Soccer Shooting via Motion-Guided Curriculum Reinforcement Learning** | [alphaXiv 2026.06](https://www.alphaxiv.org/abs/2606.11092) | [Project](https://opendrivelab.com/RoboNaldo/)<br>[GitHub](https://github.com/OpenDriveLab/RoboNaldo) |
| 2026 | **Learning Soccer Skills for Humanoid Robots: A Progressive Perception-Action Framework** | [alphaXiv 2026.02](https://www.alphaxiv.org/abs/2602.05310) | [Project](https://kongjipeng.github.io/projects/paid/)<br>[GitHub](https://github.com/TeleHuman/HumanoidSoccer) |
| 2025 | **Learning Agile Striker Skills for Humanoid Soccer Robots from Noisy Sensory Input** | [alphaXiv 2025.12](https://www.alphaxiv.org/abs/2512.06571) | [Project](https://humanoidsoccer.github.io)<br>[GitHub](https://github.com/Daffan/humanoid-soccer) |
| 2025 | **Learning Vision-Driven Reactive Soccer Skills for Humanoid Robots** | [alphaXiv 2025.11](https://www.alphaxiv.org/abs/2511.03996) | [Project](https://humanoid-kick.github.io) |
| 2025 | 🌟️ **Humanoid Goalkeeper: Learning from Position Conditioned Task-Motion Constraints** | [alphaXiv 2025.10](https://www.alphaxiv.org/abs/2510.18002) | [Project](https://humanoid-goalkeeper.github.io/Goalkeeper/)<br>[GitHub](https://github.com/InternRobotics/Humanoid-Goalkeeper) |
| 2025 | **Toward Real-World Cooperative and Competitive Soccer with Quadrupedal Robot Teams** | [alphaXiv 2025.05](https://www.alphaxiv.org/abs/2505.13834) | — |
| 2025 | **Dribble Master: Learning Agile Humanoid Dribbling through Legged Locomotion** | [alphaXiv 2025.05](https://www.alphaxiv.org/abs/2505.12679) | [Project](https://zhuoheng0910.github.io/dribble-master/)<br>[GitHub](https://github.com/Zhuoheng0910/DribbleMaster) |
| 2024 | **Preferenced Oracle Guided Multi-mode Policies for Dynamic Bipedal Loco-Manipulation** | [alphaXiv 2024.10](https://www.alphaxiv.org/abs/2410.01030) | [Project](https://indweller.github.io/ogmplm/)<br>[GitHub](https://github.com/DRCL-USC/ogmp_isaac) |
| 2023 | **Learning Agile Soccer Skills for a Bipedal Robot with Deep Reinforcement Learning** | [alphaXiv 2023.04](https://www.alphaxiv.org/abs/2304.13653) | — |
| 2023 | 🌟️ **DribbleBot: Dynamic Legged Manipulation in the Wild** | [alphaXiv 2023.04](https://www.alphaxiv.org/abs/2304.01159) | [Project](https://gmargo11.github.io/dribblebot/)<br>[GitHub](https://github.com/Improbable-AI/dribblebot) |
| 2022 | **Creating a Dynamic Quadrupedal Robotic Goalkeeper with Reinforcement Learning** | [alphaXiv 2022.10](https://www.alphaxiv.org/abs/2210.04435) | — |
|   |   |   | [Back to top ↑](#table-of-contents) |

#### 6.5.5 Basketball

| Year | Title | Paper | GitHub |
|:----:|-------|-------|--------|
| 2025 | **Learning to Ball: Composing Policies for Long-Horizon Basketball Moves** | [alphaXiv 2025.09](https://www.alphaxiv.org/abs/2509.22442) | [Project](https://pei-xu.github.io/basketball)<br>[GitHub](https://github.com/xupei0610/basketball) |
| 2025 | 🌟️ **SkillMimic-V2: Learning Robust and Generalizable Interaction Skills from Sparse and Noisy Demonstrations** | [alphaXiv 2025.05](https://www.alphaxiv.org/abs/2505.02094) | [Project](https://ingrid789.github.io/SkillMimicV2/)<br>[GitHub](https://github.com/Ingrid789/SkillMimic-V2) |
| 2024 | 🌟️ **SkillMimic: Learning Basketball Interaction Skills from Demonstrations** | [alphaXiv 2024.08](https://www.alphaxiv.org/abs/2408.15270) | [Project](https://ingrid789.github.io/SkillMimic/)<br>[GitHub](https://github.com/wyhuai/SkillMimic) |
| 2023 | **PhysHOI: Physics-Based Imitation of Dynamic Human-Object Interaction** | [alphaXiv 2023.12](https://www.alphaxiv.org/abs/2312.04393) | [Project](https://wyhuai.github.io/physhoi-page/)<br>[GitHub](https://github.com/wyhuai/PhysHOI) |
|   |   |   | [Back to top ↑](#table-of-contents) |

### 6.6 Humanoid Datasets & Benchmarks

| Year | Title | Paper | GitHub |
|:----:|-------|-------|--------|
| 2026 | **HumanoidDojo: A Comprehensive Humanoid Loco-Manipulation Benchmark for Whole-Body Coordination and Long-Horizon Tasks** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.11989) | [Project](https://humanoiddojo.github.io/)<br>[GitHub](https://github.com/HumanoidDojo/HumanoidDojo-Benchmark) |
| 2026 | **LocoMan: A Large-Scale Dataset and Benchmark for Whole-Body Humanoid Loco-Manipulation** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.01678) | [Project](https://zhutengjie.github.io/LocoMan_page/)<br>[GitHub](https://github.com/LocoManBench/LocoMan) |
| 2026 | **HUMANO: A Large-Scale Benchmark for Generalist Humanoid Loco-Manipulation** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.41337) | [Project](https://symbiosis-robotics.github.io/HUMANO/)<br>[GitHub](https://github.com/Symbiosis-Robotics/HUMANO) |
| 2026 | **HuScale: Scalable Task-Level Data Generation for Humanoid Loco-Manipulation with KeypointVLA** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.36260) | [Project](https://guanyucai-sjtu.github.io/huscale-project-page/)<br>[GitHub](https://github.com/GuanyuCai-SJTU/Huscale) |
| 2026 | **BiGym 2.0: Benchmarking Learned and Agent-Developed Policies for Humanoid Household Manipulation** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.07594) | [Project](https://bigym2.github.io/)<br>[GitHub](https://github.com/swirl-uk/BiGym2) |
| 2026 | **LocoManiLab: A Unified Testbed for Data, Policies, Controllers, and Deployment in Humanoid Loco-Manipulation** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.30876) | [Project](https://locomanilab.github.io/)<br>[GitHub](https://github.com/Gamma-Robot/LocoManiLab) |
|   |   |   | [Back to top ↑](#table-of-contents) |

## 7. Animation / Motion Synthesis

### [7.1 Mimic](#61-motion-tracking)

| Year | Title | Paper | GitHub |
|:----:|-------|-------|--------|
| 2025 |  🌟️ **MimicKit: A Reinforcement Learning Framework for Motion Imitation and Control** | [arXiv 2025.10](https://www.alphaxiv.org/abs/2510.13794) | [GitHub](https://github.com/xbpeng/MimicKit) |
| 2025 | **PhysHMR: Learning Humanoid Control Policies from Vision for Physically Plausible Human Motion Reconstruction** | [arXiv 2025.10](https://www.alphaxiv.org/abs/2510.02566) | — |
| 2025 | **Feature-Based vs. GAN-Based Learning from Demonstrations: When and Why** | [arXiv 2025.07](https://www.alphaxiv.org/abs/2507.05906) | — |
| 2025 | **AMOR: Adaptive Character Control through Multi-Objective Reinforcement Learning** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.23708) | — |
| 2023 | 🌟️🌟️ **PHC: Perpetual Humanoid Control for Real-time Simulated Avatars** | [arXiv 2023.05](https://www.alphaxiv.org/abs/2305.06456) | [GitHub](https://github.com/ZhengyiLuo/PHC) |
| 2023 | **DiffMimic: Efficient Motion Mimicking with Differentiable Physics** | [arXiv 2023.05](https://www.alphaxiv.org/abs/2304.03274) | [Project](https://diffmimic.github.io/)<br>[GitHub](https://github.com/jiawei-ren/diffmimic) |
| 2021 | 🌟️ **AMP: Adversarial Motion Priors for Stylized Physics-Based Character Control** | [arXiv 2021.04](https://www.alphaxiv.org/abs/2104.02180) | [GitHub](https://github.com/isaac-sim/IsaacGymEnvs) |
| 2019 | **Advantage-Weighted Regression: Simple and Scalable Off-Policy Reinforcement Learning** | [arXiv 2019.10](https://www.alphaxiv.org/abs/1910.00177) | [Project](https://xbpeng.github.io/projects/AWR/index.html)<br>[GitHub](https://github.com/xbpeng/awr) |
| 2018 | **SFV: Reinforcement Learning of Physical Skills from Videos** | [arXiv 2018.10](https://www.alphaxiv.org/abs/1810.03599) | — |
| 2018 |  🌟️ **DeepMimic: Example-Guided Deep Reinforcement Learning of Physics-Based Character Skills** | [arXiv 2018.04](https://www.alphaxiv.org/abs/1804.02717) | [Project](https://xbpeng.github.io/projects/DeepMimic/index.html)<br>[GitHub](https://github.com/xbpeng/DeepMimic) |
|   |   |   | [Back to top ↑](#table-of-contents) |

### [7.2 InterMimic](#62-loco-manipulation)

- https://github.com/soraproducer/Awesome-Human-Interaction-Motion-Generation

| Year | Title | Paper | GitHub |
|:----:|-------|-------|--------|
| 2026 | **One Policy, Many Bodies: Cooperative Human-Object Interaction with Heterogeneous Teams** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.30312) | — |
| 2026 | **Unifying Physics-Based Humanoid Interaction with a Context-Conditioned Interaction Prior** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.06591) | [Project](https://jiann-li.github.io/chip-project/)<br>[GitHub](https://github.com/jiann-li/chip_release) |
| 2026 | **HiPHI: A Large-Scale Benchmark for High-Precision Human Motion and Object-Interaction** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.16222) | [Project](https://noitom-robotics.github.io/hiphi/)<br>[GitHub](https://github.com/noitom-robotics/hiphi) |
| 2026 | **WristMimic: Full-Body Humanoid Control with Wrist-Guided Manipulation** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.06438) | — |
| 2026 | **InterPrior: Scaling Generative Control for Physics-Based Human-Object Interactions** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.06035) | [Project](https://sirui-xu.github.io/InterPrior/)<br>[GitHub](https://github.com/Sirui-Xu/InterPrior) |
| 2025 | **Efficient and Scalable Monocular Human-Object Interaction Motion Reconstruction** | [arXiv 2025.12](https://www.alphaxiv.org/abs/2512.00960) | [GitHub](https://github.com/wenboran2002/open4dhoi_code) |
| 2025 | **InterAct: Advancing Large-Scale Versatile 3D Human-Object Interaction Generation** | [arXiv 2025.09](https://www.alphaxiv.org/abs/2509.09555) | [Project](https://sirui-xu.github.io/InterAct/)<br>[GitHub](https://github.com/wzyabcas/InterAct) |
| 2025 | **LHM-Humanoid: Long-Horizon Human Motion Control for Continuous Object Transport** | [arXiv 2025.08](https://www.alphaxiv.org/abs/2508.16943) | — |
| 2025 | **SimGenHOI: Physically Realistic Whole-Body Humanoid-Object Interaction** | [arXiv 2025.08](https://www.alphaxiv.org/abs/2508.14120) | [Project](https://xingxingzuo.github.io/simgen_hoi/) |
| 2025 | **MAMMA: Markerless & Automatic Multi-Person Motion Action Capture** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.13040) | [Project](https://mamma.is.tue.mpg.de)<br>[GitHub](https://github.com/cuevhv/mamma) |
| 2025 | **MaskedManipulator: Versatile Whole-Body Manipulation** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.19086) | [Project](https://research.nvidia.com/labs/par/maskedmanipulator/)<br>[GitHub](https://github.com/NVlabs/ProtoMotions) |
| 2025 | **Emergent Active Perception and Dexterity of Simulated Humanoids from Visual Reinforcement Learning** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.12278) | — |
| 2025 | **PICO: Reconstructing 3D People In Contact with Objects** | [arXiv 2025.04](https://www.alphaxiv.org/abs/2504.17695) | [Project](https://pico.is.tue.mpg.de)<br>[GitHub](https://github.com/alparius/pico) |
| 2025 | **HUMOTO: A 4D Dataset of Mocap Human Object Interactions** | [arXiv 2025.04](https://www.alphaxiv.org/abs/2504.10414) | [Project](https://jiaxin-lu.github.io/humoto/)<br>[GitHub](https://github.com/Jiaxin-Lu/humoto) |
| 2025 | 🌟️ **TokenHSI: Unified Synthesis of Physical Human-Scene Interactions through Task Tokenization** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.19901) | [Project](https://liangpan99.github.io/TokenHSI/)<br>[GitHub](https://github.com/liangpan99/TokenHSI) |
| 2025 | 🌟️ **InterMimic: Towards Universal Whole-Body Control for Physics-Based Human-Object Interactions** | [arXiv 2025.02](https://www.alphaxiv.org/abs/2502.20390) | [Project](https://sirui-xu.github.io/InterMimic/)<br>[GitHub](https://github.com/Sirui-Xu/InterMimic) |
| 2024 | **Omnigrasp: Grasping Diverse Objects with Simulated Humanoids** | [arXiv 2024.07](https://www.alphaxiv.org/abs/2407.11385) | [GitHub](https://github.com/ZhengyiLuo/Omnigrasp) |
| 2024 | **CORE4D: A 4D Human-Object-Human Interaction Dataset for Collaborative Object REarrangement** | [arXiv 2024.06](https://www.alphaxiv.org/abs/2406.19353) | [Project](https://core4d.github.io/)<br>[GitHub](https://github.com/leolyliu/CORE4D-Instructions) |
| 2024 | 🌟️ **Human-Object Interaction from Human-Level Instructions** | [arXiv 2024.07](https://www.alphaxiv.org/abs/2406.17840) | [Project](https://hoifhli.github.io/)<br>[GitHub](https://github.com/zhenkirito123/hoifhli_release)<br>[GitHub](https://github.com/lijiaman/omomo_release) |
| 2024 | 🌟️ **CooHOI: Learning Cooperative Human-Object Interaction with Manipulated Object Dynamics** | [arXiv 2024.07](https://www.alphaxiv.org/abs/2406.14558) | [Project](https://gao-jiawei.com/CooHOI/)<br>[GitHub](https://github.com/Winston-Gu/CooHOI) |
| 2024 | **AnySkill: Learning Open-Vocabulary Physical Skill for Interactive Agents** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.12835) | [Project](https://anyskill.github.io/)<br>[GitHub](https://github.com/jiemingcui/anyskill) |
| 2024 | **Inter-X: Towards Versatile Human-Human Interaction Analysis** | [arXiv 2023.12](https://www.alphaxiv.org/abs/2312.16051) | [Project](https://liangxuy.github.io/inter-x/)<br>[GitHub](https://github.com/liangxuy/Inter-X) |
| 2023 | **Hierarchical Planning and Control for Box Loco-Manipulation** | [arXiv 2023.06](https://www.alphaxiv.org/abs/2306.09532) | [GitHub](https://github.com/ZhaomingXie/box_manipulation_release) |
|   |   |   | [Back to top ↑](#table-of-contents) |

### [7.3 MeshMimic](#63-real2sim--parkour)

| Year | Title | Paper | GitHub |
|:----:|-------|-------|--------|
| 2026 | **TERRA: Terrain-Aware Reconstruction, Retargeting and Control for Musculoskeletal Locomotion** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.38653) | [Project](https://cnai.epfl.ch/terra/)<br>[GitHub](https://github.com/amathislab/terra) |
| 2025 | 🌟️ **PARC: Physics-based Augmentation with Reinforcement Learning for Character Controllers** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.04002) | [GitHub](https://github.com/mshoe/PARC) |
| 2025 | **Physics-Based Motion Imitation with Adversarial Differential Discriminators** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.04961) | [Project](https://add-moo.github.io/)<br>[GitHub](https://github.com/xbpeng/MimicKit) |
| 2025 | 🌟️ **HIL: Hybrid Imitation Learning of Diverse Parkour Skills from Videos** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.12619) | [Project](https://jiashunwang.github.io/HIL/)<br>[GitHub](https://github.com/jiashunwang/Hybrid-Motion-Imitation) |
| 2024 | 🌟️ **Hierarchical World Models as Visual Whole-Body Humanoid Controllers** | [arXiv 2024.05](https://www.alphaxiv.org/abs/2405.18418) | [Project](https://www.nicklashansen.com/rlpuppeteer/)<br>[GitHub](https://github.com/nicklashansen/puppeteer) |
|   |   |   | [Back to top ↑](#table-of-contents) |

### [7.4 MimicGen](#64-behavior-foundation-models-bfm)

### 7.4.1 Kinematic Motion Generation

| Year | Title | Paper | GitHub |
|:----:|-------|-------|--------|
| 2026 | **Do as SIMON Says: Agentic Self-Improving Motion Synthesis for Humanoid Robots** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.35514) | [Project](https://simon-agentic-humanoid.github.io) |
| 2026 | **Comet: Growing Full-Body Motion from Egocentric Observations** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.25656) | [Project](https://research.nvidia.com/labs/dair/comet/) |
| 2026 | **Video Models are Excellent Motion Models** | [arXiv 2026.11](https://www.alphaxiv.org/abs/2611.32432) | [Project](https://video-beats-motion.github.io/) |
| 2026 | **Kimodo: Scaling Controllable Human Motion Generation** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.15546) | [Project](https://research.nvidia.com/labs/sil/projects/kimodo/)<br>[GitHub](https://github.com/nv-tlabs/kimodo) |
| 2025 | **HY-Motion 1.0: Scaling Flow Matching Models for Text-To-Motion Generation** | [arXiv 2025.12](https://www.alphaxiv.org/abs/2512.23464) | [GitHub](https://github.com/Tencent-Hunyuan/HY-Motion-1.0) |
| 2025 | **Go to Zero: Towards Zero-shot Motion Generation with Million-scale Data** | [arXiv 2025.07](https://www.alphaxiv.org/abs/2507.07095) | [Project](https://vankouf.github.io/MotionMillion/)<br>[GitHub](https://github.com/VankouF/MotionMillion-Codes) |
| 2025 | 🌟️ **GENMO: A GENeralist Model for Human MOtion** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.01425) | [Project](https://research.nvidia.com/labs/dair/gem/)<br>[GitHub](https://github.com/NVlabs/GENMO) |
| 2024 | **Robot Motion Diffusion Model: Motion Generation for Robotic Characters** | [Paper 2024.12](https://doi.org/10.1145/3680528.3687626) | [Project](https://cgl.ethz.ch/publications/papers/paperSer24c.php) |
| 2024 | **LaMP: Language-Motion Pretraining for Motion Generation, Retrieval, and Captioning** | [arXiv 2024.10](https://www.alphaxiv.org/abs/2410.07093) | [Project](https://aigc3d.github.io/LaMP/)<br>[GitHub](https://github.com/gentlefress/LaMP) |
| 2024 | **Flexible Motion In-betweening with Diffusion Models** | [arXiv 2024.05](https://www.alphaxiv.org/abs/2405.11126) | [Project](https://setarehc.github.io/CondMDI/)<br>[GitHub](https://github.com/setarehc/diffusion-motion-inbetweening) |
| 2024 | 🌟️ **Multi-Track Timeline Control for Text-Driven 3D Human Motion Generation** | [arXiv 2024.01](https://www.alphaxiv.org/abs/2401.08559) | [Project](https://mathis.petrovich.fr/stmc/)<br>[GitHub](https://github.com/nv-tlabs/stmc) |
| 2023 | 🌟️ **OmniControl: Control Any Joint at Any Time for Human Motion Generation** | [arXiv 2023.10](https://www.alphaxiv.org/abs/2310.08580) | [GitHub](https://github.com/neu-vi/omnicontrol) |
| 2023 | **TEDi: Temporally-Entangled Diffusion for Long-Term Motion Synthesis** | [arXiv 2023.07](https://www.alphaxiv.org/abs/2307.15042) | [Project](https://threedle.github.io/TEDi/)<br>[GitHub](https://github.com/threedle/TEDi) |
| 2023 | **Interactive Character Control with Auto-Regressive Motion Diffusion Models** | [arXiv 2023.06](https://www.alphaxiv.org/abs/2306.00416) | [Project](https://yi-shi94.github.io/amdm_page/)<br>[GitHub](https://github.com/Yi-Shi94/AMDM) |
| 2023 | **Example-based Motion Synthesis via Generative Motion Matching** | [arXiv 2023.06](https://www.alphaxiv.org/abs/2306.00378) | [GitHub](https://github.com/wyysf-98/GenMM) |
| 2023 | 🌟️ **Guided Motion Diffusion for Controllable Human Motion Synthesis** | [arXiv 2023.05](https://www.alphaxiv.org/abs/2305.12577) | [Project](https://korrawe.github.io/gmd-project/)<br>[GitHub](https://github.com/korrawe/guided-motion-diffusion) |
| 2023 | **InterGen: Diffusion-based Multi-human Motion Generation under Complex Interactions** | [arXiv 2023.04](https://www.alphaxiv.org/abs/2304.05684) | [Project](https://tr3e.github.io/intergen-page/)<br>[GitHub](https://github.com/tr3e/InterGen) |
| 2023 | **Trace and Pace: Controllable Pedestrian Animation via Guided Trajectory Diffusion** | [arXiv 2023.04](https://www.alphaxiv.org/abs/2304.01893) | [Project](https://research.nvidia.com/labs/toronto-ai/trace-pace/)<br>[GitHub](https://github.com/nv-tlabs/trace) |
| 2023 | **Human Motion Diffusion as a Generative Prior** | [arXiv 2023.03](https://www.alphaxiv.org/abs/2303.01418) | [Project](https://priormdm.github.io/priorMDM-page/)<br>[GitHub](https://github.com/priorMDM/priorMDM) |
| 2022 | 🌟️ **Human Motion Diffusion Model** | [arXiv 2022.09](https://www.alphaxiv.org/abs/2209.14916) | [Project](https://guytevet.github.io/mdm-page/)<br>[GitHub](https://github.com/GuyTevet/motion-diffusion-model)<br>[GitHub](https://github.com/priorMDM/priorMDM) |
| 2021 | **Robust Motion In-betweening** | [arXiv 2021.02](https://www.alphaxiv.org/abs/2102.04942) | [GitHub](https://github.com/ubisoft/ubisoft-laforge-animation-dataset) |
| 2020 | **Learning to Generate Diverse Dance Motions with Transformer** | [arXiv 2020.08](https://www.alphaxiv.org/abs/2008.08171) | [GitHub](https://github.com/lijiaman/motion_transformer) |
|   |   |   | [Back to top ↑](#table-of-contents) |

### 7.4.2 Latent Motion Generation

| Year | Title | Paper | GitHub |
|:----:|-------|-------|--------|
| 2026 | **A Generative Motion Rig for Artist-Driven Motion Authoring** | [Paper 2026.07](https://doi.org/10.1145/3799818.3812088) | [Project](https://studios.disneyresearch.com/2026/07/16/a-generative-motion-rig-for-artist-driven-motion-authoring/) |
| 2026 | 🌟️ **ARDY: Autoregressive Diffusion with Hybrid Representation for Interactive Human Motion Generation** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.08741) | [Project](https://research.nvidia.com/labs/sil/projects/ardy/)<br>[GitHub](https://github.com/nv-tlabs/ardy) |
| 2026 | 🌟️ **MotionBricks: Scalable Real-Time Motions with Modular Latent Generative Model and Smart Primitives** | [arXiv 2026.04](https://www.alphaxiv.org/abs/2604.24833) | [Project](https://nvlabs.github.io/motionbricks/)<br>[GitHub](https://github.com/NVlabs/GR00T-WholeBodyControl)<br>[GitHub](https://github.com/NVlabs/motionbricks) |
| 2025 | **Being-M0.5: A Real-Time Controllable Vision-Language-Motion Model** | [arXiv 2025.08](https://www.alphaxiv.org/abs/2508.07863) | [Project](https://beingbeyond.github.io/Being-M0.5/)<br>[GitHub](https://github.com/BeingBeyond/Being-M0.5) |
| 2025 | **MotionGPT3: Human Motion as a Second Modality** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.24086) | [Project](https://motiongpt3.github.io)<br>[GitHub](https://github.com/OpenMotionLab/MotionGPT3) |
| 2024 | **MotionGPT-2: A General-Purpose Motion-Language Model for Motion Generation and Understanding** | [arXiv 2024.10](https://www.alphaxiv.org/abs/2410.21747) | [GitHub](https://github.com/OpenMotionLab/MotionGPT) |
| 2024 | 🌟️ **MotionLCM: Real-time Controllable Motion Generation via Latent Consistency Model** | [arXiv 2024.04](https://www.alphaxiv.org/abs/2404.19759) | [Project](https://dai-wenxun.github.io/MotionLCM-page/)<br>[GitHub](https://github.com/Dai-Wenxun/MotionLCM) |
| 2023 | 🌟️ **HumanTOMATO: Text-aligned Whole-body Motion Generation** | [arXiv 2023.10](https://www.alphaxiv.org/abs/2310.12978) | [Project](https://lhchen.top/HumanTOMATO/)<br>[GitHub](https://github.com/IDEA-Research/HumanTOMATO) |
| 2023 | **T2M-GPT: Generating Human Motion from Textual Descriptions with Discrete Representations** | [arXiv 2023.01](https://www.alphaxiv.org/abs/2301.06052) | [Project](https://mael-zys.github.io/T2M-GPT/)<br>[GitHub](https://github.com/Mael-zys/T2M-GPT) |
| 2022 | 🌟️ **Executing your Commands via Motion Diffusion in Latent Space** | [arXiv 2022.12](https://www.alphaxiv.org/abs/2212.04048) | [Project](https://chenxin.tech/mld/)<br>[GitHub](https://github.com/ChenFengYe/motion-latent-diffusion) |
| 2022 | 🌟️ **TM2T: Stochastic and Tokenized Modeling for the Reciprocal Generation of 3D Human Motions and Texts** | [arXiv 2022.07](https://www.alphaxiv.org/abs/2207.01696) | [Project](https://ericguo5513.github.io/TM2T/)<br>[GitHub](https://github.com/EricGuo5513/HumanML3D) |
| 2022 | 🌟️ **TEMOS: Generating diverse human motions from textual descriptions** | [arXiv 2022.04](https://www.alphaxiv.org/abs/2204.14109) | [Project](https://mathis.petrovich.fr/temos/)<br>[GitHub](https://github.com/Mathux/TEMOS) |
| 2022 | 🌟️ **MotionCLIP: Exposing Human Motion Generation to CLIP Space** | [arXiv 2022.03](https://www.alphaxiv.org/abs/2203.08063) | [Project](https://guytevet.github.io/motionclip-page/)<br>[GitHub](https://github.com/GuyTevet/MotionCLIP) |
| 2021 | 🌟️ **Action-Conditioned 3D Human Motion Synthesis with Transformer VAE** | [arXiv 2021.04](https://www.alphaxiv.org/abs/2104.05670) | [GitHub](https://github.com/Mathux/ACTOR) |
| 2021 | 🌟️ **Character Controllers Using Motion VAEs** | [arXiv 2021.03](https://www.alphaxiv.org/abs/2103.14274) | [GitHub](https://github.com/electronicarts/character-motion-vaes) |
| 2020 | **Action2Motion: Conditioned Generation of 3D Human Motions** | [arXiv 2020.07](https://www.alphaxiv.org/abs/2007.15240) | [GitHub](https://github.com/EricGuo5513/action2motion) |
|   |   |   | [Back to top ↑](#table-of-contents) |

### 7.4.3 Physics-Based Latent Skill / Generative Controller

| Year | Title | Paper | GitHub |
|:----:|-------|-------|--------|
| 2026 | 🌟️ **GPC: Large-Scale Generative Pretraining for Transferable Motor Control** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.29148) | — |
| 2026 | **Spherical Latent Motion Prior for Physics-Based Simulated Humanoid Control** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.01294) | [GitHub](https://github.com/Colin-Jing/SLMP_Combat) |
| 2025 | **PLT: Part-Wise Latent Tokens as Adaptable Motion Priors for Physically Simulated Characters** | [Paper 2025.07](https://doi.org/10.1145/3721238.3730637) | [Project](https://jinseokbae.github.io/plt)<br>[GitHub](https://github.com/jinseokbae/plt) |
| 2025 | **ModSkill: Physical Character Skill Modularization** | [arXiv 2025.02](https://www.alphaxiv.org/abs/2502.14140) | [Project](https://yh2371.github.io/modskill/)<br>[GitHub](https://github.com/yh2371/ModSkill) |
| 2023 | **MoConVQ: Unified Physics-Based Motion Control via Scalable Discrete Representations** | [arXiv 2023.10](https://www.alphaxiv.org/abs/2310.10198) | [Project](https://moconvq.github.io/)<br>[GitHub](https://github.com/MoConVQ/MoConVQ) |
| 2023 | 🌟️ **PULSE: Universal Humanoid Motion Representations for Physics-Based Control** | [arXiv 2023.10](https://www.alphaxiv.org/abs/2310.04582) | [GitHub](https://github.com/ZhengyiLuo/PULSE) |
| 2023 | **C·ASE: Learning Conditional Adversarial Skill Embeddings for Physics-based Characters** | [arXiv 2023.09](https://www.alphaxiv.org/abs/2309.11351) | [GitHub](https://github.com/frank-zy-dou/CASE) |
| 2023 | 🌟️ **CALM: Conditional Adversarial Latent Models for Directable Virtual Characters** | [arXiv 2023.05](https://www.alphaxiv.org/abs/2305.02195) | [GitHub](https://github.com/NVlabs/CALM) |
| 2022 | **ControlVAE: Model-Based Learning of Generative Controllers for Physics-Based Characters** | [arXiv 2022.10](https://www.alphaxiv.org/abs/2210.06063) | [Project](https://heyuanyao-pku.github.io/Control-VAE/)<br>[GitHub](https://github.com/heyuanYao-pku/Control-VAE) |
| 2022 | 🌟️ **Physics-based character controllers using conditional VAEs** | [ACM Transactions on Graphics 2022.07](https://dl.acm.org/doi/10.1145/3528223.3530067) | [GitHub](https://github.com/facebookresearch/PhysicsVAE) |
| 2022 | 🌟️ **ASE: Large-Scale Reusable Adversarial Skill Embeddings for Physically Simulated Characters** | [arXiv 2022.05](https://www.alphaxiv.org/abs/2205.01906) | [Project](https://research.nvidia.com/labs/toronto-ai/ASE/)<br>[GitHub](https://github.com/nv-tlabs/ASE) |
|   |   |   | [Back to top ↑](#table-of-contents) |

### 7.4.4 Physics-Based Tracking / Planning / Control

| Year | Title | Paper | GitHub |
|:----:|-------|-------|--------|
| 2025 | 🌟️ **SMP: Reusable Score-Matching Motion Priors for Physics-Based Character Control** | [arXiv 2025.12](https://www.alphaxiv.org/abs/2512.03028) | [GitHub](https://github.com/xbpeng/MimicKit) |
| 2025 | **UniPhys: Unified Planner and Controller with Diffusion for Flexible Physics-Based Character Control** | [arXiv 2025.04](https://www.alphaxiv.org/abs/2504.12540) | [Project](https://wuyan01.github.io/uniphys-project/)<br>[GitHub](https://github.com/wuyan01/UniPhys) |
| 2025 | **Diffuse-CLoC: Guided Diffusion for Physics-based Character Look-ahead Control** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.11801) | — |
| 2024 | 🌟️ **CLoSD: Closing the Loop between Simulation and Diffusion for multi-task character control** | [arXiv 2024.10](https://www.alphaxiv.org/abs/2410.03441) | [Project](https://guytevet.github.io/CLoSD-page/)<br>[GitHub](https://github.com/GuyTevet/CLoSD) |
| 2024 | 🌟️ **MaskedMimic: Unified Physics-Based Character Control Through Masked Motion Inpainting** | [arXiv 2024.09](https://www.alphaxiv.org/abs/2409.14393) | [Project](https://research.nvidia.com/labs/par/maskedmimic/)<br>[GitHub](https://github.com/NVlabs/ProtoMotions) |
| 2024 | **SuperPADL: Scaling Language-Directed Physics-Based Control with Progressive Supervised Distillation** | [arXiv 2024.07](https://www.alphaxiv.org/abs/2407.10481) | — |
| 2024 | **PDP: Physics-Based Character Animation via Diffusion Policy** | [arXiv 2024.06](https://www.alphaxiv.org/abs/2406.00960) | [Project](https://tml.stanford.edu/PDP.github.io/)<br>[GitHub](https://github.com/Stanford-TML/PDP) |
| 2024 | **Taming Diffusion Probabilistic Models for Character Control** | [arXiv 2024.04](https://www.alphaxiv.org/abs/2404.15121) | [Project](https://aiganimation.github.io/CAMDM/)<br>[GitHub](https://github.com/AIGAnimation/CAMDM) |
| 2023 | **H-GAP: Humanoid Control with a Generalist Planner** | [arXiv 2023.12](https://www.alphaxiv.org/abs/2312.02682) | [Project](https://ycxuyingchen.github.io/hgap/)<br>[GitHub](https://github.com/facebookresearch/hgap) |
| 2023 | 🌟️ **Unified Human-Scene Interaction via Prompted Chain-of-Contacts** | [arXiv 2023.09](https://www.alphaxiv.org/abs/2309.07918) | [Project](https://xizaoqu.github.io/unihsi/)<br>[GitHub](https://github.com/OpenRobotLab/UniHSI) |
| 2023 | **PADL: Language-Directed Physics-Based Character Control** | [arXiv 2023.01](https://www.alphaxiv.org/abs/2301.13868) | [GitHub](https://github.com/nv-tlabs/PADL) |
| 2021 | **SuperTrack: Motion Tracking for Physically Simulated Characters Using Supervised Learning** | [Paper 2021.12](https://doi.org/10.1145/3478513.3480527) | — |
| 2020 | **UniCon: Universal Neural Controller For Physics-based Character Motion** | [arXiv 2020.11](https://www.alphaxiv.org/abs/2011.15119) | — |
|   |   |   | [Back to top ↑](#table-of-contents) |

### 7.4.5 Supporting Motion Models

| Year | Title | Paper | GitHub |
|:----:|-------|-------|--------|
| 2026 | **FlowHMR: Physically Plausible Motion Capture from Video** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.03691) | [Project](https://flowhmr.github.io/)<br>[GitHub](https://github.com/flowhmr/flowhmr) |
| 2026 | **SOMA: Unifying Parametric Human Body Models** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.16858) | [GitHub](https://github.com/NVlabs/SOMA-X) |
| 2025 | **PromptHMR: Promptable Human Mesh Recovery** | [arXiv 2025.04](https://www.alphaxiv.org/abs/2504.06397) | [GitHub](https://github.com/yufu-wang/PromptHMR) |
| 2025 | 🌟️ **ProtoMotions** | [arXiv 2025](https://www.alphaxiv.org/search?q=ProtoMotions) | [Project](https://nvlabs.github.io/ProtoMotions/)<br>[GitHub](https://github.com/NVlabs/ProtoMotions) |
| 2025 | **StableMotion: Training Motion Cleanup Models with Unpaired Corrupted Data** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.03154) | [Project](https://yxmu.foo/stablemotion-page/)<br>[GitHub](https://github.com/Murrol/StableMotion) |
| 2024 | **World-Grounded Human Motion Recovery via Gravity-View Coordinates** | [arXiv 2024.09](https://www.alphaxiv.org/abs/2409.06662) | [Project](https://zju3dv.github.io/gvhmr/)<br>[GitHub](https://github.com/zju3dv/GVHMR) |
| 2023 | **WHAM: Reconstructing World-grounded Humans with Accurate 3D Motion** | [arXiv 2023.12](https://www.alphaxiv.org/abs/2312.07531) | [Project](https://wham.is.tue.mpg.de/)<br>[GitHub](https://github.com/yohanshin/WHAM) |
| 2023 | 🌟️ **Motion-X: A Large-scale 3D Expressive Whole-body Human Motion Dataset** | [arXiv 2023.07](https://www.alphaxiv.org/abs/2307.00818) | [Project](https://motion-x-dataset.github.io)<br>[GitHub](https://github.com/IDEA-Research/Motion-X) |
| 2023 | 🌟️ **TMR: Text-to-Motion Retrieval Using Contrastive 3D Human Motion Synthesis** | [arXiv 2023.05](https://www.alphaxiv.org/abs/2305.00976) | [Project](https://mathis.petrovich.fr/tmr/)<br>[GitHub](https://github.com/Mathux/TMR) |
| 2022 | **MoCapAct: A Multi-Task Dataset for Simulated Humanoid Control** | [arXiv 2022.08](https://www.alphaxiv.org/abs/2208.07363) | [Project](https://microsoft.github.io/MoCapAct/)<br>[GitHub](https://github.com/microsoft/MoCapAct) |
| 2021 | **FrankMocap: A Monocular 3D Whole-Body Pose Estimation System via Regression and Integration** | [arXiv 2021.08](https://www.alphaxiv.org/abs/2108.06428) | [GitHub](https://github.com/facebookresearch/frankmocap) |
| 2020 | **Motion Capture from Internet Videos** | [arXiv 2020.08](https://www.alphaxiv.org/abs/2008.07931) | [GitHub](https://github.com/zju3dv/EasyMocap) |
| 2019 | **VIBE: Video Inference for Human Body Pose and Shape Estimation** | [arXiv 2019.12](https://www.alphaxiv.org/abs/1912.05656) | [GitHub](https://github.com/mkocabas/VIBE) |
| 2018 | **Exploration by Random Network Distillation** | [arXiv 2018.10](https://www.alphaxiv.org/abs/1810.12894) | [GitHub](https://github.com/openai/random-network-distillation) |
| 2017 | **End-to-end Recovery of Human Shape and Pose** | [arXiv 2017.12](https://www.alphaxiv.org/abs/1712.06584) | [Project](https://akanazawa.github.io/hmr/)<br>[GitHub](https://github.com/akanazawa/hmr) |
|   |   |   | [Back to top ↑](#table-of-contents) |

## 8. Supporting Methods

### 8.1 Visual Perception & 3D Reconstruction

| Year | Title | Paper | Code |
|:----:|-------|-------|------|
| 2026 | **EVIS: Real-Time Event Camera Simulation with Multimodal Supervision in NVIDIA Isaac Sim** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.08098) | [GitHub](https://github.com/spikelab-jhu/isaac-sim-event-camera-plugin) |
| 2026 | **Ultralytics YOLO26: Unified Real-Time End-to-End Vision Models** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.03748) | [GitHub](https://github.com/ultralytics/ultralytics) |
| 2026 | **VGGT-$Ω$** | [arXiv 2026.05](https://www.alphaxiv.org/abs/2605.15195) | [Project](https://vggt-omega.github.io/)<br>[GitHub](https://github.com/facebookresearch/vggt-omega) |
| 2026 | **Reconstruction by Generation: 3D Multi-Object Scene Reconstruction from Sparse Observations** | [arXiv 2026.04](https://www.alphaxiv.org/abs/2604.27106) | [Project](https://reconstruction-by-generation.github.io/)<br>[GitHub](https://github.com/TRI-ML/recgen) |
| 2026 | **LingBot-Map: Geometric Context Transformer for Streaming 3D Reconstruction** | [arXiv 2026.04](https://www.alphaxiv.org/abs/2604.14141) | [Project](https://technology.robbyant.com/lingbot-map)<br>[GitHub](https://github.com/Robbyant/lingbot-map) |
| 2026 | **Utonia: Toward One Encoder for All Point Clouds** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.03283) | [Project](https://pointcept.github.io/Utonia/)<br>[GitHub](https://github.com/Pointcept/Utonia) |
| 2026 | **Masked Depth Modeling for Spatial Perception** | [arXiv 2026.01](https://www.alphaxiv.org/abs/2601.17895) | [Project](https://technology.robbyant.com/lingbot-depth)<br>[GitHub](https://github.com/Robbyant/lingbot-depth) |
| 2026 | **DeFM: Learning Foundation Representations from Depth for Robotics** | [arXiv 2026.01](https://www.alphaxiv.org/abs/2601.18923) | [Project](https://de-fm.github.io/)<br>[GitHub](https://github.com/leggedrobotics/defm) |
| 2025 | **MeshSplatting: Differentiable Rendering with Opaque Meshes** | [arXiv 2025.12](https://www.alphaxiv.org/abs/2512.06818) | [Project](https://meshsplatting.github.io)<br>[GitHub](https://github.com/meshsplatting/mesh-splatting) |
| 2025 | **Fast-FoundationStereo: Real-Time Zero-Shot Stereo Matching** | [arXiv 2025.12](https://www.alphaxiv.org/abs/2512.11130) | [Project](https://nvlabs.github.io/Fast-FoundationStereo/)<br>[GitHub](https://github.com/NVlabs/Fast-FoundationStereo) |
| 2025 | **SAM 3D: 3Dfy Anything in Images** | [arXiv 2025.11](https://www.alphaxiv.org/abs/2511.16624) | [Project](https://alexsax.github.io/)<br>[GitHub](https://github.com/facebookresearch/sam-3d-objects) |
| 2025 | **SAM 3: Segment Anything with Concepts** | [arXiv 2025.11](https://www.alphaxiv.org/abs/2511.16719) | [GitHub](https://github.com/facebookresearch/sam3) |
| 2025 | **FastGS: Training 3D Gaussian Splatting in 100 Seconds** | [arXiv 2025.11](https://www.alphaxiv.org/abs/2511.04283) | [Project](https://fastgs.github.io/)<br>[GitHub](https://github.com/fastgs/FastGS) |
| 2025 | **Depth Anything 3: Recovering the Visual Space from Any Views** | [arXiv 2025.11](https://www.alphaxiv.org/abs/2511.10647) | [Project](https://depth-anything-3.github.io/)<br>[GitHub](https://github.com/ByteDance-Seed/Depth-Anything-3) |
| 2025 | **PlanarGS: High-Fidelity Indoor 3D Gaussian Splatting Guided by Vision-Language Planar Priors** | [arXiv 2025.10](https://www.alphaxiv.org/abs/2510.23930) | [Project](https://planargs.github.io/)<br>[GitHub](https://github.com/SJTU-ViSYS-team/PlanarGS) |
| 2025 | **CuSfM: CUDA-Accelerated Structure-from-Motion** | [arXiv 2025.10](https://www.alphaxiv.org/abs/2510.15271) | [GitHub](https://github.com/nvidia-isaac/pyCuSFM) |
| 2025 | **MapAnything: Universal Feed-Forward Metric 3D Reconstruction** | [arXiv 2025.09](https://www.alphaxiv.org/abs/2509.13414) | [Project](https://map-anything.github.io/)<br>[GitHub](https://github.com/facebookresearch/map-anything) |
| 2025 | **ViPE: Video Pose Engine for 3D Geometric Perception** | [arXiv 2025.08](https://www.alphaxiv.org/abs/2508.10934) | [Project](https://research.nvidia.com/labs/toronto-ai/vipe/)<br>[GitHub](https://github.com/nv-tlabs/vipe) |
| 2025 | **DINOv3** | [arXiv 2025.08](https://www.alphaxiv.org/abs/2508.10104) | [GitHub](https://github.com/facebookresearch/dinov3) |
| 2025 | **SpatialLM: Training Large Language Models for Structured Indoor Modeling** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.07491) | [Project](https://manycore-research.github.io/SpatialLM/)<br>[GitHub](https://github.com/manycore-research/SpatialLM) |
| 2025 | **Locate 3D: Real-World Object Localization via Self-Supervised Learning in 3D** | [arXiv 2025.04](https://www.alphaxiv.org/abs/2504.14151) | [GitHub](https://github.com/facebookresearch/locate-3d) |
| 2025 | **VGGT: Visual Geometry Grounded Transformer** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.11651) | [Project](https://vgg-t.github.io/)<br>[GitHub](https://github.com/facebookresearch/vggt) |
| 2025 | **Any6D: Model-free 6D Pose Estimation of Novel Objects** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.18673) | [GitHub](https://github.com/taeyeopl/Any6D) |
| 2025 | **6D Object Pose Tracking in Internet Videos for Robotic Manipulation** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.10307) | [GitHub](https://github.com/ponimatkin/freepose) |
| 2025 | **Video Depth Anything: Consistent Depth Estimation for Super-Long Videos** | [arXiv 2025.01](https://www.alphaxiv.org/abs/2501.12375) | [Project](https://videodepthanything.github.io/)<br>[GitHub](https://github.com/DepthAnything/Video-Depth-Anything) |
| 2025 | **FoundationStereo: Zero-Shot Stereo Matching** | [arXiv 2025.01](https://www.alphaxiv.org/abs/2501.09898) | [Project](https://nvlabs.github.io/FoundationStereo/)<br>[GitHub](https://github.com/NVlabs/FoundationStereo) |
| 2025 | **Depth Any Camera: Zero-Shot Metric Depth Estimation from Any Camera** | [arXiv 2025.01](https://www.alphaxiv.org/abs/2501.02464) | [Project](https://yuliangguo.github.io/depth-any-camera/)<br>[GitHub](https://github.com/yuliangguo/depth_any_camera) |
| 2024 | **3DGUT: Enabling Distorted Cameras and Secondary Rays in Gaussian Splatting** | [arXiv 2024.12](https://www.alphaxiv.org/abs/2412.12507) | [GitHub](https://github.com/nv-tlabs/3dgrut) |
| 2024 | **VLA-3D: A Dataset for 3D Semantic Scene Understanding and Navigation** | [arXiv 2024.11](https://www.alphaxiv.org/abs/2411.03540) | [GitHub](https://github.com/HaochenZ11/VLA-3D) |
| 2024 | **gsplat: An Open-Source Library for Gaussian Splatting** | [arXiv 2024.09](https://www.alphaxiv.org/abs/2409.06765) | [GitHub](https://github.com/nerfstudio-project/gsplat) |
| 2024 | **Sapiens: Foundation for Human Vision Models** | [arXiv 2024.08](https://www.alphaxiv.org/abs/2408.12569) | [GitHub](https://github.com/facebookresearch/sapiens) |
| 2024 | **SAM 2: Segment Anything in Images and Videos** | [arXiv 2024.08](https://www.alphaxiv.org/abs/2408.00714) | [Project](https://ronghanghu.com/)<br>[GitHub](https://github.com/facebookresearch/sam2) |
| 2024 | **3D Gaussian Ray Tracing: Fast Tracing of Particle Scenes** | [arXiv 2024.07](https://www.alphaxiv.org/abs/2407.07090) | [GitHub](https://github.com/nv-tlabs/3dgrut) |
| 2024 | **Point-SAM: Promptable 3D Segmentation Model for Point Clouds** | [arXiv 2024.06](https://www.alphaxiv.org/abs/2406.17741) | [Project](https://point-sam.github.io)<br>[GitHub](https://github.com/zyc00/Point-SAM) |
| 2024 | **Grounding Image Matching in 3D with MASt3R** | [arXiv 2024.06](https://www.alphaxiv.org/abs/2406.09756) | [GitHub](https://github.com/naver/mast3r) |
| 2024 | **Depth Anything V2** | [arXiv 2024.06](https://www.alphaxiv.org/abs/2406.09414) | [Project](https://depth-anything-v2.github.io)<br>[GitHub](https://github.com/DepthAnything/Depth-Anything-V2) |
| 2024 | **Gaussian Splatting Decoder for 3D-aware Generative Adversarial Networks** | [arXiv 2024.04](https://www.alphaxiv.org/abs/2404.10625) | [GitHub](https://github.com/Florian-Barthel/splatviz) |
| 2024 | **GauStudio: A Modular Framework for 3D Gaussian Splatting and Beyond** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.19632) | [GitHub](https://github.com/GAP-LAB-CUHK-SZ/gaustudio) |
| 2024 | **Grounded SAM: Assembling Open-World Models for Diverse Visual Tasks** | [arXiv 2024.01](https://www.alphaxiv.org/abs/2401.14159) | [GitHub](https://github.com/IDEA-Research/Grounded-SAM-2)<br>[GitHub](https://github.com/IDEA-Research/Grounded-Segment-Anything) |
| 2024 | **Depth Anything: Unleashing the Power of Large-Scale Unlabeled Data** | [arXiv 2024.01](https://www.alphaxiv.org/abs/2401.10891) | [Project](https://depth-anything.github.io)<br>[GitHub](https://github.com/LiheYoung/Depth-Anything) |
| 2023 | **Point Transformer V3: Simpler, Faster, Stronger** | [arXiv 2023.12](https://www.alphaxiv.org/abs/2312.10035) | [GitHub](https://github.com/Pointcept/PointTransformerV3) |
| 2023 | **Gaussian Splatting SLAM** | [arXiv 2023.12](https://www.alphaxiv.org/abs/2312.06741) | [Project](https://rmurai.co.uk/projects/GaussianSplattingSLAM/)<br>[GitHub](https://github.com/muskie82/MonoGS) |
| 2023 | **FoundationPose: Unified 6D Pose Estimation and Tracking of Novel Objects** | [arXiv 2023.12](https://www.alphaxiv.org/abs/2312.08344) | [Project](https://nvlabs.github.io/FoundationPose/)<br>[GitHub](https://github.com/NVlabs/FoundationPose) |
| 2023 | **EmbodiedScan: A Holistic Multi-Modal 3D Perception Suite Towards Embodied AI** | [arXiv 2023.12](https://www.alphaxiv.org/abs/2312.16170) | [GitHub](https://github.com/Sage-PhysicalAI/EmbodiedScan) |
| 2023 | **RoboDepth: Robust Out-of-Distribution Depth Estimation under Corruptions** | [arXiv 2023.10](https://www.alphaxiv.org/abs/2310.15171) | [Project](https://ldkong.com/RoboDepth)<br>[GitHub](https://github.com/worldbench/RoboDepth) |
| 2023 | **ConceptGraphs: Open-Vocabulary 3D Scene Graphs for Perception and Planning** | [arXiv 2023.09](https://www.alphaxiv.org/abs/2309.16650) | [Project](https://concept-graphs.github.io/)<br>[GitHub](https://github.com/concept-graphs/concept-graphs) |
| 2023 | **3D Gaussian Splatting for Real-Time Radiance Field Rendering** | [Paper 2023.07](https://doi.org/10.1145/3592433) | [GitHub](https://github.com/graphdeco-inria/gaussian-splatting) |
| 2023 | **SAM3D: Segment Anything in 3D Scenes** | [arXiv 2023.06](https://www.alphaxiv.org/abs/2306.03908) | [GitHub](https://github.com/Pointcept/SegmentAnything3D) |
| 2023 | **Neuralangelo: High-Fidelity Neural Surface Reconstruction** | [arXiv 2023.06](https://www.alphaxiv.org/abs/2306.03092) | [GitHub](https://github.com/NVlabs/neuralangelo) |
| 2023 | **H2-Mapping: Real-time Dense Mapping Using Hierarchical Hybrid Representation** | [arXiv 2023.06](https://www.alphaxiv.org/abs/2306.03207) | [GitHub](https://github.com/Robotics-STAR-Lab/H2-Mapping) |
| 2023 | **Track Anything: Segment Anything Meets Videos** | [arXiv 2023.04](https://www.alphaxiv.org/abs/2304.11968) | [GitHub](https://github.com/gaomingqi/Track-Anything) |
| 2023 | **Segment Everything Everywhere All at Once** | [arXiv 2023.04](https://www.alphaxiv.org/abs/2304.06718) | [GitHub](https://github.com/UX-Decoder/Segment-Everything-Everywhere-All-At-Once) |
| 2023 | **Segment Anything** | [arXiv 2023.04](https://www.alphaxiv.org/abs/2304.02643) | [Project](https://alexander-kirillov.github.io/)<br>[GitHub](https://github.com/facebookresearch/segment-anything) |
| 2023 | **DINOv2: Learning Robust Visual Features without Supervision** | [arXiv 2023.04](https://www.alphaxiv.org/abs/2304.07193) | [GitHub](https://github.com/facebookresearch/dinov2) |
| 2023 | **Grounding DINO: Marrying DINO with Grounded Pre-Training for Open-Set Object Detection** | [arXiv 2023.03](https://www.alphaxiv.org/abs/2303.05499) | [GitHub](https://github.com/IDEA-Research/GroundingDINO) |
| 2023 | **ZoeDepth: Zero-shot Transfer by Combining Relative and Metric Depth** | [arXiv 2023.02](https://www.alphaxiv.org/abs/2302.12288) | [Project](https://shariqfarooq123.github.io)<br>[GitHub](https://github.com/isl-org/ZoeDepth) |
| 2023 | **Nerfstudio: A Modular Framework for Neural Radiance Field Development** | [arXiv 2023.02](https://www.alphaxiv.org/abs/2302.04264) | [Project](https://docs.nerf.studio)<br>[GitHub](https://github.com/nerfstudio-project/nerfstudio) |
| 2023 | **ConceptFusion: Open-set Multimodal 3D Mapping** | [arXiv 2023.02](https://www.alphaxiv.org/abs/2302.07241) | [Project](https://concept-fusion.github.io/)<br>[GitHub](https://github.com/concept-fusion/concept-fusion) |
| 2022 | **Voxfield: Non-Projective Signed Distance Fields for Online Planning and 3D Reconstruction** | [Paper 2022.10](https://doi.org/10.1109/iros47612.2022.9981318) | [GitHub](https://github.com/v4rl-ucy/voxfield) |
| 2022 | **Point Transformer V2: Grouped Vector Attention and Partition-based Pooling** | [arXiv 2022.10](https://www.alphaxiv.org/abs/2210.05666) | [GitHub](https://github.com/Pointcept/PointTransformerV2) |
| 2022 | **iSDF: Real-Time Neural Signed Distance Fields for Robot Perception** | [arXiv 2022.04](https://www.alphaxiv.org/abs/2204.02296) | [Project](https://joeaortiz.github.io/iSDF/)<br>[GitHub](https://github.com/facebookresearch/iSDF) |
| 2021 | **NICE-SLAM: Neural Implicit Scalable Encoding for SLAM** | [arXiv 2021.12](https://www.alphaxiv.org/abs/2112.12130) | [Project](https://pengsongyou.github.io/nice-slam)<br>[GitHub](https://github.com/cvg/nice-slam) |
| 2021 | **Swin Transformer V2: Scaling Up Capacity and Resolution** | [arXiv 2021.11](https://www.alphaxiv.org/abs/2111.09883) | [GitHub](https://github.com/microsoft/Swin-Transformer) |
| 2021 | **ByteTrack: Multi-Object Tracking by Associating Every Detection Box** | [arXiv 2021.10](https://www.alphaxiv.org/abs/2110.06864) | [GitHub](https://github.com/FoundationVision/ByteTrack) |
| 2021 | **Panoptic Multi-TSDFs: a Flexible Representation for Online Multi-resolution Volumetric Mapping and Long-term Dynamic Scene Consistency** | [arXiv 2021.09](https://www.alphaxiv.org/abs/2109.10165) | [GitHub](https://github.com/ethz-asl/panoptic_mapping) |
| 2021 | **Swin Transformer: Hierarchical Vision Transformer using Shifted Windows** | [arXiv 2021.03](https://www.alphaxiv.org/abs/2103.14030) | [GitHub](https://github.com/microsoft/Swin-Transformer) |
| 2020 | **Torch-Points3D: A Modular Multi-Task Frameworkfor Reproducible Deep Learning on 3D Point Clouds** | [arXiv 2020.10](https://www.alphaxiv.org/abs/2010.04642) | [GitHub](https://github.com/torch-points3d/torch-points3d) |
| 2020 | **Accelerating 3D Deep Learning with PyTorch3D** | [arXiv 2020.07](https://www.alphaxiv.org/abs/2007.08501) | [GitHub](https://github.com/facebookresearch/pytorch3d) |
| 2020 | **End-to-End Object Detection with Transformers** | [arXiv 2020.05](https://www.alphaxiv.org/abs/2005.12872) | [GitHub](https://github.com/facebookresearch/detr) |
| 2020 | **Tracking Objects as Points** | [arXiv 2020.04](https://www.alphaxiv.org/abs/2004.01177) | [GitHub](https://github.com/xingyizhou/CenterTrack) |
| 2020 | **Convolutional Occupancy Networks** | [arXiv 2020.03](https://www.alphaxiv.org/abs/2003.04618) | [Project](https://autonomousvision.github.io/convolutional-occupancy-networks/)<br>[GitHub](https://github.com/autonomousvision/convolutional_occupancy_networks) |
| 2020 | **TEASER: Fast and Certifiable Point Cloud Registration** | [arXiv 2020.01](https://www.alphaxiv.org/abs/2001.07715) | [GitHub](https://github.com/MIT-SPARK/TEASER-plusplus) |
| 2019 | **MMDetection: Open MMLab Detection Toolbox and Benchmark** | [arXiv 2019.06](https://www.alphaxiv.org/abs/1906.07155) | [GitHub](https://github.com/open-mmlab/mmdetection) |
| 2019 | **3D Packing for Self-Supervised Monocular Depth Estimation** | [arXiv 2019.05](https://www.alphaxiv.org/abs/1905.02693) | [GitHub](https://github.com/TRI-ML/DDAD)<br>[GitHub](https://github.com/TRI-ML/packnet-sfm) |
| 2019 | **MS-TCN: Multi-Stage Temporal Convolutional Network for Action Segmentation** | [arXiv 2019.03](https://www.alphaxiv.org/abs/1903.01945) | [GitHub](https://github.com/yabufarha/ms-tcn) |
| 2018 | **OpenPose: Realtime Multi-Person 2D Pose Estimation using Part Affinity Fields** | [arXiv 2018.12](https://www.alphaxiv.org/abs/1812.08008) | [GitHub](https://github.com/CMU-Perceptual-Computing-Lab/openpose) |
| 2018 | **Deep Object Pose Estimation for Semantic Robotic Grasping of Household Objects** | [arXiv 2018.09](https://www.alphaxiv.org/abs/1809.10790) | [GitHub](https://github.com/NVlabs/Deep_Object_Pose) |
| 2018 | **Digging Into Self-Supervised Monocular Depth Estimation** | [arXiv 2018.06](https://www.alphaxiv.org/abs/1806.01260) | [GitHub](https://github.com/nianticlabs/monodepth2) |
| 2018 | **DensePose: Dense Human Pose Estimation In The Wild** | [arXiv 2018.02](https://www.alphaxiv.org/abs/1802.00434) | [GitHub](https://github.com/facebookresearch/DensePose) |
| 2018 | **Open3D: A Modern Library for 3D Data Processing** | [arXiv 2018.01](https://www.alphaxiv.org/abs/1801.09847) | [Project](https://www.open3d.org)<br>[GitHub](https://github.com/isl-org/Open3D) |
| 2018 | **Dynamic Graph CNN for Learning on Point Clouds** | [arXiv 2018.01](https://www.alphaxiv.org/abs/1801.07829) | [Project](https://liuziwei7.github.io/projects/DGCNN)<br>[GitHub](https://github.com/WangYueFt/dgcnn) |
| 2017 | **PointNet++: Deep Hierarchical Feature Learning on Point Sets in a Metric Space** | [arXiv 2017.06](https://www.alphaxiv.org/abs/1706.02413) | [GitHub](https://github.com/charlesq34/pointnet2) |
| 2016 | **PointNet: Deep Learning on Point Sets for 3D Classification and Segmentation** | [arXiv 2016.12](https://www.alphaxiv.org/abs/1612.00593) | [GitHub](https://github.com/charlesq34/pointnet) |
| 2016 | **Structure-from-Motion Revisited** | [Paper 2016.06](https://doi.org/10.1109/CVPR.2016.445) | [Project](https://colmap.github.io/)<br>[GitHub](https://github.com/colmap/colmap) |
| 2008 | **MeshLab: an Open-Source Mesh Processing Tool** | [Paper 2008.01](https://doi.org/10.2312/localchapterevents/italchap/italianchapconf2008/129-136) | [Project](https://www.meshlab.net)<br>[GitHub](https://github.com/cnr-isti-vclab/meshlab) |
|   |   |   | [Back to top ↑](#table-of-contents) |

### 8.2 Vision-Language & Language Models

| Year | Title | Paper | Code |
|:----:|-------|-------|------|
| 2026 | **Nanolize Code with Agents** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.10354) | [Project](https://nvlabs.github.io/nanolize/)<br>[GitHub](https://github.com/NVlabs/nanolize) |
| 2026 | **A Programming Paradigm for Spatiotemporal Composability** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.25512) | [Project](https://www.deepseek.com/harness/)<br>[GitHub](https://github.com/deepseek-ai/deepseek-harness) |
| 2025 | **Qwen3-VL Technical Report** | [arXiv 2025.11](https://www.alphaxiv.org/abs/2511.21631) | [GitHub](https://github.com/QwenLM/Qwen3-VL) |
| 2025 | **VLM-R1: A Stable and Generalizable R1-style Large Vision-Language Model** | [arXiv 2025.04](https://www.alphaxiv.org/abs/2504.07615) | [GitHub](https://github.com/om-ai-lab/VLM-R1) |
| 2025 | **Eagle 2.5: Boosting Long-Context Post-Training for Frontier Vision-Language Models** | [arXiv 2025.04](https://www.alphaxiv.org/abs/2504.15271) | [Project](https://nvlabs.github.io/Eagle/)<br>[GitHub](https://github.com/NVlabs/Eagle) |
| 2025 | **Eagle 2: Building Post-Training Data Strategies from Scratch for Frontier Vision-Language Models** | [arXiv 2025.01](https://www.alphaxiv.org/abs/2501.14818) | [GitHub](https://github.com/NVlabs/Eagle) |
| 2024 | **NVILA: Efficient Frontier Visual Language Models** | [arXiv 2024.12](https://www.alphaxiv.org/abs/2412.04468) | [GitHub](https://github.com/NVlabs/VILA) |
| 2024 | **DINOv2 Meets Text: A Unified Framework for Image- and Pixel-Level Vision-Language Alignment** | [arXiv 2024.12](https://www.alphaxiv.org/abs/2412.16334) | [GitHub](https://github.com/facebookresearch/dinov2) |
| 2024 | **HybridFlow: A Flexible and Efficient RLHF Framework** | [arXiv 2024.09](https://www.alphaxiv.org/abs/2409.19256) | [GitHub](https://github.com/verl-project/verl) |
| 2024 | **LongVILA: Scaling Long-Context Visual Language Models for Long Videos** | [arXiv 2024.08](https://www.alphaxiv.org/abs/2408.10188) | [GitHub](https://github.com/NVlabs/VILA) |
| 2024 | **Theia: Distilling Diverse Vision Foundation Models for Robot Learning** | [arXiv 2024.07](https://www.alphaxiv.org/abs/2407.20179) | [Project](https://theia.theaiinstitute.com/)<br>[GitHub](https://github.com/rai-opensource/theia) |
| 2024 | **OpenRLHF: An Easy-to-use, Scalable and High-performance RLHF Framework** | [arXiv 2024.05](https://www.alphaxiv.org/abs/2405.11143) | [GitHub](https://github.com/OpenRLHF/OpenRLHF) |
| 2023 | **VILA: On Pre-training for Visual Language Models** | [arXiv 2023.12](https://www.alphaxiv.org/abs/2312.07533) | [GitHub](https://github.com/NVlabs/VILA) |
| 2023 | **Qwen-VL: A Versatile Vision-Language Model for Understanding, Localization, Text Reading, and Beyond** | [arXiv 2023.08](https://www.alphaxiv.org/abs/2308.12966) | [GitHub](https://github.com/QwenLM/Qwen-VL) |
| 2023 | **OpenFlamingo: An Open-Source Framework for Training Large Autoregressive Vision-Language Models** | [arXiv 2023.08](https://www.alphaxiv.org/abs/2308.01390) | [GitHub](https://github.com/mlfoundations/open_flamingo) |
| 2023 | **InstructBLIP: Towards General-purpose Vision-Language Models with Instruction Tuning** | [arXiv 2023.05](https://www.alphaxiv.org/abs/2305.06500) | [GitHub](https://github.com/salesforce/LAVIS) |
| 2022 | **Reproducible scaling laws for contrastive language-image learning** | [arXiv 2022.12](https://www.alphaxiv.org/abs/2212.07143) | [GitHub](https://github.com/mlfoundations/open_clip) |
| 2022 | **LAVIS: A Library for Language-Vision Intelligence** | [arXiv 2022.09](https://www.alphaxiv.org/abs/2209.09019) | [GitHub](https://github.com/salesforce/LAVIS) |
| 2021 | **Learning Transferable Visual Models From Natural Language Supervision** | [arXiv 2021.03](https://www.alphaxiv.org/abs/2103.00020) | [GitHub](https://github.com/openai/CLIP) |
| 2020 | **Transformers: State-of-the-Art Natural Language Processing** | [Paper 2020.01](https://doi.org/10.18653/v1/2020.emnlp-demos.6) | [GitHub](https://github.com/huggingface/transformers) |
|   |   |   | [Back to top ↑](#table-of-contents) |

### 8.3 Generative Models

| Year | Title | Paper | Code |
|:----:|-------|-------|------|
| 2026 | **Scaling Mixture-of-Experts Video Pretraining for Embodied Intelligence** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.07675) | [Project](https://technology.robbyant.com/lingbot-video)<br>[GitHub](https://github.com/Robbyant/lingbot-video) |
| 2026 | **A Lightweight Library for Energy-Based Joint-Embedding Predictive Architectures** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.03604) | [GitHub](https://github.com/facebookresearch/eb_jepa) |
| 2025 | **Back to Basics: Let Denoising Generative Models Denoise** | [arXiv 2025.11](https://www.alphaxiv.org/abs/2511.13720) | [GitHub](https://github.com/LTH14/JiT) |
| 2025 | **Diffusion Transformers with Representation Autoencoders** | [arXiv 2025.10](https://www.alphaxiv.org/abs/2510.11690) | [Project](https://rae-dit.github.io/)<br>[GitHub](https://github.com/bytetriper/RAE) |
| 2025 | **FLUX.1 Kontext: Flow Matching for In-Context Image Generation and Editing in Latent Space** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.15742) | [GitHub](https://github.com/black-forest-labs/flux) |
| 2025 | **Wan: Open and Advanced Large-Scale Video Generative Models** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.20314) | [GitHub](https://github.com/Wan-Video/Wan2.2) |
| 2025 | **Reconstruction vs. Generation: Taming Optimization Dilemma in Latent Diffusion Models** | [arXiv 2025.01](https://www.alphaxiv.org/abs/2501.01423) | [Project](https://www.cs.toronto.edu/~byang/)<br>[GitHub](https://github.com/hustvl/LightningDiT) |
| 2024 | **Model-Based Diffusion for Trajectory Optimization** | [arXiv 2024.07](https://www.alphaxiv.org/abs/2407.01573) | [Project](https://lecar-lab.github.io/mbd/)<br>[GitHub](https://github.com/LeCAR-Lab/model-based-diffusion) |
| 2023 | **Simulation-free Schrödinger bridges via score and flow matching** | [arXiv 2023.07](https://www.alphaxiv.org/abs/2307.03672) | [GitHub](https://github.com/atong01/conditional-flow-matching) |
| 2023 | **SDXL: Improving Latent Diffusion Models for High-Resolution Image Synthesis** | [arXiv 2023.07](https://www.alphaxiv.org/abs/2307.01952) | [GitHub](https://github.com/Stability-AI/generative-models) |
| 2023 | **Improving and generalizing flow-based generative models with minibatch optimal transport** | [arXiv 2023.02](https://www.alphaxiv.org/abs/2302.00482) | [GitHub](https://github.com/atong01/conditional-flow-matching) |
| 2022 | **Scalable Diffusion Models with Transformers** | [arXiv 2022.12](https://www.alphaxiv.org/abs/2212.09748) | [Project](https://www.wpeebles.com/DiT)<br>[GitHub](https://github.com/facebookresearch/DiT) |
| 2022 | **Flow Straight and Fast: Learning to Generate and Transfer Data with Rectified Flow** | [arXiv 2022.09](https://www.alphaxiv.org/abs/2209.03003) | [GitHub](https://github.com/gnobitab/RectifiedFlow) |
| 2021 | **High-Resolution Image Synthesis with Latent Diffusion Models** | [arXiv 2021.12](https://www.alphaxiv.org/abs/2112.10752) | [Project](https://ommer-lab.com/research/latent-diffusion-models/)<br>[GitHub](https://github.com/CompVis/latent-diffusion)<br>[GitHub](https://github.com/CompVis/stable-diffusion) |
| 2021 | **Diffusion Models Beat GANs on Image Synthesis** | [arXiv 2021.05](https://www.alphaxiv.org/abs/2105.05233) | [GitHub](https://github.com/openai/guided-diffusion) |
| 2020 | **Denoising Diffusion Probabilistic Models** | [arXiv 2020.06](https://www.alphaxiv.org/abs/2006.11239) | [Project](https://hojonathanho.github.io/diffusion/)<br>[GitHub](https://github.com/hojonathanho/diffusion) |
| 2017 | **Unpaired Image-to-Image Translation using Cycle-Consistent Adversarial Networks** | [arXiv 2017.03](https://www.alphaxiv.org/abs/1703.10593) | [Project](https://junyanz.github.io/CycleGAN/)<br>[GitHub](https://github.com/junyanz/pytorch-CycleGAN-and-pix2pix) |
|   |   |   | [Back to top ↑](#table-of-contents) |

### 8.4 Autonomous Driving

| Year | Title | Paper | Code |
|:----:|-------|-------|------|
| 2026 | **RAD-2: Scaling Reinforcement Learning in a Generator-Discriminator Framework** | [arXiv 2026.04](https://www.alphaxiv.org/abs/2604.15308) | [Project](https://hgao-cv.github.io/RAD-2/)<br>[GitHub](https://github.com/hustvl/RAD) |
| 2026 | **SparseDriveV2: Scoring is All You Need for End-to-End Autonomous Driving** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.29163) | [GitHub](https://github.com/swc-17/SparseDrive) |
| 2026 | **SparseOccVLA: Bridging Occupancy and Vision-Language Models via Sparse Queries for Unified 4D Scene Understanding and Planning** | [arXiv 2026.01](https://www.alphaxiv.org/abs/2601.06474) | [Project](https://msundyy.github.io/SparseOccVLA/)<br>[GitHub](https://github.com/MSunDYY/SparseOccVLA) |
| 2025 | **WAM-Diff: A Masked Diffusion VLA Framework with MoE and Online Reinforcement Learning for Autonomous Driving** | [arXiv 2025.12](https://www.alphaxiv.org/abs/2512.11872) | [GitHub](https://github.com/fudan-generative-vision/WAM-Diff) |
| 2025 | **LEAD: Minimizing Learner-Expert Asymmetry in End-to-End Driving** | [arXiv 2025.12](https://www.alphaxiv.org/abs/2512.20563) | [Project](https://ln2697.github.io/lead/)<br>[GitHub](https://github.com/kesai-labs/lead) |
| 2025 | **SimScale: Learning to Drive via Real-World Simulation at Scale** | [arXiv 2025.11](https://www.alphaxiv.org/abs/2511.23369) | [Project](https://opendrivelab.com/SimScale/)<br>[GitHub](https://github.com/OpenDriveLab/SimScale) |
| 2025 | **PlanT 2.0: Exposing Biases and Structural Flaws in Closed-Loop Driving** | [arXiv 2025.11](https://www.alphaxiv.org/abs/2511.07292) | [GitHub](https://github.com/autonomousvision/plant) |
| 2025 | **Flow Matching-Based Autonomous Driving Planning with Advanced Interactive Behavior Modeling** | [arXiv 2025.10](https://www.alphaxiv.org/abs/2510.11083) | [GitHub](https://github.com/DiffusionAD/Flow-Planner) |
| 2025 | **DriveVLA-W0: World Models Amplify Data Scaling Law in Autonomous Driving** | [arXiv 2025.10](https://www.alphaxiv.org/abs/2510.12796) | [GitHub](https://github.com/BraveGroup/DriveVLA-W0) |
| 2025 | **DIVER: Reinforced Diffusion Breaks Imitation Bottlenecks in End-to-End Autonomous Driving** | [arXiv 2025.07](https://www.alphaxiv.org/abs/2507.04049) | [GitHub](https://github.com/adept-thu/DIVER) |
| 2025 | **ReSim: Reliable World Simulation for Autonomous Driving** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.09981) | [Project](https://opendrivelab.com/ReSim)<br>[GitHub](https://github.com/OpenDriveLab/ReSim) |
| 2025 | **ReCogDrive: A Reinforced Cognitive Framework for End-to-End Autonomous Driving** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.08052) | [GitHub](https://github.com/xiaomi-research/recogdrive) |
| 2025 | **Generalized Trajectory Scoring for End-to-end Multimodal Planning** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.06664) | [GitHub](https://github.com/NVlabs/GTRS) |
| 2025 | **Epona: Autoregressive Diffusion World Model for Autonomous Driving** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.24113) | [Project](https://kevin-thu.github.io/Epona/)<br>[GitHub](https://github.com/Kevin-thu/Epona) |
| 2025 | **Cosmos-Drive-Dreams: Scalable Synthetic Driving Data Generation with World Foundation Models** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.09042) | [Project](https://research.nvidia.com/labs/toronto-ai/cosmos_drive_dreams/)<br>[GitHub](https://github.com/nv-tlabs/Cosmos-Drive-Dreams) |
| 2025 | **FutureSightDrive: Thinking Visually with Spatio-Temporal CoT for Autonomous Driving** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.17685) | [Project](https://miv-xjtu.github.io/FSDrive.github.io/)<br>[GitHub](https://github.com/MIV-XJTU/FSDrive) |
| 2025 | **DriveMoE: Mixture-of-Experts for Vision-Language-Action Model in End-to-End Autonomous Driving** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.16278) | [Project](https://thinklab-sjtu.github.io/DriveMoE/)<br>[GitHub](https://github.com/Thinklab-SJTU/DriveMoE) |
| 2025 | **Enhancing Autonomous Driving Systems with On-Board Deployed Large Language Models** | [arXiv 2025.04](https://www.alphaxiv.org/abs/2504.11514) | [GitHub](https://github.com/ForzaETH/LLMxRobot) |
| 2025 | **CaRL: Learning Scalable Planning Policies with Simple Rewards** | [arXiv 2025.04](https://www.alphaxiv.org/abs/2504.17838) | [GitHub](https://github.com/autonomousvision/CaRL) |
| 2025 | **ORION: A Holistic End-to-End Autonomous Driving Framework by Vision-Language Instructed Action Generation** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.19755) | [Project](https://xiaomi-mlab.github.io/Orion/)<br>[GitHub](https://github.com/xiaomi-mlab/Orion) |
| 2025 | **DriveTransformer: Unified Transformer for Scalable End-to-End Autonomous Driving** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.07656) | [GitHub](https://github.com/Thinklab-SJTU/DriveTransformer) |
| 2025 | **RAD: Training an End-to-End Driving Policy via Large-Scale 3DGS-based Reinforcement Learning** | [arXiv 2025.02](https://www.alphaxiv.org/abs/2502.13144) | [GitHub](https://github.com/hustvl/RAD) |
| 2025 | **Diffusion-Based Planning for Autonomous Driving with Flexible Guidance** | [arXiv 2025.01](https://www.alphaxiv.org/abs/2501.15564) | [Project](https://zhengyinan-air.github.io/Diffusion-Planner/)<br>[GitHub](https://github.com/ZhengYinan-AIR/Diffusion-Planner) |
| 2024 | **OpenEMMA: Open-Source Multimodal Model for End-to-End Autonomous Driving** | [arXiv 2024.12](https://www.alphaxiv.org/abs/2412.15208) | [GitHub](https://github.com/taco-group/OpenEMMA) |
| 2024 | **DrivingWorld: Constructing World Model for Autonomous Driving via Video GPT** | [arXiv 2024.12](https://www.alphaxiv.org/abs/2412.19505) | [Project](https://huxiaotaostasy.github.io/DrivingWorld/index.html)<br>[GitHub](https://github.com/YvanYin/DrivingWorld) |
| 2024 | **Doe-1: Closed-Loop Autonomous Driving with Large World Model** | [arXiv 2024.12](https://www.alphaxiv.org/abs/2412.09627) | [Project](https://wzzheng.net/Doe/)<br>[GitHub](https://github.com/wzzheng/Doe) |
| 2024 | **DiffusionDrive: Truncated Diffusion Model for End-to-End Autonomous Driving** | [arXiv 2024.11](https://www.alphaxiv.org/abs/2411.15139) | [GitHub](https://github.com/hustvl/DiffusionDrive) |
| 2024 | **Senna: Bridging Large Vision-Language Models and End-to-End Autonomous Driving** | [arXiv 2024.10](https://www.alphaxiv.org/abs/2410.22313) | [GitHub](https://github.com/hustvl/Senna) |
| 2024 | **Generalizing Motion Planners with Mixture of Experts for Autonomous Driving** | [arXiv 2024.10](https://www.alphaxiv.org/abs/2410.15774) | [GitHub](https://github.com/Tsinghua-MARS-Lab/StateTransformer) |
| 2024 | **AnyCar to Anywhere: Learning Universal Dynamics Model for Agile and Adaptive Mobility** | [arXiv 2024.09](https://www.alphaxiv.org/abs/2409.15783) | [Project](https://lecar-lab.github.io/anycar/)<br>[GitHub](https://github.com/LeCAR-Lab/anycar) |
| 2024 | **ParkingE2E: Camera-based End-to-end Parking Network, from Images to Planning** | [arXiv 2024.08](https://www.alphaxiv.org/abs/2408.02061) | [GitHub](https://github.com/qintonguav/ParkingE2E) |
| 2024 | **BEVPlace++: Fast, Robust, and Lightweight LiDAR Global Localization for Unmanned Ground Vehicles** | [arXiv 2024.08](https://www.alphaxiv.org/abs/2408.01841) | [GitHub](https://github.com/zjuluolun/BEVPlace2) |
| 2024 | **NAVSIM: Data-Driven Non-Reactive Autonomous Vehicle Simulation and Benchmarking** | [arXiv 2024.06](https://www.alphaxiv.org/abs/2406.15349) | [GitHub](https://github.com/autonomousvision/navsim) |
| 2024 | **Enhancing End-to-End Autonomous Driving with Latent World Model** | [arXiv 2024.06](https://www.alphaxiv.org/abs/2406.08481) | [GitHub](https://github.com/BraveGroup/LAW) |
| 2024 | **E2E Parking: Autonomous Parking by the End-to-end Neural Network on the CARLA Simulator** | [Paper 2024.06](https://doi.org/10.1109/iv55156.2024.10588551) | [GitHub](https://github.com/qintonguav/e2e-parking-carla) |
| 2024 | **Vista: A Generalizable Driving World Model with High Fidelity and Versatile Controllability** | [arXiv 2024.05](https://www.alphaxiv.org/abs/2405.17398) | [Project](https://opendrivelab.com/Vista/)<br>[GitHub](https://github.com/OpenDriveLab/Vista) |
| 2024 | **SparseDrive: End-to-End Autonomous Driving via Sparse Scene Representation** | [arXiv 2024.05](https://www.alphaxiv.org/abs/2405.19620) | [GitHub](https://github.com/swc-17/SparseDrive) |
| 2024 | **OmniDrive: A Holistic Vision-Language Dataset for Autonomous Driving with Counterfactual Reasoning** | [arXiv 2024.05](https://www.alphaxiv.org/abs/2405.01533) | [GitHub](https://github.com/NVlabs/OmniDrive) |
| 2024 | **OccSora: 4D Occupancy Generation Models as World Simulators for Autonomous Driving** | [arXiv 2024.05](https://www.alphaxiv.org/abs/2405.20337) | [Project](https://wzzheng.net/OccSora/)<br>[GitHub](https://github.com/wzzheng/OccSora) |
| 2024 | **CarDreamer: Open-Source Learning Platform for World Model based Autonomous Driving** | [arXiv 2024.05](https://www.alphaxiv.org/abs/2405.09111) | [Project](https://ucd-dare.github.io/cardreamer.github.io/)<br>[GitHub](https://github.com/ucd-dare/CarDreamer) |
| 2024 | **SLEDGE: Synthesizing Driving Environments with Generative Models and Rule-Based Traffic** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.17933) | [GitHub](https://github.com/autonomousvision/sledge) |
| 2024 | **DTG : Diffusion-based Trajectory Generation for Mapless Global Navigation** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.09900) | [GitHub](https://github.com/jingGM/DTG) |
| 2024 | **VADv2: End-to-End Vectorized Autonomous Driving via Probabilistic Planning** | [arXiv 2024.02](https://www.alphaxiv.org/abs/2402.13243) | [Project](https://hgao-cv.github.io/VADv2/)<br>[GitHub](https://github.com/priest-yang/VADv2)<br>[GitHub](https://github.com/hustvl/VAD) |
| 2023 | **Sparse4D v3: Advancing End-to-End 3D Detection and Tracking** | [arXiv 2023.11](https://www.alphaxiv.org/abs/2311.11722) | [GitHub](https://github.com/HorizonRobotics/Sparse4D) |
| 2023 | **OccWorld: Learning a 3D Occupancy World Model for Autonomous Driving** | [arXiv 2023.11](https://www.alphaxiv.org/abs/2311.16038) | [Project](https://wzzheng.net/OccWorld/)<br>[GitHub](https://github.com/wzzheng/OccWorld) |
| 2023 | **Driving into the Future: Multiview Visual Forecasting and Planning with World Model for Autonomous Driving** | [arXiv 2023.11](https://www.alphaxiv.org/abs/2311.17918) | [GitHub](https://github.com/BraveGroup/Drive-WM) |
| 2023 | **A Language Agent for Autonomous Driving** | [arXiv 2023.11](https://www.alphaxiv.org/abs/2311.10813) | [Project](https://psi-lab.ai/Agent-Driver/)<br>[GitHub](https://github.com/physical-superintelligence-lab/Agent-Driver) |
| 2023 | **Waymax: An Accelerated, Data-Driven Simulator for Large-Scale Autonomous Driving Research** | [arXiv 2023.10](https://www.alphaxiv.org/abs/2310.08710) | [GitHub](https://github.com/waymo-research/waymax) |
| 2023 | **MagicDrive: Street View Generation with Diverse 3D Geometry Control** | [arXiv 2023.10](https://www.alphaxiv.org/abs/2310.02601) | [Project](https://gaoruiyuan.com/magicdrive/)<br>[GitHub](https://github.com/cure-lab/MagicDrive) |
| 2023 | **Rethinking Imitation-based Planner for Autonomous Driving** | [arXiv 2023.09](https://www.alphaxiv.org/abs/2309.10443) | [Project](https://jchengai.github.io/planTF/)<br>[GitHub](https://github.com/jchengai/planTF) |
| 2023 | **StreamMapNet: Streaming Mapping Network for Vectorized Online HD Map Construction** | [arXiv 2023.08](https://www.alphaxiv.org/abs/2308.12570) | [GitHub](https://github.com/yuantianyuan01/StreamMapNet) |
| 2023 | **Parting with Misconceptions about Learning-based Vehicle Motion Planning** | [arXiv 2023.06](https://www.alphaxiv.org/abs/2306.07962) | [GitHub](https://github.com/autonomousvision/tuplan_garage) |
| 2023 | **Sparse4D v2: Recurrent Temporal Fusion with Sparse Model** | [arXiv 2023.05](https://www.alphaxiv.org/abs/2305.14018) | [GitHub](https://github.com/HorizonRobotics/Sparse4D) |
| 2023 | **VAD: Vectorized Scene Representation for Efficient Autonomous Driving** | [arXiv 2023.03](https://www.alphaxiv.org/abs/2303.12077) | [GitHub](https://github.com/hustvl/VAD) |
| 2023 | **GameFormer: Game-theoretic Modeling and Learning of Transformer-based Interactive Prediction and Planning for Autonomous Driving** | [arXiv 2023.03](https://www.alphaxiv.org/abs/2303.05760) | [GitHub](https://github.com/MCZhi/GameFormer-Planner) |
| 2022 | **Sparse4D: Multi-view 3D Object Detection with Sparse Spatial-Temporal Fusion** | [arXiv 2022.11](https://www.alphaxiv.org/abs/2211.10581) | [GitHub](https://github.com/HorizonRobotics/Sparse4D) |
| 2022 | **PlanT: Explainable Planning Transformers via Object-Level Representations** | [arXiv 2022.10](https://www.alphaxiv.org/abs/2210.14222) | [Project](https://www.katrinrenz.de/plant/)<br>[GitHub](https://github.com/autonomousvision/plant) |
| 2022 | **Accelerating Reinforcement Learning for Autonomous Driving using Task-Agnostic and Ego-Centric Motion Skills** | [arXiv 2022.09](https://www.alphaxiv.org/abs/2209.12072) | [GitHub](https://github.com/Letian-Wang/asaprl) |
| 2022 | **ViP3D: End-to-end Visual Trajectory Prediction via 3D Agent Queries** | [arXiv 2022.08](https://www.alphaxiv.org/abs/2208.01582) | [Project](https://tsinghua-mars-lab.github.io/ViP3D/)<br>[GitHub](https://github.com/Tsinghua-MARS-Lab/ViP3D) |
| 2022 | **An Efficient Spatial-Temporal Trajectory Planner for Autonomous Vehicles in Unstructured Environments** | [arXiv 2022.08](https://www.alphaxiv.org/abs/2208.13160) | [GitHub](https://github.com/ZJU-FAST-Lab/Dftpav) |
| 2022 | **ST-P3: End-to-end Vision-based Autonomous Driving via Spatial-Temporal Feature Learning** | [arXiv 2022.07](https://www.alphaxiv.org/abs/2207.07601) | [GitHub](https://github.com/OpenDriveLab/ST-P3) |
| 2022 | **MMFN: Multi-Modal-Fusion-Net for End-to-End Driving** | [arXiv 2022.07](https://www.alphaxiv.org/abs/2207.00186) | [GitHub](https://github.com/Kin-Zhang/mmfn) |
| 2022 | **Trajectory-guided Control Prediction for End-to-end Autonomous Driving: A Simple yet Strong Baseline** | [arXiv 2022.06](https://www.alphaxiv.org/abs/2206.08129) | [GitHub](https://github.com/OpenDriveLab/TCP) |
| 2022 | **TransFuser: Imitation with Transformer-Based Sensor Fusion for Autonomous Driving** | [arXiv 2022.05](https://www.alphaxiv.org/abs/2205.15997) | [GitHub](https://github.com/autonomousvision/transfuser) |
| 2022 | **DAIR-V2X: A Large-Scale Dataset for Vehicle-Infrastructure Cooperative 3D Object Detection** | [arXiv 2022.04](https://www.alphaxiv.org/abs/2204.05575) | [GitHub](https://github.com/AIR-THU/DAIR-V2X) |
| 2022 | **Learning from All Vehicles** | [arXiv 2022.03](https://www.alphaxiv.org/abs/2203.11934) | [Project](https://dotchen.github.io/LAV/)<br>[GitHub](https://github.com/dotchen/LAV) |
| 2021 | **MetaDrive: Composing Diverse Driving Scenarios for Generalizable Reinforcement Learning** | [arXiv 2021.09](https://www.alphaxiv.org/abs/2109.12674) | [Project](https://metadriverse.github.io/metadrive/)<br>[GitHub](https://github.com/metadriverse/metadrive) |
| 2021 | **End-to-End Urban Driving by Imitating a Reinforcement Learning Coach** | [arXiv 2021.08](https://www.alphaxiv.org/abs/2108.08265) | [GitHub](https://github.com/zhejz/carla-roach) |
| 2021 | **Learning to drive from a world on rails** | [arXiv 2021.05](https://www.alphaxiv.org/abs/2105.00636) | [Project](https://dotchen.github.io/world_on_rails/)<br>[GitHub](https://github.com/dotchen/WorldOnRails) |
| 2021 | **Latent Imagination Facilitates Zero-Shot Transfer in Autonomous Racing** | [arXiv 2021.03](https://www.alphaxiv.org/abs/2103.04909) | [GitHub](https://github.com/CPS-TUWien/racing_dreamer) |
| 2020 | **BayesRace: Learning to race autonomously using prior experience** | [arXiv 2020.05](https://www.alphaxiv.org/abs/2005.04755) | [GitHub](https://github.com/jainachin/bayesrace) |
| 2019 | **Learning by Cheating** | [arXiv 2019.12](https://www.alphaxiv.org/abs/1912.12294) | [GitHub](https://github.com/dotchen/LearningByCheating) |
| 2019 | **SUMMIT: A Simulator for Urban Driving in Massive Mixed Traffic** | [arXiv 2019.11](https://www.alphaxiv.org/abs/1911.04074) | [Project](https://adacompnus.github.io/summit-docs/getting_started/setting_up/)<br>[GitHub](https://github.com/AdaCompNUS/summit) |
| 2019 | **MuSHR: A Low-Cost, Open-Source Robotic Racecar for Education and Research** | [arXiv 2019.08](https://www.alphaxiv.org/abs/1908.08031) | [Project](https://mushr.io)<br>[GitHub](https://github.com/prl-mushr/mushr) |
| 2018 | **Learning to Drive in a Day** | [arXiv 2018.07](https://www.alphaxiv.org/abs/1807.00412) | [GitHub](https://github.com/r7vme/learning-to-drive-in-a-day) |
| 2017 | **CARLA: An Open Urban Driving Simulator** | [arXiv 2017.11](https://www.alphaxiv.org/abs/1711.03938) | [GitHub](https://github.com/carla-simulator/carla) |
| 2017 | **End-to-end Driving via Conditional Imitation Learning** | [arXiv 2017.10](https://www.alphaxiv.org/abs/1710.02410) | [GitHub](https://github.com/carla-simulator/imitation-learning) |
|   |   |   | [Back to top ↑](#table-of-contents) |

### 8.5 Aerial Robotics

| Year | Title | Paper | Code |
|:----:|-------|-------|------|
| 2026 | **aerial-autonomy-stack -- a Faster-than-real-time, Autopilot-agnostic, ROS2 Framework to Simulate and Deploy Perception-based Drones** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.07264) | [GitHub](https://github.com/JacopoPan/aerial-autonomy-stack) |
| 2025 | **Flow-Aided Flight Through Dynamic Clutters From Point To Motion** | [arXiv 2025.11](https://www.alphaxiv.org/abs/2511.16372) | [GitHub](https://github.com/arclab-hku/P2M) |
| 2025 | **RAPTOR: A foundation policy for quadrotor control** | [arXiv 2025.09](https://www.alphaxiv.org/abs/2509.11481) | [Project](https://raptor.rl.tools)<br>[GitHub](https://github.com/rl-tools/raptor) |
| 2025 | **DiffAero: A GPU-Accelerated Differentiable Simulation Framework for Efficient Quadrotor Policy Learning** | [arXiv 2025.09](https://www.alphaxiv.org/abs/2509.10247) | [GitHub](https://github.com/flyingbitac/diffaero) |
| 2025 | **Learning on the Fly: Rapid Policy Adaptation via Differentiable Simulation** | [arXiv 2025.08](https://www.alphaxiv.org/abs/2508.21065) | [GitHub](https://github.com/uzh-rpg/learning_on_the_fly) |
| 2025 | **GRaD-Nav++: Vision-Language Model Enabled Visual Drone Navigation with Gaussian Radiance Fields and Differentiable Dynamics** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.14009) | [Project](https://qianzhong-chen.github.io/gradnavpp.github.io/)<br>[GitHub](https://github.com/Qianzhong-Chen/grad_nav) |
| 2025 | **YOPOv2-Tracker: An End-to-End Agile Tracking and Navigation Framework from Perception to Action** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.06923) | [GitHub](https://github.com/TJU-Aerial-Robotics/YOPO) |
| 2025 | **GRaD-Nav: Efficiently Learning Visual Drone Navigation with Gaussian Radiance Fields and Differentiable Dynamics** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.03984) | [Project](https://qianzhong-chen.github.io/gradnav.github.io/)<br>[GitHub](https://github.com/Qianzhong-Chen/grad_nav) |
| 2025 | **VolleyBots: A Testbed for Multi-Drone Volleyball Game Combining Motion Control and Strategic Play** | [arXiv 2025.02](https://www.alphaxiv.org/abs/2502.01932) | [Project](https://volleybots.github.io)<br>[GitHub](https://github.com/thu-uav/VolleyBots) |
| 2025 | **MAVRL: Learn to Fly in Cluttered Environments With Varying Speed** | [Paper 2025](https://ieeexplore.ieee.org/document/10816139) | [GitHub](https://github.com/tudelft/mavrl) |
| 2024 | **What Matters in Learning A Zero-Shot Sim-to-Real RL Policy for Quadrotor Control? A Comprehensive Study** | [arXiv 2024.12](https://www.alphaxiv.org/abs/2412.11764) | [GitHub](https://github.com/thu-uav/SimpleFlight) |
| 2024 | **Learning Quadrotor Control From Visual Features Using Differentiable Simulation** | [arXiv 2024.10](https://www.alphaxiv.org/abs/2410.15979) | [GitHub](https://github.com/uzh-rpg/rpg_flightning) |
| 2024 | **Online Planning for Multi-UAV Pursuit-Evasion in Unknown Environments Using Deep Reinforcement Learning** | [arXiv 2024.09](https://www.alphaxiv.org/abs/2409.15866) | [GitHub](https://github.com/thu-uav/Multi-UAV-pursuit-evasion) |
| 2024 | **NavRL: Learning Safe Flight in Dynamic Environments** | [arXiv 2024.09](https://www.alphaxiv.org/abs/2409.15634) | [GitHub](https://github.com/Zhefan-Xu/NavRL) |
| 2024 | **Intent Prediction-Driven Model Predictive Control for UAV Planning and Navigation in Dynamic Environments** | [arXiv 2024.09](https://www.alphaxiv.org/abs/2409.15633) | [GitHub](https://github.com/Zhefan-Xu/Intent-MPC) |
| 2024 | **A Learning-based Quadcopter Controller with Extreme Adaptation** | [arXiv 2024.09](https://www.alphaxiv.org/abs/2409.12949) | [GitHub](https://github.com/muellerlab/xadapt_ctrl) |
| 2024 | **Back to Newton's Laws: Learning Vision-based Agile Flight via Differentiable Physics** | [arXiv 2024.07](https://www.alphaxiv.org/abs/2407.10648) | [GitHub](https://github.com/HenryHuYu/DiffPhysDrone) |
| 2024 | **Safe Low-Altitude Navigation in Steep Terrain With Fixed-Wing Aerial Vehicles** | [arXiv 2024.01](https://www.alphaxiv.org/abs/2401.04831) | [GitHub](https://github.com/ethz-asl/terrain-navigation2) |
| 2024 | **Pegasus Simulator: An Isaac Sim Framework for Multiple Aerial Vehicles Simulation** | [Paper 2024](https://doi.org/10.1109/ICUAS60882.2024.10556959) | [GitHub](https://github.com/PegasusSimulator/PegasusSimulator) |
| 2023 | **FAPP: Fast and Adaptive Perception and Planning for UAVs in Dynamic Cluttered Environments** | [arXiv 2023.12](https://www.alphaxiv.org/abs/2312.08743) | [GitHub](https://github.com/arclab-hku/FAPP) |
| 2023 | **MonoNav: MAV Navigation via Monocular Depth Estimation and Reconstruction** | [arXiv 2023.11](https://www.alphaxiv.org/abs/2311.14100) | [Project](https://natesimon.github.io/mononav/)<br>[GitHub](https://github.com/natesimon/MonoNav) |
| 2023 | **Learning to Fly in Seconds** | [arXiv 2023.11](https://www.alphaxiv.org/abs/2311.13081) | [GitHub](https://github.com/arplaboratory/learning-to-fly) |
| 2023 | **OmniDrones: An Efficient and Flexible Platform for Reinforcement Learning in Drone Control** | [arXiv 2023.09](https://www.alphaxiv.org/abs/2309.12825) | [GitHub](https://github.com/btx0424/OmniDrones) |
| 2023 | **QuadSwarm: A Modular Multi-Quadrotor Simulator for Deep Reinforcement Learning with Direct Thrust Control** | [arXiv 2023.06](https://www.alphaxiv.org/abs/2306.09537) | [GitHub](https://github.com/Zhehui-Huang/quad-swarm-rl) |
| 2023 | **Aerial Gym -- Isaac Gym Simulator for Aerial Robots** | [arXiv 2023.05](https://www.alphaxiv.org/abs/2305.16510) | [GitHub](https://github.com/ntnu-arl/aerial_gym_simulator) |
| 2022 | **Vision-aided UAV navigation and dynamic obstacle avoidance using gradient-based B-spline trajectory optimization** | [arXiv 2022.09](https://www.alphaxiv.org/abs/2209.07003) | [GitHub](https://github.com/Zhefan-Xu/trajectory_planner) |
| 2022 | **RACER: Rapid Collaborative Exploration with a Decentralized Multi-UAV System** | [arXiv 2022.09](https://www.alphaxiv.org/abs/2209.08533) | [GitHub](https://github.com/Robotics-STAR-Lab/RACER) |
| 2021 | **Explainable Deep Reinforcement Learning for UAV autonomous path planning** | [Paper 2021.11](https://doi.org/10.1016/j.ast.2021.107052) | [GitHub](https://github.com/heleidsn/UAV_Navigation_DRL_AirSim) |
| 2021 | **Learning to Fly -- a Gym Environment with PyBullet Physics for Reinforcement Learning of Multi-agent Quadcopter Control** | [arXiv 2021.03](https://www.alphaxiv.org/abs/2103.02142) | [GitHub](https://github.com/learnsyslab/gym-pybullet-drones) |
| 2021 | **Learning High-Speed Flight in the Wild** | [Paper 2021](https://rpg.ifi.uzh.ch/docs/Loquercio21_Science.pdf) | [GitHub](https://github.com/uzh-rpg/agile_autonomy) |
| 2020 | **EGO-Planner: An ESDF-free Gradient-based Local Planner for Quadrotors** | [arXiv 2020.08](https://www.alphaxiv.org/abs/2008.08835) | [GitHub](https://github.com/ZJU-FAST-Lab/ego-planner) |
| 2020 | **RAPTOR: Robust and Perception-aware Trajectory Replanning for Quadrotor Fast Flight** | [arXiv 2020.07](https://www.alphaxiv.org/abs/2007.03465) | [GitHub](https://github.com/HKUST-Aerial-Robotics/Fast-Planner) |
| 2020 | **Deep Drone Acrobatics** | [arXiv 2020.06](https://www.alphaxiv.org/abs/2006.05768) | [GitHub](https://github.com/uzh-rpg/deep_drone_acrobatics) |
| 2020 | **FASTER: Fast and Safe Trajectory Planner for Navigation in Unknown Environments** | [arXiv 2020.01](https://www.alphaxiv.org/abs/2001.04420) | [GitHub](https://github.com/mit-acl/faster) |
| 2019 | **Robust Real-time UAV Replanning Using Guided Gradient-based Optimization and Topological Paths** | [arXiv 2019.12](https://www.alphaxiv.org/abs/1912.12644) | [GitHub](https://github.com/HKUST-Aerial-Robotics/Fast-Planner) |
| 2019 | **Learning Visuomotor Policies for Aerial Navigation Using Cross-Modal Representations** | [arXiv 2019.09](https://www.alphaxiv.org/abs/1909.06993) | [GitHub](https://github.com/microsoft/AirSim-Drone-Racing-VAE-Imitation) |
| 2019 | **FIESTA: Fast Incremental Euclidean Distance Fields for Online Motion Planning of Aerial Robots** | [arXiv 2019.03](https://www.alphaxiv.org/abs/1903.02144) | [GitHub](https://github.com/HKUST-Aerial-Robotics/FIESTA) |
| 2016 | **Voxblox: Incremental 3D Euclidean Signed Distance Fields for On-Board MAV Planning** | [arXiv 2016.11](https://www.alphaxiv.org/abs/1611.03631) | [GitHub](https://github.com/ethz-asl/voxblox) |
|   |   |   | [Back to top ↑](#table-of-contents) |

### 8.6 Dynamics, Planning & Control

| Year | Title | Paper | Code |
|:----:|-------|-------|------|
| 2026 | **CuPIQP: A Batched and Differentiable QP Solver on GPUs for Robot Learning and Control** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.41021) | [Project](https://predict-epfl.github.io/cupiqp/)<br>[GitHub](https://github.com/PREDICT-EPFL/cupiqp) |
| 2026 | **TurboMPC: Fast, Scalable, and Differentiable Model Predictive Control on the GPU** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.24039) | [GitHub](https://github.com/ToyotaResearchInstitute/turbompc) |
| 2026 | **Articraft: An Agentic System for Scalable Articulated 3D Asset Generation** | [arXiv 2026.05](https://www.alphaxiv.org/abs/2605.15187) | [Project](https://articraft3d.github.io/)<br>[GitHub](https://github.com/mattzh72/articraft) |
| 2025 | **Differentiable Model Predictive Control on the GPU** | [arXiv 2025.10](https://www.alphaxiv.org/abs/2510.06179) | [GitHub](https://github.com/ToyotaResearchInstitute/diffmpc) |
| 2025 | **Viser: Imperative, Web-based 3D Visualization in Python** | [arXiv 2025.07](https://www.alphaxiv.org/abs/2507.22885) | [Project](https://viser.studio/main/)<br>[GitHub](https://github.com/viser-project/viser) |
| 2025 | **Judo: A User-Friendly Open-Source Package for Sampling-Based Model Predictive Control** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.17184) | [GitHub](https://github.com/rai-opensource/judo) |
| 2024 | **Extended Friction Models for the Physics Simulation of Servo Actuators** | [arXiv 2024.10](https://www.alphaxiv.org/abs/2410.08650) | [GitHub](https://github.com/Rhoban/bam) |
| 2024 | **MPPI-Generic: A CUDA Library for Stochastic Trajectory Optimization** | [arXiv 2024.09](https://www.alphaxiv.org/abs/2409.07563) | [GitHub](https://github.com/ACDSLab/MPPI-Generic) |
| 2024 | **CusADi: A GPU Parallelization Framework for Symbolic Expressions and Optimal Control** | [arXiv 2024.08](https://www.alphaxiv.org/abs/2408.09662) | [GitHub](https://github.com/se-hwan/cusadi) |
| 2024 | **Code Generation and Conic Constraints for Model-Predictive Control on Microcontrollers with Conic-TinyMPC** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.18149) | [GitHub](https://github.com/TinyMPC/TinyMPC) |
| 2024 | **CoVO-MPC: Theoretical Analysis of Sampling-based MPC and Optimal Covariance Design** | [arXiv 2024.01](https://www.alphaxiv.org/abs/2401.07369) | [Project](https://lecar-lab.github.io/CoVO-MPC/)<br>[GitHub](https://github.com/LeCAR-Lab/CoVO-MPC) |
| 2023 | **TinyMPC: Model-Predictive Control on Resource-Constrained Microcontrollers** | [arXiv 2023.10](https://www.alphaxiv.org/abs/2310.16985) | [Project](https://tinympc.org)<br>[GitHub](https://github.com/TinyMPC/TinyMPC) |
| 2023 | **PyPose v0.6: The Imperative Programming Interface for Robotics** | [arXiv 2023.09](https://www.alphaxiv.org/abs/2309.13035) | [GitHub](https://github.com/pypose/pypose) |
| 2022 | **Predictive Sampling: Real-time Behaviour Synthesis with MuJoCo** | [arXiv 2022.12](https://www.alphaxiv.org/abs/2212.00541) | [GitHub](https://github.com/google-deepmind/mujoco_mpc) |
| 2022 | **PyPose: A Library for Robot Learning with Physics-based Optimization** | [arXiv 2022.09](https://www.alphaxiv.org/abs/2209.15428) | [Project](https://pypose.org)<br>[GitHub](https://github.com/pypose/pypose) |
| 2022 | **Theseus: A Library for Differentiable Nonlinear Optimization** | [arXiv 2022.07](https://www.alphaxiv.org/abs/2207.09442) | [GitHub](https://github.com/facebookresearch/theseus) |
| 2020 | **SysIdentPy: A Python package for System Identification using NARMAX models** | [Paper 2020.10](https://doi.org/10.21105/joss.02384) | [Project](https://sysidentpy.org)<br>[GitHub](https://github.com/wilsonrljr/sysidentpy) |
| 2020 | **dm_control: Software and Tasks for Continuous Control** | [arXiv 2020.06](https://www.alphaxiv.org/abs/2006.12983) | [GitHub](https://github.com/google-deepmind/dm_control) |
| 2019 | **PyRobot: An Open-source Robotics Framework for Research and Benchmarking** | [arXiv 2019.06](https://www.alphaxiv.org/abs/1906.08236) | [Project](https://pyrobot.org)<br>[GitHub](https://github.com/facebookresearch/pyrobot) |
| 2018 | **PythonRobotics: a Python code collection of robotics algorithms** | [arXiv 2018.08](https://www.alphaxiv.org/abs/1808.10703) | [GitHub](https://github.com/AtsushiSakai/PythonRobotics) |
| 2018 | **Neural Ordinary Differential Equations** | [arXiv 2018.06](https://www.alphaxiv.org/abs/1806.07366) | [GitHub](https://github.com/rtqichen/torchdiffeq) |
| 2018 | **The Control Toolbox - An Open-Source C++ Library for Robotics, Optimal and Model Predictive Control** | [arXiv 2018.01](https://www.alphaxiv.org/abs/1801.04290) | [GitHub](https://github.com/ethz-adrl/control-toolbox) |
| 2017 | **OSQP: An Operator Splitting Solver for Quadratic Programs** | [arXiv 2017.11](https://www.alphaxiv.org/abs/1711.08013) | [Project](https://osqp.org/)<br>[GitHub](https://github.com/osqp/osqp) |
| 2017 | **Robotics Library: An Object-Oriented Approach to Robot Applications** | [Paper 2017.09](https://doi.org/10.1109/iros.2017.8202232) | [GitHub](https://github.com/roboticslibrary/rl) |
|   |   |   | [Back to top ↑](#table-of-contents) |

### 8.7 Sim2Real & Domain Randomization

| Year | Title | Paper | GitHub |
|:----:|-------|-------|--------|
| 2026 | **Blind Precise Assembly: Proprioceptive Sim-to-Real Peg-in-Hole for Diverse Parts** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.23849) | [Project](https://younghyopark.me/blind-proprioceptive-assembly/)<br>[GitHub](https://github.com/younghyopark/mjfit) |
| 2026 | **SimForcing: Distilling Simulation Motion Priors into Real-Domain Robot World Models** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.06598) | [Project](https://wang-xiaodong1899.github.io/SimForcing/)<br>[GitHub](https://github.com/Wang-Xiaodong1899/SimForcing) |
| 2026 | **A Mechanistic Analysis of Sim-and-Real Co-Training in Generative Robot Policies** | [arXiv 2026.04](https://www.alphaxiv.org/abs/2604.13645) | [Project](https://science-of-co-training.github.io) |
| 2026 | **Maximum Entropy Behavior Exploration for Sim2Real Zero-Shot Reinforcement Learning** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.25464) | [Project](https://math-286-pro.github.io/FB-MEBE-Web/)<br>[GitHub](https://github.com/MATH-286-Pro/FB-MEBE) |
| 2025 | **Statistical Guarantees for Offline Domain Randomization** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.10133) | — |
| 2024 | **TRANSIC: Sim-to-Real Policy Transfer by Learning from Online Correction** | [arXiv 2024.05](https://www.alphaxiv.org/abs/2405.10315) | [Project](https://transic-robot.github.io/)<br>[GitHub](https://github.com/transic-robot/transic) |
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

### 8.8 Simulators & Robot Dynamics

| Year | Title | Paper | GitHub |
|:----:|-------|-------|--------|
| 2026 | **Metamorphysics: A GPU Physics Engine for Real2Sim2Real Robotics** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.29337) | [GitHub](https://github.com/bulletphysics/metamorphysics) |
| 2026 | **Gym-Anything for Robotics: Scaling physical simulations with digital agents** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.40565) | [Project](https://gym-anything.github.io/robotics/)<br>[GitHub](https://github.com/gym-anything/robotics) |
| 2026 | **UniLab: A Heterogeneous Architecture for Robot RL Beyond GPU-Dominant Paradigms** | [arXiv 2026.05](https://www.alphaxiv.org/abs/2605.30313) | [Project](https://unilabsim.github.io)<br>[GitHub](https://github.com/Motphys/UniLab) |
| 2026 | **GE-Sim 2.0: A Roadmap Towards Comprehensive Closed-loop Video World Simulators for Robotic Manipulation** | [arXiv 2026.05](https://www.alphaxiv.org/abs/2605.27491) | [Project](https://ge-sim-v2.github.io/)<br>[GitHub](https://github.com/AgibotTech/GE-Sim-V2) |
| 2026 | **Interactive World Simulator for Robot Policy Training and Evaluation** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.08546) | [Project](https://www.yixuanwang.me/interactive_world_sim/)<br>[GitHub](https://github.com/WangYixuan12/interactive_world_sim) |
| 2026 | **Contact-Aware Morphology Optimization via Physically Consistent Differentiable Simulation** | [Paper 2026.03](https://doi.org/10.1109/lra.2026.3678125) | [GitHub](https://github.com/gbionics/jaxsim) |
| 2026 | **ComFree-Sim: A Solver-Free and GPU-Native Physics Engine for Scalable Contact-Rich Robotics Simulation and Control** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.12185) | [Project](https://irislab.tech/comfree-sim/)<br>[GitHub](https://github.com/asu-iris/comfree_warp) |
| 2026 | **Genie Sim 3.0 : A High-Fidelity Comprehensive Simulation Platform for Humanoid Robot** | [arXiv 2026.01](https://www.alphaxiv.org/abs/2601.02078) | [GitHub](https://github.com/AgibotTech/genie_sim) |
| 2026 | **mjlab: A Lightweight Framework for GPU-Accelerated Robot Learning** | [arXiv 2026.01](https://www.alphaxiv.org/abs/2601.22074) | [Project](https://mujocolab.github.io/mjlab/nightly/)<br>[GitHub](https://github.com/mujocolab/mjlab) |
| 2025 | **MujocoROS2Control: Seamless MuJoCo Integration with ROS 2 for Robot Simulation and Control** | [Paper 2025.12](https://doi.org/10.21105/joss.09140) | [GitHub](https://github.com/dfki-ric/mujoco_ros2_control) |
| 2025 | **Neural Robot Dynamics** | [arXiv 2025.08](https://www.alphaxiv.org/abs/2508.15755) | [Project](https://neural-robot-dynamics.github.io/)<br>[GitHub](https://github.com/NVlabs/neural-robot-dynamics) |
| 2025 | **DISCOVERSE: Efficient Robot Simulation in Complex High-Fidelity Environments** | [arXiv 2025.07](https://www.alphaxiv.org/abs/2507.21981) | [Project](https://air-discoverse.github.io/)<br>[GitHub](https://github.com/discoverse-dev/DISCOVERSE) |
| 2025 | **Whole-body physics simulation of fruit fly locomotion** | [Paper 2025.04](https://doi.org/10.1038/s41586-025-09029-4) | [GitHub](https://github.com/TuragaLab/flybody) |
| 2025 | **Unreal Robotics Lab: A High-Fidelity Robotics Simulator with Advanced Physics and Rendering** | [arXiv 2025.04](https://www.alphaxiv.org/abs/2504.14135) | [GitHub](https://github.com/URLab-Sim/UnrealRoboticsLab) |
| 2025 | **MuJoCo Playground** | [arXiv 2025.02](https://www.alphaxiv.org/abs/2502.08844) | [Project](https://playground.mujoco.org)<br>[GitHub](https://github.com/google-deepmind/mujoco_playground) |
| 2024 | **Enabling Novel Mission Operations and Interactions with ROSA: The Robot Operating System Agent** | [arXiv 2024.10](https://www.alphaxiv.org/abs/2410.06472) | [GitHub](https://github.com/nasa-jpl/rosa) |
| 2024 | **GRUtopia: Dream General Robots in a City at Scale** | [arXiv 2024.07](https://www.alphaxiv.org/abs/2407.10943) | [GitHub](https://github.com/Sage-PhysicalAI/InternUtopia) |
| 2023 | **RoboHive: A Unified Framework for Robot Learning** | [arXiv 2023.10](https://www.alphaxiv.org/abs/2310.06828) | [GitHub](https://github.com/vikashplus/robohive) |
| 2023 | **FluidLab: A Differentiable Environment for Benchmarking Complex Fluid Manipulation** | [arXiv 2023.03](https://www.alphaxiv.org/abs/2303.02346) | [Project](https://fluidlab2023.github.io/)<br>[GitHub](https://github.com/zhouxian/FluidLab) |
| 2023 | **Orbit: A Unified Simulation Framework for Interactive Robot Learning Environments** | [arXiv 2023.01](https://www.alphaxiv.org/abs/2301.04195) | [Project](https://isaac-orbit.github.io)<br>[GitHub](https://github.com/isaac-sim/IsaacLab) |
| 2022 | **MyoSuite -- A contact-rich simulation suite for musculoskeletal motor control** | [arXiv 2022.05](https://www.alphaxiv.org/abs/2205.13600) | [Project](https://www.myosuite.org)<br>[GitHub](https://github.com/MyoHub/myosuite) |
| 2022 | **Accelerated Policy Learning with Parallel Differentiable Simulation** | [arXiv 2022.04](https://www.alphaxiv.org/abs/2204.07137) | [Project](https://short-horizon-actor-critic.github.io/)<br>[GitHub](https://github.com/NVlabs/DiffRL) |
| 2022 | **Dojo: A Differentiable Physics Engine for Robotics** | [arXiv 2022.03](https://www.alphaxiv.org/abs/2203.00806) | [GitHub](https://github.com/dojo-sim/Dojo.jl) |
| 2021 | **Isaac Gym: High Performance GPU-Based Physics Simulation For Robot Learning** | [arXiv 2021.08](https://www.alphaxiv.org/abs/2108.10470) | [Project](https://developer.nvidia.com/isaac-gym) |
| 2021 | **Brax -- A Differentiable Physics Engine for Large Scale Rigid Body Simulation** | [arXiv 2021.06](https://www.alphaxiv.org/abs/2106.13281) | [GitHub](https://github.com/google/brax) |
| 2021 | **Fast and Feature-Complete Differentiable Physics for Articulated Rigid Bodies with Contact** | [arXiv 2021.03](https://www.alphaxiv.org/abs/2103.16021) | [GitHub](https://github.com/keenon/nimblephysics) |
| 2020 | **NeuralSim: Augmenting Differentiable Simulators with Neural Networks** | [arXiv 2020.11](https://www.alphaxiv.org/abs/2011.04217) | [GitHub](https://github.com/bulletphysics/tiny-differentiable-simulator) |
| 2020 | **Flightmare: A Flexible Quadrotor Simulator** | [arXiv 2020.09](https://www.alphaxiv.org/abs/2009.00563) | [GitHub](https://github.com/uzh-rpg/flightmare) |
| 2018 | **Gibson Env: Real-World Perception for Embodied Agents** | [arXiv 2018.08](https://www.alphaxiv.org/abs/1808.10654) | [GitHub](https://github.com/StanfordVL/GibsonEnv) |
| 2017 | **AI2-THOR: An Interactive 3D Environment for Visual AI** | [arXiv 2017.12](https://www.alphaxiv.org/abs/1712.05474) | [GitHub](https://github.com/allenai/ai2thor) |
| 2017 | **AirSim: High-Fidelity Visual and Physical Simulation for Autonomous Vehicles** | [arXiv 2017.05](https://www.alphaxiv.org/abs/1705.05065) | [Project](https://microsoft.github.io/AirSim/build_windows/)<br>[GitHub](https://github.com/microsoft/AirSim) |
| 2012 | **MuJoCo: A physics engine for model-based control** | [Paper 2012.10](https://doi.org/10.1109/iros.2012.6386109) | [GitHub](https://github.com/google-deepmind/mujoco) |
|   |   |   | [Back to top ↑](#table-of-contents) |
