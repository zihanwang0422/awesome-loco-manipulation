# 2. Dexterous Hand Manipulation

## Table of Contents

- [2.1 Dexterous Hand Hardware](#21-dexterous-hand-hardware)
- [2.2 Dexterous Data Toolkit](#22-dexterous-data-toolkit)
  - [2.2.1 TeleOp](#221-teleop)
  - [2.2.2 Datasets & Benchmarks](#222-datasets--benchmarks)
  - [2.2.3 Egocentric Data Generation & Datasets](#223-egocentric-data-generation--datasets)
- [2.3 Dexterous Grasping](#23-dexterous-grasping)
  - [2.3.1 Planning / Optimization](#231-planning--optimization)
  - [2.3.2 RL](#232-rl)
  - [2.3.3 Imitation Learning / Human Demonstration Learning](#233-imitation--human-demonstration)
  - [2.3.4 Diffusion / Generative](#234-diffusion--generative)
  - [2.3.5 VLA](#235-vla)
  - [2.3.6 World Model](#236-world-model)
- [2.4 In-Hand Manipulation](#24-in-hand-manipulation)
  - [2.4.1 Planning / Optimization](#241-planning--optimization)
  - [2.4.2 RL](#242-rl)
  - [2.4.3 Imitation Learning / Human Demonstration Learning](#243-imitation--human-demonstration)
  - [2.4.4 Diffusion Policy](#244-diffusion--generative)
  - [2.4.5 VLA](#245-vla)
  - [2.4.6 World Model](#246-world-model)
- [2.5 Dexterous Tactile/Deformable Manipulation](#25-dexterous-tactiledeformable-manipulation)
  - [2.5.1 Tactile](#251-tactile)
  - [2.5.2 Deformable](#252-deformable)

## 2.1 Dexterous Hand Hardware

| Year | Title | Paper | GitHub |
|:----------:|-------|-------|-------|
| 2026 | **A two-finger harvesting end-effector with belt-driven active surfaces for in-hand reorientation and continuous transfer of fruit: design analysis and laboratory proof of concept** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.41306) | — |
| 2026 | **Aero Hand Open: A Simulation-Ready Tendon-Driven Hand for Dexterous Manipulation Learning** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.28578) | [GitHub](https://github.com/TetherIA/aero-hand-open) |
| 2026 | **Handroid: Bridging Dexterous Hand and Humanoid** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.16187) | [GitHub](https://github.com/ruoguliii/handroid) |
| 2026 | **BiDexGrasp: Coordinated Bimanual Dexterous Grasps across Object Geometries and Sizes** | [arXiv 2026.04](https://www.alphaxiv.org/abs/2604.06589) | — |
| 2025 | **DexWild: Dexterous Human Interactions for In-the-Wild Robot Policies** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.07813) | [GitHub](https://github.com/dexwild/dexwild) |
| 2025 | **ORCA: An Open-Source, Reliable, Cost-Effective, Anthropomorphic Robotic Hand for Uninterrupted Dexterous Task Learning** | [arXiv 2025.04](https://www.alphaxiv.org/abs/2504.04259) | [GitHub](https://github.com/orcahand/orca_core) |
| 2024 | **MuxHand: A Cable-driven Dexterous Robotic Hand Using Time-division Multiplexing Motors** | [arXiv 2024.09](https://www.alphaxiv.org/abs/2409.12455) | — |
| 2023 | **LEAP Hand: Low-Cost, Efficient, and Anthropomorphic Hand for Robot Learning** | [arXiv 2023.09](https://www.alphaxiv.org/abs/2309.06440) | [GitHub](https://github.com/leap-hand/LEAP_Hand_API) |
|  |  |  | [Back to top ↑](#table-of-contents) |

## 2.2 Dexterous Data Toolkit

### 2.2.1 TeleOp

| Year | Title | Paper | GitHub |
|:----------:|-------|-------|-------|
| 2026 | **TopoRetarget: Interaction-Preserving Retargeting for Dexterous Manipulation** | [arXiv 2026.06](https://www.alphaxiv.org/pdf/2606.16272) | [GitHub](https://github.com/TashanTec/TactiSim) |
| Ongoing | **AnyDexRetarget: High-Precision Hand Pose Retargeting for Multiple Dexterous Hands** | — | [GitHub](https://github.com/qqsq12321/AnyDexRetarget) |
| 2026 | **A Minimalist Retargeting-Guided Reinforcement Learning Recipe for Dexterous Manipulation** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.11874) | — |
| 2026 | **Towards Human-level Dexterous Teleoperation** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.11481) | — |
| 2026 | **AnyDexRT: Calibration-Free Dexterous Hand Retargeting with Few-Shot Human Guidance** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.08341) | — |
| 2026 | **DexTeleop-0: Force-Aware Bimanual Dexterous Teleoperation with Ego-Centric Perception towards Shared Autonomy** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.23431) | — |
| 2026 | **A Bilateral Teleoperation Framework for Dexterous Manipulation** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.15434) | — |
| 2026 | **RealDexUMI: A Wearable Universal Manipulation Interface for Dexterous Robot Learning** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.06033) | — |
| 2026 | **DexTwist: Dexterous Hand Retargeting for Twist Motion via Mixed Reality-based Teleoperation** | [arXiv 2026.05](https://www.alphaxiv.org/abs/2605.12182) | — |
| 2026 | **TeleDex: Accessible Dexterous Teleoperation** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.17065) | — |
| 2026 | **HumDex: Humanoid Dexterous Manipulation Made Easy** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.12260) | [GitHub](https://github.com/physical-superintelligence-lab/HumDex) |
| 2026 | **UniBiDex: A Unified Teleoperation Framework for Robotic Bimanual Dexterous Manipulation** | [arXiv 2026.01](https://www.alphaxiv.org/abs/2601.04629) | — |
| 2025 | 🌟️ **SPIDER: Scalable Physics-Informed Dexterous Retargeting** | [arXiv 2025.11](https://www.alphaxiv.org/abs/2511.09484) | [GitHub](https://github.com/facebookresearch/spider) |
| 2025 | **Dexterous Teleoperation of 20-DoF ByteDexter Hand via Human Motion Retargeting** | [arXiv 2025.07](https://www.alphaxiv.org/abs/2507.03227) | — |
| 2025 | **TypeTele: Releasing Dexterity in Teleoperation by Dexterous Manipulation Types** | [arXiv 2025.07](https://www.alphaxiv.org/abs/2507.01857) | — |
| 2025/2026 | **Analyzing Key Objectives in Human-to-Robot Retargeting for Dexterous Manipulation** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.09384) | [GitHub](https://github.com/Mingrui-Yu/retargeting) |
| 2025 | **GEX: Democratizing Dexterity with Fully-Actuated Dexterous Hand and Exoskeleton Glove** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.04982) | [GitHub](https://github.com/Democratizing-Dexterous/libgex) |
| 2025 | **TeleOpBench: A Simulator-Centric Benchmark for Dual-Arm Dexterous Teleoperation** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.12748) | [GitHub](https://github.com/cyjdlhy/TeleOpBench) |
| 2025 | 🌟️ **DexUMI: Using Human Hand as the Universal Manipulation Interface for Dexterous Manipulation** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.21864) | [GitHub](https://github.com/real-stanford/DexUMI) |
| 2025 | **Geometric Retargeting: A Principled, Ultrafast Neural Hand Retargeting Algorithm** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.07541) | [GitHub](https://github.com/facebookresearch/GeoRT) |
| 2025 | **Exo-ViHa: A Cross-Platform Exoskeleton System with Visual and Haptic Feedback for Efficient Dexterous Skill Learning** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.01543) | — |
| 2025 | **DexTrack: Towards Generalizable Neural Tracking Control for Dexterous Manipulation from Human References** | [arXiv 2025.02](https://www.alphaxiv.org/abs/2502.09614) | [GitHub](https://github.com/Meowuu7/DexTrack) |
| 2025 | 🌟️ **DOGlove: Dexterous Manipulation with a Low-Cost Open-Source Haptic Force Feedback Glove** | [arXiv 2025.02](https://www.alphaxiv.org/abs/2502.07730) | [GitHub](https://github.com/TEA-Lab/DOGlove) |
| 2024 | **TelePreview: A User-Friendly Teleoperation System with Virtual Arm Assistance for Enhanced Effectiveness** | [arXiv 2024.12](https://www.alphaxiv.org/abs/2412.13548) | — |
| 2024 | **Bimanual Dexterity for Complex Tasks** | [arXiv 2024.11](https://www.alphaxiv.org/abs/2411.13677) | [GitHub](https://github.com/leap-hand/Bidex_Manus_Teleop) |
| 2024 | **ACE: A Cross-Platform Visual-Exoskeletons System for Low-Cost Dexterous Teleoperation** | [arXiv 2024.08](https://www.alphaxiv.org/abs/2408.11805) | [GitHub](https://github.com/ACETeleop/ACETeleop) |
| 2024 | 🌟️ **Bunny-VisionPro: Real-Time Bimanual Dexterous Teleoperation for Imitation Learning** | [arXiv 2024.07](https://www.alphaxiv.org/abs/2407.03162) | [GitHub](https://github.com/Dingry/BunnyVisionPro) |
| 2024 | 🌟️ **Open-TeleVision: Teleoperation with Immersive Active Visual Feedback** | [arXiv 2024.07](https://www.alphaxiv.org/abs/2407.01512) | [GitHub](https://github.com/OpenTeleVision/TeleVision) |
| 2024 | **Kinematic Motion Retargeting for Contact-Rich Anthropomorphic Manipulations** | [arXiv 2024.02](https://www.alphaxiv.org/abs/2402.04820) | [GitHub](https://github.com/lakshmipathyarjun6/kinematic-motion-retargeting) |
| 2023 | **A Wearable Robotic Hand for Hand-over-Hand Imitation Learning** | [arXiv 2023.09](https://www.alphaxiv.org/abs/2309.14860) | — |
| 2023 | 🌟️ **AnyTeleop: A General Vision-Based Dexterous Robot Arm-Hand Teleoperation System** | [arXiv 2023.07](https://www.alphaxiv.org/abs/2307.04577) | [GitHub](https://github.com/dexsuite/dex-retargeting) |
| 2022 | 🌟️ **DexGraspNet: A Large-Scale Robotic Dexterous Grasp Dataset for General Objects Based on Simulation** | [arXiv 2022.10](https://www.alphaxiv.org/abs/2210.02697) | [GitHub](https://github.com/PKU-EPIC/DexGraspNet) |
| 2022 | 🌟️ **From One Hand to Multiple Hands: Imitation Learning for Dexterous Manipulation from Single-Camera Teleoperation** | [arXiv 2022.04](https://www.alphaxiv.org/abs/2204.12490) | [GitHub](https://github.com/yzqin/dex-hand-teleop) |
| 2020 | **DexPilot: Vision Based Teleoperation of Dexterous Robotic Hand-Arm System** | [arXiv 2019.10](https://www.alphaxiv.org/abs/1910.03135) | — |
| 2018 | **Task-Oriented Hand Motion Retargeting for Dexterous Manipulation Imitation** | [arXiv 2018.10](https://www.alphaxiv.org/abs/1810.01845) | — |
|  |  |  | [Back to top ↑](#table-of-contents) |

### 2.2.2 Datasets & Benchmarks

| Year | Title | Paper | GitHub |
|:----------:|-------|-------|-------|
| 2026 | **WEDex: Can Frontier Models Control Two Dexterous Hands in the Real World?** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.40532) | [GitHub](https://github.com/worldEngineDev/WEDex-Harness) |
| 2026 | **RoboEdit: Turning Human Manipulation Videos into Scalable Robot Experience** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.18948) | — |
| 2026 | **Lucid-XR: An Extended-Reality Data Engine for Robotic Manipulation** | [arXiv 2026.05](https://www.alphaxiv.org/abs/2605.00244) | — |
| 2026 | **Learning Dexterous Manipulation Using Contact Wrench Guidance From Human Demonstration** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.00033) | [GitHub](https://github.com/nvidia-isaac/video_to_data) |
| 2026 | **DexVerse: A Modular Benchmark for Multi-Task, Multi-Embodiment Dexterous Manipulation** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.08751) | [GitHub](https://github.com/ycyao216/DexVerse) |
| 2026 | **DexJoCo: A Benchmark and Toolkit for Task-Oriented Dexterous Manipulation on MuJoCo** | [arXiv 2026.05](https://www.alphaxiv.org/abs/2605.16257) | [GitHub](https://github.com/brave-eai/dexjoco) |
| 2025 | **Dex1B: Learning with 1B Demonstrations for Dexterous Manipulation** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.17198) | — |
| 2025 | **HumanoidGen: Data Generation for Bimanual Dexterous Manipulation via LLM Reasoning** | [arXiv 2025.07](https://www.alphaxiv.org/abs/2507.00833) | — |
| 2024 | **DexMimicGen: Automated Data Generation for Bimanual Dexterous Manipulation via Imitation Learning** | [arXiv 2024.10](https://www.alphaxiv.org/abs/2410.24185) | [GitHub](https://github.com/NVlabs/dexmimicgen) |
| 2024 | **FürElise: Capturing and Physically Synthesizing Hand Motions of Piano Performance** | [arXiv 2024.10](https://www.alphaxiv.org/abs/2410.05791) | — |
| 2024 | **RP1M: A Large-Scale Motion Dataset for Piano Playing with Bi-Manual Dexterous Robot Hands** | [arXiv 2024.08](https://www.alphaxiv.org/abs/2408.11048) | [GitHub](https://github.com/google-research/robopianist) |
| 2024 | **CyberDemo: Augmenting Simulated Human Demonstration for Real-World Dexterous Manipulation** | [arXiv 2024.02](https://www.alphaxiv.org/abs/2402.14795) | [GitHub](https://github.com/wang59695487/hand_teleop_real_sim_mix_adr) |
| 2023 | **DexArt: Benchmarking Generalizable Dexterous Manipulation with Articulated Objects** | [arXiv 2023.05](https://www.alphaxiv.org/abs/2305.05706) | [GitHub](https://github.com/Kami-code/dexart-release) |
|  |  |  | [Back to top ↑](#table-of-contents) |

### 2.2.3 Egocentric Data Generation & Datasets

| Year | Title | Paper | GitHub |
|:----------:|-------|-------|-------|
| 2026 | **LeanRetarget: Are We Overcomplicating Physics-Based Dexterous Retargeting?** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.40583) | — |
| 2026 | **Toccata: Scaling Dexterous Hand-Object Tracking with Physics Simulation Gradients** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.06199) | — |
| 2026 | **Touch-AoE: Joint Tactile and Geometric Modeling of Egocentric Hand Manipulation** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.37032) | [GitHub](https://github.com/ant-research/Touch-AoE) |
| 2026 | 🌟️ **MINT: A Unified Model for World-Space Camera and Hand Motion Estimation from Scalable Egocentric Pipeline Supervision** | [arXiv 2026.09](https://www.alphaxiv.org/pdf/2609.04958) | [GitHub](https://github.com/wuji-technology/wuji-ego-mint) |
| 2026 | **HandsOnWorld: Unconstrained Egocentric Video Generation with Camera-Disentangled Hand Control** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.02075) | — |
| 2026 | **EgoEngine: From Egocentric Human Videos to High-Fidelity Dexterous Robot Demonstrations** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.12604) | — |
| 2026 | **Egocentric World Model for Photorealistic Hand-Object Interaction Synthesis** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.13615) | [GitHub](https://github.com/Dayou-Li/EgoHOI) |
| 2026 | **Hand2World: Autoregressive Egocentric Interaction Generation via Free-Space Hand Gestures** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.09600) | [GitHub](https://github.com/NTUYWANG103/Hand2World) |
| 2026 | **EgoHandICL: Egocentric 3D Hand Reconstruction with In-Context Learning** | [arXiv 2026.01](https://www.alphaxiv.org/abs/2601.19850) | [GitHub](https://github.com/Nicous20/EgoHandICL) |
| 2026 | **EgoGrasp: World-Space Hand-Object Interaction Estimation from Egocentric Videos** | [arXiv 2026.01](https://www.alphaxiv.org/abs/2601.01050) | [GitHub](https://github.com/MINT-SJTU/EgoGrasp) |
| 2026 | **StableHand: Quality-Aware Flow Matching for World-Space Dual-Hand Motion Estimation from Egocentric Video** | [Paper](https://huajian-zeng.github.io/projects/stablehand/) | [GitHub](https://github.com/huajian-zeng/stablehand) |
| 2025 | **OpenEgo: A Large-Scale Multimodal Egocentric Dataset for Dexterous Manipulation** | [arXiv 2025.09](https://www.alphaxiv.org/abs/2509.05513) | [GitHub](https://github.com/ahadjawaid/openego) |
| 2025 | **EgoDex: Learning Dexterous Manipulation from Large-Scale Egocentric Video** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.11709) | [GitHub](https://github.com/apple/ml-egodex) |
| 2025 | **HaWoR: World-Space Hand Motion Reconstruction from Egocentric Videos** | [arXiv 2025.01](https://www.alphaxiv.org/abs/2501.02973) | [GitHub](https://github.com/ThunderVVV/HaWoR) |
| 2024/2025 | **Introducing HOT3D: An Egocentric Dataset for 3D Hand and Object Tracking** | [arXiv 2024.06](https://www.alphaxiv.org/abs/2406.09598) | [GitHub](https://github.com/facebookresearch/hot3d) |
| 2024/2025 | **HO-Cap: A Capture System and Dataset for 3D Reconstruction and Pose Tracking of Hand-Object Interaction** | [arXiv 2024.06](https://www.alphaxiv.org/abs/2406.06843) | [GitHub](https://github.com/IRVLUTD/HO-Cap) |
| 2024 | **OAKINK2: A Dataset of Bimanual Hands-Object Manipulation in Complex Task Completion** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.19417) | [GitHub](https://github.com/oakink/OakInk2) |
| 2024 | **Benchmarks and Challenges in Pose Estimation for Egocentric Hand Interactions with Objects** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.16428) | — |
| 2024 | 🌟️ **DexCap: Scalable and Portable Mocap Data Collection System for Dexterous Manipulation** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.07788) | [GitHub](https://github.com/j96w/DexCap) |
| 2024 | **TACO: Benchmarking Generalizable Bimanual Tool-ACtion-Object Understanding** | [arXiv 2024.01](https://www.alphaxiv.org/abs/2401.08399) | [GitHub](https://github.com/leolyliu/TACO-Instructions) |
| 2023 | **Reconstructing Hands in 3D with Transformers** | [arXiv 2023.11](https://www.alphaxiv.org/pdf/2312.05251) | [GitHub](https://github.com/geopavlakos/hamer) |
| 2023 | **Ego-Exo4D: Understanding Skilled Human Activity from First- and Third-Person Perspectives** | [arXiv 2023.11](https://www.alphaxiv.org/abs/2311.18259) | [GitHub](https://github.com/facebookresearch/Ego4d) |
| 2023 | **HoloAssist: an Egocentric Human Interaction Dataset for Interactive AI Assistants in the Real World** | [arXiv 2023.09](https://www.alphaxiv.org/abs/2309.17024) | [GitHub](https://github.com/Ember-HoloAssist/holoassist-release) |
| 2023 | **ARCTIC: A Dataset for Dexterous Bimanual Hand-Object Manipulation** | [arXiv 2022.04](https://www.alphaxiv.org/abs/2204.13662) | [GitHub](https://github.com/zc-alexfan/arctic) |
| 2022 | **Assembly101: A Large-Scale Multi-View Video Dataset for Understanding Procedural Activities** | [arXiv 2022.03](https://www.alphaxiv.org/abs/2203.14712) | [GitHub](https://github.com/assembly-101/assembly101-download-scripts) |
| 2022 | **HOI4D: A 4D Egocentric Dataset for Category-Level Human-Object Interaction** | [arXiv 2022.03](https://www.alphaxiv.org/abs/2203.01577) | [GitHub](https://github.com/leolyliu/HOI4D-Instructions) |
| 2021 | **H2O: Two Hands Manipulating Objects for First Person Interaction Recognition** | [arXiv 2021.04](https://www.alphaxiv.org/abs/2104.11181) | [GitHub](https://github.com/taeinkwon/h2odataset) |
| 2020 | **Rescaling Egocentric Vision** | [arXiv 2020.06](https://www.alphaxiv.org/abs/2006.13256) | [GitHub](https://github.com/epic-kitchens/epic-kitchens-100-annotations) |
|  |  |  | [Back to top ↑](#table-of-contents) |

## 2.3 Dexterous Grasping

### 2.3.1 Planning / Optimization

| Year | Title | Paper | GitHub |
|:----------:|-------|-------|-------|
| 2026 | **FIRMGrasp: A Friction-Informed Risk Margin for Robust Grasp Synthesis** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.25049) | — |
| 2025 | 🌟️ **Lightning Grasp: High Performance Procedural Grasp Synthesis with Contact Fields** | [arXiv 2025.11](https://www.alphaxiv.org/abs/2511.07418) | [GitHub](https://github.com/zhaohengyin/lightning-grasp) |
| 2025 | **GraspQP: Differentiable Optimization of Force Closure for Diverse and Robust Dexterous Grasping** | [arXiv 2025.08](https://www.alphaxiv.org/abs/2508.15002) | [GitHub](https://github.com/leggedrobotics/graspqp) |
| 2025 | **Dexonomy: Synthesizing All Dexterous Grasp Types in a Grasp Taxonomy** | [arXiv 2025.04](https://www.alphaxiv.org/abs/2504.18829) | [GitHub](https://github.com/JYChen18/Dexonomy) |
| 2024/2025 | 🌟️ **BODex: Scalable and Efficient Robotic Dexterous Grasp Synthesis Using Bilevel Optimization** | [arXiv 2024.12](https://www.alphaxiv.org/abs/2412.16490) | [GitHub](https://github.com/JYChen18/BODex) |
|  |  |  | [Back to top ↑](#table-of-contents) |

### 2.3.2 Reinforcement Learning

| Year | Title | Paper | GitHub |
|:----------:|-------|-------|-------|
| 2025 | **DemoFunGrasp: Universal Dexterous Functional Grasping via Demonstration-Editing Reinforcement Learning** | [arXiv 2025.12](https://www.alphaxiv.org/pdf/2512.13380) | [GitHub](https://github.com/BeingBeyond/DemoFunGrasp) |
| 2025 | **DyDexHandover: Human-like Bimanual Dynamic Dexterous Handover using RGB-only Perception** | [arXiv 2025.09](https://www.alphaxiv.org/abs/2509.17350) | — |
| 2025 | **End-to-end RL Improves Dexterous Grasping Policies** | [arXiv 2025.09](https://www.alphaxiv.org/abs/2509.16434) | — |
| 2025 | **Gen2Real: Towards Demo-Free Dexterous Manipulation by Harnessing Generated Video** | [arXiv 2025.09](https://www.alphaxiv.org/abs/2509.14178) | — |
| 2025 | **RobustDexGrasp: Robust Dexterous Grasping of General Objects** | [arXiv 2025.04](https://www.alphaxiv.org/abs/2504.05287) | [GitHub](https://github.com/zdchan/RobustDexGrasp) |
| 2025 | **Dexterous Hand Manipulation via Efficient Imitation-Bootstrapped Online Reinforcement Learning** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.04014) | — |
| 2024 | **DextrAH-RGB: Visuomotor Policies to Grasp Anything with Dexterous Hands** | [arXiv 2024.12](https://www.alphaxiv.org/abs/2412.01791) | [GitHub](https://github.com/NVlabs/DEXTRAH) |
| 2024 | **FunGrasp: Functional Grasping for Diverse Dexterous Hands** | [arXiv 2024.11](https://www.alphaxiv.org/abs/2411.16755) | [GitHub](https://github.com/Hly-123/Fungrasp_code) |
| 2024 | **Cross-Embodiment Dexterous Grasping with Reinforcement Learning** | [arXiv 2024.10](https://www.alphaxiv.org/abs/2410.02479) | [GitHub](https://github.com/PKU-RL/CrossDex) |
| 2024 | **DextrAH-G: Pixels-to-Action Dexterous Arm-Hand Grasping with Geometric Fabrics** | [arXiv 2024.07](https://www.alphaxiv.org/abs/2407.02274) | — |
| 2024 | **GraspXL: Generating Grasping Motions for Diverse Objects at Scale** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.19649) | [GitHub](https://github.com/zdchan/graspxl) |
| 2023 | **Dexterous Functional Grasping** | [arXiv 2023.12](https://www.alphaxiv.org/abs/2312.02975) | — |
| 2023 | **Grasp Multiple Objects with One Hand** | [arXiv 2023.10](https://www.alphaxiv.org/abs/2310.15599) | [GitHub](https://github.com/MultiGrasp/MultiGrasp) |
| 2023 | **Dynamic Handover: Throw and Catch with Bimanual Hands** | [arXiv 2023.09](https://www.alphaxiv.org/abs/2309.05655) | — |
| 2023 | 🌟️ **UniDexGrasp: Universal Robotic Dexterous Grasping via Learning Diverse Proposal Generation and Goal-Conditioned Policy** | [arXiv 2023.03](https://www.alphaxiv.org/abs/2303.00938) | [GitHub](https://github.com/PKU-EPIC/UniDexGrasp) |
| 2022 | 🌟️ **DexPoint: Generalizable Point Cloud Reinforcement Learning for Sim-to-Real Dexterous Manipulation** | [arXiv 2022.11](https://www.alphaxiv.org/abs/2211.09423) | [GitHub](https://github.com/yzqin/dexpoint_sim) |
| 2022 | **DexVIP: Learning Dexterous Grasping with Human Hand Pose Priors from Video** | [arXiv 2022.02](https://www.alphaxiv.org/abs/2202.00164) | — |
|  |  |  | [Back to top ↑](#table-of-contents) |

### 2.3.3 Imitation Learning / Human Demonstration Learning

| Year | Title | Paper | GitHub |
|:----------:|-------|-------|-------|
| 2026 | **UltraDexGrasp: Learning Universal Dexterous Grasping for Bimanual Robots with Synthetic Data** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.05312) | [GitHub](https://github.com/InternRobotics/UltraDexGrasp) |
| 2025 | **DemoGrasp: Universal Dexterous Grasping from a Single Demonstration** | [arXiv 2025.09](https://www.alphaxiv.org/pdf/2509.22149) | [GitHub](https://github.com/BeingBeyond/DemoGrasp) |
| 2025 | **DexH2R: A Benchmark for Dynamic Dexterous Grasping in Human-to-Robot Handover** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.23152) | — |
| 2025 | **DexFlow: A Unified Approach for Dexterous Hand Pose Retargeting and Interaction** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.01083) | — |
| 2025 | **RL-Driven Data Generation for Robust Vision-Based Dexterous Grasping** | [arXiv 2025.04](https://www.alphaxiv.org/abs/2504.18084) | — |
| 2025 | 🌟️ **AnyDexGrasp: General Dexterous Grasping for Different Hands with Human-level Learning Efficiency** | [arXiv 2025.02](https://www.alphaxiv.org/abs/2502.16420) | [GitHub](https://github.com/graspnet/AnyDexGrasp) |
| 2023 | **3DSGrasp: 3D Shape-Completion for Robotic Grasp** | [arXiv 2023.01](https://www.alphaxiv.org/abs/2301.00866) | [GitHub](https://github.com/NunoDuarte/3DSGrasp) |
| 2022 | **AnyGrasp: Robust and Efficient Grasp Perception in Spatial and Temporal Domains** | [arXiv 2022.12](https://www.alphaxiv.org/abs/2212.08333) | — |
|  |  |  | [Back to top ↑](#table-of-contents) |

### 2.3.4 Diffusion / Generative

| Year | Title | Paper | GitHub |
|:----------:|-------|-------|-------|
| 2026 | **GOAG: Generative and Object-Agnostic Grasp Planner for Dexterous Robotic Manipulation** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.19759) | [GitHub](https://github.com/CEA-LIST/GOAG) |
| 2026 | **MoDex: A Diffusion Policy for Sequential Multi-Object Dexterous Grasping** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.05407) | — |
| 2026 | 🌟️ **Human Universal Grasping** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.17054) | [GitHub](https://github.com/KevinyWu/hug) |
| 2025 | **ClutterDexGrasp: A Sim-to-Real System for General Dexterous Grasping in Cluttered Scenes** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.14317) | — |
| 2025 | **Grasp2Grasp: Vision-Based Dexterous Grasp Translation via Schrödinger Bridges** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.02489) | — |
| 2025 | **DexGrasp Anything: Towards Universal Robotic Dexterous Grasping with Physics Awareness** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.08257) | [GitHub](https://github.com/4DVLab/DexGrasp-Anything) |
| 2025 | **Sequential Multi-Object Grasping with One Dexterous Hand** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.09078) | [GitHub](https://github.com/hesic73/SeqMultiGrasp) |
| 2024 | 🌟️ **$\mathcal{D(R,O)}$ Grasp: A Unified Representation of Robot and Object Interaction for Cross-Embodiment Dexterous Grasping** | [arXiv 2024.10](https://www.alphaxiv.org/abs/2410.01702) | [GitHub](https://github.com/zhenyuwei2003/DRO-Grasp) |
| 2024 | **FFHFlow: Diverse and Uncertainty-Aware Dexterous Grasp Generation via Flow Variational Inference** | [arXiv 2024.07](https://www.alphaxiv.org/abs/2407.15161) | — |
| 2024 | **ContactDexNet: Multi-fingered Robotic Hand Grasping in Cluttered Environments through Hand-object Contact Semantic Mapping** | [arXiv 2024.04](https://www.alphaxiv.org/abs/2404.08844) | [GitHub](https://github.com/leizhang-public/contact-dexnet) |
| 2024 | **Dexterous Functional Pre-Grasp Manipulation with Diffusion Policy** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.12421) | [GitHub](https://github.com/tianhaowuhz/UniDexFPM) |
| 2024 | **RealDex: Towards Human-like Grasping for Robotic Dexterous Hand** | [arXiv 2024.02](https://www.alphaxiv.org/abs/2402.13853) | [GitHub](https://github.com/4DVLab/RealDex) |
| 2022 | **Learning Continuous Grasping Function with a Dexterous Hand from Human Demonstrations** | [arXiv 2022.07](https://www.alphaxiv.org/abs/2207.05053) | — |
|  |  |  | [Back to top ↑](#table-of-contents) |

### 2.3.5 VLA

| Year | Title | Paper | GitHub |
|:----------:|-------|-------|-------|
| 2026 | **Bridging the Morphology Gap: Adapting VLA Models to Dexterous Manipulation via Intent-Conditioned Fine-Tuning** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.12109) | — |
| 2025 | **End-to-End Dexterous Arm-Hand VLA Policies via Shared Autonomy: VR Teleoperation Augmented by Autonomous Hand VLA Policy for Efficient Data Collection** | [arXiv 2025.11](https://www.alphaxiv.org/abs/2511.00139) | — |
| 2025 | 🌟️ **GraspVLA: a Grasping Foundation Model Pre-trained on Billion-scale Synthetic Action Data** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.03233) | [GitHub](https://github.com/PKU-EPIC/GraspVLA) |
| 2025 | **RoboDexVLM: Visual Language Model-Enabled Task Planning and Motion Control for Dexterous Robot Manipulation** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.01616) | [GitHub](https://github.com/henryhcliu/robodex_vlm) |
| 2025 | 🌟️ **DexGraspVLA: A Vision-Language-Action Framework Towards General Dexterous Grasping** | [arXiv 2025.02](https://www.alphaxiv.org/abs/2502.20900) | [GitHub](https://github.com/Psi-Robot/DexGraspVLA) |
|  |  |  | [Back to top ↑](#table-of-contents) |

### 2.3.6 World Model

| Year | Title | Paper | GitHub |
|:----------:|-------|-------|-------|
| 2025 | 🌟️ **World Models for Learning Dexterous Hand-Object Interactions from Human Videos** | [arXiv 2025.12](https://www.alphaxiv.org/abs/2512.13644) | [GitHub](https://github.com/facebookresearch/dexwm) |
|  |  |  | [Back to top ↑](#table-of-contents) |

## 2.4 In-Hand Manipulation

### Surveys

| Year | Title | Paper | GitHub |
|:----------:|-------|-------|-------|
| Ongoing | **Awesome Dexterous Manipulation** | — | [GitHub](https://github.com/chang-xinhai/Awesome-Dexterous-Manipulation) |
| Ongoing | **Dexterous Manipulation** | — | [GitHub](https://github.com/kingchou007/Dexterous-Manipulation) |
| Ongoing | **Awesome Humanoid & Dexterous Manipulation** | — | [GitHub](https://github.com/tsunami-kun/awesome-humanoid-manipulation) |
| 2025/2026 | **WholebodyVLA: Towards Unified Latent VLA for Whole-Body Loco-Manipulation Control** | [arXiv 2025.12](https://www.alphaxiv.org/abs/2512.11047) | [GitHub](https://github.com/OpenDriveLab/WholebodyVLA) |
| 2026 | **From Human Videos to Robot Manipulation: A Survey on Scalable Vision-Language-Action Learning with Human-Centric Data** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.00054) | — |
| 2026 | **Towards Robotic Dexterous Hand Intelligence: A Survey** | [arXiv 2026.05](https://www.alphaxiv.org/abs/2605.13925) | — |
| 2026 | **Robot Learning from Human Videos: A Survey** | [arXiv 2026.04](https://www.alphaxiv.org/abs/2604.27621) | — |
| 2025 | **Interactive Imitation Learning for Dexterous Robotic Manipulation: Challenges and Perspectives -- A Survey** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.00098) | — |
| 2025 | **Dexterous Manipulation through Imitation Learning: A Survey** | [arXiv 2025.04](https://www.alphaxiv.org/abs/2504.03515) | — |
| 2025 | **Diffusion Models for Robotic Manipulation: A Survey** | [arXiv 2025.04](https://www.alphaxiv.org/abs/2504.08438) | — |
|  |  |  | [Back to top ↑](#table-of-contents) |

### 2.4.1 Planning / Optimization

| Year | Title | Paper | GitHub |
|:----------:|-------|-------|-------|
| 2026 | **Contact Modes Are Strata: What Geometric Structure Buys in Discrete-Continuous Planning** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.15541) | — |
| 2024 | **Sampling-Based Model Predictive Control for Dexterous Manipulation on a Biomimetic Tendon-Driven Hand** | [arXiv 2024.11](https://www.alphaxiv.org/abs/2411.06183) | — |
| 2024 | **VQ-ACE: Efficient Policy Search for Dexterous Robotic Manipulation via Action Chunking Embedding** | [arXiv 2024.11](https://www.alphaxiv.org/abs/2411.03556) | [GitHub](https://github.com/srl-ethz/vq_ace) |
| 2024 | **DROP: Dexterous Reorientation via Online PlanningDROP: Dexterous Reorientation via Online Planning** | [arXiv 2024.09](https://www.alphaxiv.org/abs/2409.14562) | [GitHub](https://github.com/Caltech-AMBER/drop) |
| 2024 | **Complementarity-Free Multi-Contact Modeling and Optimization for Dexterous Manipulation** | [arXiv 2024.08](https://www.alphaxiv.org/abs/2408.07855) | — |
| 2020 | **Solving Challenging Dexterous Manipulation Tasks With Trajectory Optimisation and Reinforcement Learning** | [arXiv 2020.09](https://www.alphaxiv.org/abs/2009.05104) | [GitHub](https://github.com/henrycharlesworth/SCDM) |
|  |  |  | [Back to top ↑](#table-of-contents) |

### 2.4.2 Reinforcement Learning

| Year | Title | Paper | GitHub |
|:----------:|-------|-------|-------|
| 2026 | **DexTrust: Learning Dexterous Manipulation from Noisy Hand-Object Estimates in Monocular Videos** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.40788) | — |
| 2026 | **COLD: Correcting Open-Loop Dexterous Trajectories from Reinforcement Learning with LLMs and Human Feedback** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.41132) | — |
| 2026 | **DexMani: Human-Derived Manipulability Guidance for Dexterous Rotation** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.00554) | — |
| 2026 | **ADEPT: Accelerating Dexterity via Pre-Training and Post-Training using Reinforcement Learning** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.19182) | — |
| 2026 | **A Minimalist Retargeting-Guided Reinforcement Learning Recipe for Dexterous Manipulation** | [arXiv 2026.07](https://www.alphaxiv.org/pdf/2607.11874) | [GitHub](https://github.com/yunhaif/regrind) |
| 2026 | **Cross-Embodiment Robot Manipulation via a Unified Hand Action Space** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.03570) | [GitHub](https://github.com/IRVLUTD/UHAS_sim) |
| 2026 | **Play2Perfect: What Matters in Dexterous Play Pretraining for Precise Assembly?** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.26428) | [GitHub](https://github.com/kushal2000/play2perfect) |
| 2026 | **TactiDex: A Real-World Tactile-Guided Benchmark for Human-Like Dexterous Manipulation** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.09190) | — |
| 2026 | **Mana: Dexterous Manipulation of Articulated Tools** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.13677) | — |
| 2026 | **DexFuture: Hierarchical Future-State Visuomotor Targeting for Bimanual Dexterous Tool Use** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.05699) | — |
| 2026 | **LUCID: Learning Embodiment-Agnostic Intent Models from Unstructured Human Videos for Scalable Dexterous Robot Skill Acquisition** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.11628) | — |
| 2026 | **V2P-Manip: Learning Dexterous Manipulation from Monocular Human Videos** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.16436) | — |
| 2026 | **EgoAERO: Learning Dexterous Manipulation from a Single Egocentric Video without Object Assets** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.08057) | — |
| 2026 | **ViserDex: Visual Sim-to-Real for Robust Dexterous In-hand Reorientation** | [arXiv 2026.04](https://www.alphaxiv.org/abs/2604.11138) | [GitHub](https://github.com/leggedrobotics/ViserDex) |
| 2026 | **How to Peel with a Knife: Aligning Fine-Grained Manipulation with Human Preference** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.03280) | [GitHub](https://github.com/ToruOwO/how-to-peel) |
| 2026 | **HandelBot: Real-World Piano Playing via Fast Adaptation of Dexterous Robot Policies** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.12243) | [GitHub](https://github.com/amberxie88/handelbot) |
| 2026 | 🌟️ **SimToolReal: An Object-Centric Policy for Zero-Shot Dexterous Tool Manipulation** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.16863) | [GitHub](https://github.com/tylerlum/simtoolreal) |
| 2026 | **DemoBot: Efficient Learning of Bimanual Manipulation with Dexterous Hands From Third-Person Human Videos** | [arXiv 2026.01](https://www.alphaxiv.org/abs/2601.01651) | — |
| 2025 | **House of Dextra: Cross-embodied Co-design for Dexterous Hands** | [arXiv 2025.12](https://www.alphaxiv.org/abs/2512.03743) | — |
| 2025 | **Dexplore: Scalable Neural Control for Dexterous Manipulation from Reference-Scoped Exploration** | [arXiv 2025.09](https://www.alphaxiv.org/abs/2509.09671) | [GitHub](https://github.com/NVlabs/dexplore) |
| 2025 | **Dexplore: Scalable Neural Control for Dexterous Manipulation from Reference-Scoped Exploration** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2509.09671) | [GitHub](https://github.com/NVlabs/dexplore) |
| 2025 | **HERMES: Human-to-Robot Embodied Learning from Multi-Source Motion Data for Mobile Dexterous Manipulation** | [arXiv 2025.08](https://www.alphaxiv.org/abs/2508.20085) | — |
| 2025 | **DexCtrl: Towards Sim-to-Real Dexterity with Adaptive Controller Learning** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.00991) | — |
| 2025 | **DexMachina: Functional Retargeting for Bimanual Dexterous Manipulation** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.24853) | [GitHub](https://github.com/MandiZhao/dexmachina) |
| 2025 | **ManipTrans: Efficient Dexterous Bimanual Manipulation Transfer via Residual Learning** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.21860) | [GitHub](https://github.com/ManipTrans/ManipTrans) |
| 2025 | **Sim-to-Real Reinforcement Learning for Vision-Based Dexterous Manipulation on Humanoids** | [arXiv 2025.02](https://www.alphaxiv.org/abs/2502.20396) | — |
| 2025 | **From Simple to Complex Skills: The Case of In-Hand Object Reorientation** | [arXiv 2025.01](https://www.alphaxiv.org/abs/2501.05439) | — |
| 2024 | **DexH2R: Task-oriented Dexterous Manipulation from Human to Robots** | [arXiv 2024.11](https://www.alphaxiv.org/abs/2411.04428) | — |
| 2024 | **Learning Diverse Bimanual Dexterous Manipulation Skills from Human Demonstrations** | [arXiv 2024.10](https://www.alphaxiv.org/abs/2410.02477) | — |
| 2024 | **Vegetable Peeling: A Case Study in Constrained Dexterous Manipulation** | [arXiv 2024.07](https://www.alphaxiv.org/abs/2407.07884) | — |
| 2024 | **AnyRotate: Gravity-Invariant In-Hand Object Rotation with Sim-to-Real Touch** | [arXiv 2024.05](https://www.alphaxiv.org/abs/2405.07391) | — |
| 2024 | **Learning Prehensile Dexterity by Imitating and Emulating State-only Observations** | [arXiv 2024.04](https://www.alphaxiv.org/abs/2404.05582) | — |
| 2024 | **Twisting Lids Off with Two Hands** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.02338) | — |
| 2023 | 🌟️ **Robot Synesthesia: In-Hand Manipulation with Visuotactile Sensing** | [arXiv 2023.12](https://www.alphaxiv.org/abs/2312.01853) | [GitHub](https://github.com/YingYuan0414/in-hand-rotation) |
| 2023 | 🌟️ **Eureka: Human-Level Reward Design via Coding Large Language Models** | [arXiv 2023.10](https://www.alphaxiv.org/abs/2310.12931) | [GitHub](https://github.com/eureka-research/Eureka) |
| 2023 | **Sequential Dexterity: Chaining Dexterous Policies for Long-Horizon Manipulation** | [arXiv 2023.09](https://www.alphaxiv.org/abs/2309.00987) | [GitHub](https://github.com/sequential-dexterity/SeqDex) |
| 2023 | **DexPBT: Scaling up Dexterous Manipulation for Hand-Arm Systems with Population Based Training** | [arXiv 2023.05](https://www.alphaxiv.org/abs/2305.12127) | — |
| 2023 | 🌟️ **RoboPianist: Dexterous Piano Playing with Deep Reinforcement Learning** | [arXiv 2023.04](https://www.alphaxiv.org/abs/2304.04150) | [GitHub](https://github.com/google-research/robopianist) |
| 2023 | **Sampling-based Exploration for Reinforcement Learning of Dexterous Manipulation** | [arXiv 2023.03](https://www.alphaxiv.org/abs/2303.03486) | — |
| 2023 | **Rotating without Seeing: Towards In-hand Dexterity through Touch** | [arXiv 2023.03](https://www.alphaxiv.org/abs/2303.10880) | — |
| 2022 | **Dexterous Manipulation from Images: Autonomous Real-World RL via Substep Guidance** | [arXiv 2022.12](https://www.alphaxiv.org/abs/2212.09902) | — |
| 2022 | 🌟️ **Visual Dexterity: In-Hand Reorientation of Novel and Complex Object Shapes** | [arXiv 2022.11](https://www.alphaxiv.org/abs/2211.11744) | [GitHub](https://github.com/Improbable-AI/dexenv) |
| 2022 | 🌟️ **DeXtreme: Transfer of Agile In-hand Manipulation from Simulation to Reality** | [arXiv 2022.10](https://www.alphaxiv.org/abs/2210.13702) | [GitHub](https://github.com/isaac-sim/IsaacGymEnvs) |
| 2022 | 🌟️ **In-Hand Object Rotation via Rapid Motor Adaptation** | [arXiv 2022.10](https://www.alphaxiv.org/abs/2210.04887) | [GitHub](https://github.com/HaozhiQi/hora) |
| 2022 | 🌟️ **Towards Human-Level Bimanual Dexterous Manipulation with Reinforcement Learning** | [arXiv 2022.06](https://www.alphaxiv.org/abs/2206.08686) | [GitHub](https://github.com/PKU-MARL/DexterousHands) |
| 2022 | **Masked Visual Pre-training for Motor Control** | [arXiv 2022.03](https://www.alphaxiv.org/abs/2203.06173) | [GitHub](https://github.com/ir413/mvp) |
| 2021 | **A System for General In-Hand Object Re-Orientation** | [arXiv 2021.11](https://www.alphaxiv.org/abs/2111.03043) | — |
| 2019 | 🌟️ **Solving Rubik's Cube with a Robot Hand** | [arXiv 2019.10](https://www.alphaxiv.org/abs/1910.07113) | — |
| 2019 | **Learning to Solve a Rubik's Cube with a Dexterous Hand** | [arXiv 2019.07](https://www.alphaxiv.org/abs/1907.11388) | — |
| 2018 | **Dexterous Manipulation with Deep Reinforcement Learning: Efficient, General, and Low-Cost** | [arXiv 2018.10](https://www.alphaxiv.org/abs/1810.06045) | — |
| 2018 | 🌟️ **Learning Complex Dexterous Manipulation with Deep Reinforcement Learning and Demonstrations** | [arXiv 2017.09](https://www.alphaxiv.org/abs/1709.10087) | [GitHub](https://github.com/aravindr93/hand_dapg) |
| 2018 | **Learning Dexterous In-Hand Manipulation** | [arXiv 2018.08](https://www.alphaxiv.org/abs/1808.00177) | — |
|  |  |  | [Back to top ↑](#table-of-contents) |

### 2.4.3 Imitation Learning / Human Demonstration Learning

| Year | Title | Paper | GitHub |
|:----------:|-------|-------|-------|
| 2026 | **ProDigi: Towards Generalized Dexterous Manipulation with Agentic Policies** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.41434) | — |
| 2026 | **Pre-training Visual Dexterity in Simulation** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.15917) | — |
| 2026 | **NestDex: Nested Policy Learning with Copilot Assisted Teleoperation for Dexterous Manipulation** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.13362) | — |
| 2026 | **From Grasps to Dexterity: Large-Scale Grasp Pretraining for Dexterous Manipulation** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.30749) | — |
| 2026 | 🌟️ **Do as I Do: Dexterous Manipulation Data from Everyday Human Videos** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.19333) | [GitHub](https://github.com/malik-group/do-as-i-do) |
| 2026 | **Dexterous Point Policy: Learning Point-based Dexterous Hand Policies from Human Demonstrations** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.10614) | — |
| 2026 | **Improving and Evaluating Hand-Object Interaction Detection** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.17384) | [GitHub](https://github.com/AhmadDarKhalil/HOI-DETR) |
| 2026 | **Dexterous Manipulation Policies from RGB Human Videos via 3D Hand-Object Trajectory Reconstruction** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.09013) | — |
| 2026 | **DexImit: Learning Bimanual Dexterous Manipulation from Monocular Human Videos** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.10105) | [GitHub](https://github.com/mujc2021/DexImit-Open) |
| 2025 | 🌟️ **Learning Dexterous Manipulation Skills from Imperfect Simulations** | [arXiv 2025.12](https://www.alphaxiv.org/abs/2512.02011) | [GitHub](https://github.com/x-robotics-lab/dexscrew) |
| 2025 | **Coordinated Humanoid Manipulation with Choice Policies** | [arXiv 2025.12](https://www.alphaxiv.org/abs/2512.25072) | — |
| 2025 | **Dexterity from Smart Lenses: Multi-Fingered Robot Manipulation with In-the-Wild Human Demonstrations** | [arXiv 2025.11](https://www.alphaxiv.org/abs/2511.16661) | [GitHub](https://github.com/facebookresearch/AINA) |
| 2025 | **DexMan: Learning Bimanual Dexterous Manipulation from Human and Generated Videos** | [arXiv 2025.10](https://www.alphaxiv.org/abs/2510.08475) | [GitHub](https://github.com/EmbodiedAI-NTU/DexMan) |
| 2025 | 🌟️ **LeVR: A Modular VR Teleoperation Framework for Imitation Learning in Dexterous Manipulation** | [arXiv 2025.09](https://www.alphaxiv.org/abs/2509.14349) | [GitHub](https://github.com/wengmister/LeFranX) |
| 2025 | **LodeStar: Long-horizon Dexterity via Synthetic Data Augmentation from Human Demonstrations** | [arXiv 2025.08](https://www.alphaxiv.org/abs/2508.17547) | — |
| 2025 | **RwoR: Generating Robot Demonstrations from Human Hand Collection for Policy Learning without Robot** | [arXiv 2025.07](https://www.alphaxiv.org/abs/2507.03930) | — |
| 2025 | **RUKA: Rethinking the Design of Humanoid Hands with Learning** | [arXiv 2025.04](https://www.alphaxiv.org/abs/2504.13165) | — |
| 2025 | **MAPLE: Encoding Dexterous Robotic Manipulation Priors Learned From Egocentric Videos** | [arXiv 2025.04](https://www.alphaxiv.org/abs/2504.06084) | — |
| 2025 | **Humanoid Policy ~ Human Policy** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.13441) | [GitHub](https://github.com/RogerQi/human-policy) |
| 2025 | **MuST: Multi-Head Skill Transformer for Long-Horizon Dexterous Manipulation with Skill Progress** | [arXiv 2025.02](https://www.alphaxiv.org/abs/2502.02753) | — |
| 2024/2025 | **GigaHands: A Massive Annotated Dataset of Bimanual Hand Activities** | [arXiv 2024.12](https://www.alphaxiv.org/abs/2412.04244) | — |
| 2024 | 🌟️ **Hand-Object Interaction Pretraining from Videos** | [arXiv 2024.09](https://www.alphaxiv.org/abs/2409.08273) | [GitHub](https://github.com/hgaurav2k/hop) |
| 2024 | 🌟️ **Lessons from Learning to Spin "Pens"** | [arXiv 2024.07](https://www.alphaxiv.org/abs/2407.18902) | [GitHub](https://github.com/HaozhiQi/penspin) |
| 2024 | **CaRe-Ego: Contact-aware Relationship Modeling for Egocentric Interactive Hand-object Segmentation** | [arXiv 2024.07](https://www.alphaxiv.org/abs/2407.05576) | [GitHub](https://github.com/yuggiehk/CaRe-Ego) |
| 2024 | **ViViDex: Learning Vision-based Dexterous Manipulation from Human Videos** | [arXiv 2024.04](https://www.alphaxiv.org/abs/2404.15709) | [GitHub](https://github.com/zerchen/vividex_sapien) |
| 2023 | **LIV: Language-Image Representations and Rewards for Robotic Control** | [arXiv 2023.06](https://www.alphaxiv.org/abs/2306.00958) | [GitHub](https://github.com/peterchenwang/LIV) |
| 2022 | **OakInk: A Large-scale Knowledge Repository for Understanding Hand-Object Interaction** | [arXiv 2022.03](https://www.alphaxiv.org/abs/2203.15709) | [GitHub](https://github.com/oakink/OakInk) |
| 2021 | **DexMV: Imitation Learning for Dexterous Manipulation from Human Videos** | [arXiv 2021.08](https://www.alphaxiv.org/abs/2108.05877) | [GitHub](https://github.com/yzqin/dexmv-sim) |
| 2019 | **H+O: Unified Egocentric Recognition of 3D Hand-Object Poses and Interactions** | [arXiv 2019.04](https://www.alphaxiv.org/abs/1904.05349) | — |
| 2016 | **Learning Dexterous Manipulation for a Soft Robotic Hand from Human Demonstration** | [arXiv 2016.03](https://www.alphaxiv.org/abs/1603.06348) | — |
|  |  |  | [Back to top ↑](#table-of-contents) |

### 2.4.4 Diffusion Policy

| Year | Title | Paper | GitHub |
|:----------:|-------|-------|-------|
| 2026 | **DexPIE: Stable Dexterous Policy Improvement from Real-World Experience** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.09615) | [GitHub](https://github.com/siiuuuuuu/tele_UR) |
| 2026 | **Structural Action Transformer for 3D Dexterous Manipulation** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.03960) | — |
| 2026 | **EgoAVFlow: Robot Policy Learning with Active Vision from Human Egocentric Videos via 3D Flow** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.22461) | — |
| 2025 | **Dexterous Robotic Piano Playing at Scale** | [arXiv 2025.11](https://www.alphaxiv.org/abs/2511.02504) | — |
| 2025 | **ManiDP: Manipulability-Aware Diffusion Policy for Posture-Dependent Bimanual Manipulation** | [arXiv 2025.10](https://www.alphaxiv.org/abs/2510.23016) | — |
| 2025 | **mimic-one: a Scalable Model Recipe for General Purpose Robot Dexterity** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.11916) | — |
| 2025 | **Object-Focus Actor for Data-efficient Robot Generalization Dexterous Manipulation** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.15098) | — |
| 2025 | **UniSkill: Imitating Human Videos via Cross-Embodiment Skill Representations** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.08787) | [GitHub](https://github.com/KimHanjung/UniSkill) |
| 2025 | **Learning Dexterous In-Hand Manipulation with Multifingered Hands via Visuomotor Diffusion** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.02587) | — |
| 2025 | **Phantom: Training Robots Without Robots Using Only Human Videos** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.00779) | [GitHub](https://github.com/MarionLepert/phantom) |
| 2025 | **DexterityGen: Foundation Controller for Unprecedented Dexterity** | [arXiv 2025.02](https://www.alphaxiv.org/abs/2502.04307) | — |
| 2025 | **CordViP: Correspondence-based Visuomotor Policy for Dexterous Manipulation in Real-World** | [arXiv 2025.02](https://www.alphaxiv.org/abs/2502.08449) | [GitHub](https://github.com/xuanxuanzzzii/cordvip) |
| 2024 | **Should We Learn Contact-Rich Manipulation Policies from Sampling-Based Planners?** | [arXiv 2024.12](https://www.alphaxiv.org/abs/2412.09743) | — |
| 2024 | **DexDiffuser: Interaction-aware Diffusion Planning for Adaptive Dexterous Manipulation** | [arXiv 2024.11](https://www.alphaxiv.org/abs/2411.18562) | [GitHub](https://github.com/Liang-ZX/DexHandDiff) |
| 2024 | **Tilde: Teleoperation for Dexterous In-Hand Manipulation Learning with a DeltaHand** | [arXiv 2024.05](https://www.alphaxiv.org/abs/2405.18804) | — |
|  |  |  | [Back to top ↑](#table-of-contents) |

### 2.4.5 VLA

| Year | Title | Paper | GitHub |
|:----------:|-------|-------|-------|
| 2026 | **EgoSteer: A Full-Stack System Towards Steerable Dexterous Manipulation from Egocentric Videos** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.09701) | — |
| 2026 | **Co-training with Ego-centric Video and Demonstration for Robot Navigation Task** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.01951) | — |
| 2026 |  🌟️ **Dexora: Open-source VLA for High-DoF Bimanual Dexterity** | [arXiv 2026.05](https://www.alphaxiv.org/abs/2605.18722) | [GitHub](https://github.com/dexoravla/Dexora) |
| 2026 | **Hand-in-the-Loop: Improving VLA Policies for Dexterous Manipulation via Seamless Hand-Arm Intervention** | [arXiv 2026.05](https://www.alphaxiv.org/abs/2605.15157) | — |
| 2026 | **Cross-Hand Latent Representation for Vision-Language-Action Models** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.10158) | — |
| 2026 | **DexHiL: A Human-in-the-Loop Framework for Vision-Language-Action Model Post-Training in Dexterous Manipulation** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.09121) | — |
| 2026 | **UniHM: Unified Dexterous Hand Manipulation with Vision Language Model** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.00732) | — |
| 2026 | 🌟️ **UniDex: A Robot Foundation Suite for Universal Dexterous Hand Control from Egocentric Human Videos** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.22264) | [GitHub](https://github.com/unidex-ai/UniDex) |
| 2026 | **EgoScale: Scaling Dexterous Manipulation with Diverse Egocentric Human Data** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.16710) | — |
| 2026 | **InternVLA-A1: Unifying Understanding, Generation and Action for Robotic Manipulation** | [arXiv 2026.01](https://www.alphaxiv.org/abs/2601.02456) | — |
| 2026 | **EgoHumanoid: Unlocking In-the-Wild Loco-Manipulation with Robot-Free Egocentric Demonstration** | [GitHub](https://github.com/OpenDriveLab/EgoHumanoid) | [GitHub](https://github.com/OpenDriveLab/EgoHumanoid) |
| 2025 | **GR-Dexter Technical Report** | [arXiv 2025.12](https://www.alphaxiv.org/abs/2512.24210) | — |
| 2025 | **Scalable Vision-Language-Action Model Pretraining for Robotic Manipulation with Real-Life Human Activity Videos** | [arXiv 2025.10](https://www.alphaxiv.org/abs/2510.21571) | [GitHub](https://github.com/microsoft/VITRA) |
| 2025 | **Being-H0: Vision-Language-Action Pretraining from Large-Scale Human Videos** | [arXiv 2025.07](https://www.alphaxiv.org/abs/2507.15597) | [GitHub](https://github.com/BeingBeyond/Being-H) |
| 2025 | **EgoVLA: Learning Vision-Language-Action Models from Egocentric Human Videos** | [arXiv 2025.07](https://www.alphaxiv.org/abs/2507.12440) | [GitHub](https://github.com/RchalYang/EgoVLA_Release) |
| 2024 | **Language Conditioned Multi-Finger Dexterous Manipulation Enabled by Physical Compliance and Switching of Controllers** | [arXiv 2024.10](https://www.alphaxiv.org/abs/2410.14022) | — |
|  |  |  | [Back to top ↑](#table-of-contents) |

### 2.4.6 World Model

| Year | Title | Paper | GitHub |
|:----------:|-------|-------|-------|
| 2026 | **Motus2: A Self-Evolving General World Model for Dexterous Manipulation** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.30237) | — |
| 2026 | **Do Robotic World Models Really Follow Actions? Diagnosing and Aligning Action-Conditioned Generation for Policy Learning** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.24885) | — |
| 2026 | **Dex4D: Task-Agnostic Point Track Policy for Sim-to-Real Dexterous Manipulation** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.15828) | [GitHub](https://github.com/Dex4D/Dex4D-Simulation) |
| 2026 | **Not All Actions Are Equal: Rethinking Conditioning for Dexterous World Model** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.27325) | — |
| 2026 | **Ego-centric World Model** | [Paper](https://egowm.github.io/) | [GitHub](https://github.com/miccooper9/egowm) |
| 2025 | **Dexterous World Models** | [arXiv 2025.12](https://www.alphaxiv.org/abs/2512.17907) | [GitHub](https://github.com/snuvclab/dwm) |
| 2024 | **DexSim2Real²: Building Explicit World Model for Precise Articulated Object Dexterous Manipulation** | [arXiv 2024.09](https://www.alphaxiv.org/pdf/2409.08750v2) | [GitHub](https://github.com/jiangtaoran/DexSim2Real2) |
| 2019 | 🌟️ **Deep Dynamics Models for Learning Dexterous Manipulation** | [arXiv 2019.09](https://www.alphaxiv.org/abs/1909.11652) | [GitHub](https://github.com/google-research/pddm) |
|  |  |  | [Back to top ↑](#table-of-contents) |

## 2.5 Dexterous Tactile/Deformable Manipulation

### Surveys

| Year | Title | Paper | GitHub |
|:----------:|-------|-------|-------|
| Ongoing | **Awesome Touch** | — | [GitHub](https://github.com/linchangyi1/Awesome-Touch) |
| Ongoing | **Awesome Force/Tactile VLA** | — | [GitHub](https://github.com/OpenHelix-Team/Awesome-Force-Tactile-VLA) |
https://github.com/jack-sherman01/Awesome-Learning4Safe-Contact-rich-tasks
|  |  |  | [Back to top ↑](#table-of-contents) |

### 2.5.1 Tactile

| Year | Title | Paper | GitHub |
|:----------:|-------|-------|-------|
| 2026 | **Fast Touch Processing via Tactile Token Pruning** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.40345) | [GitHub](https://github.com/lasr-lab/tactile-token-pruning) |
| 2026 | **A 28nm Tactile-to-Control Processor Enabling 4.6-ms, 1.4-mJ/Loop Agile Reaction for Scalable Dexterous-Hand Sensing** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.40755) | — |
| 2026 | **Adaptive Manipulation Potential and Haptic Estimation for Tool-Mediated Interaction** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.10352) | — |
| 2026 | **OpenViTac: Learning and Benchmarking Visuo-Tactile Policies in a Unified Sim-and-Real Framework** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.10384) | — |
| 2026 | **TacPAC: Tactile Prediction and Real-Time Action Correction in World-Action Models for Contact-Rich Manipulation** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.05266) | [GitHub](https://github.com/LogosRoboticsGroup/TacPAC) |
| 2026 | **$\mathcal{N}_0$-Foundation: Towards the Age of Tactile Intelligence** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.29601) | [GitHub](https://github.com/neoteai/N0-Foundation) |
| 2026 | **VISTA: Visually Inferred Spatial ConTact Attention for Contact-Rich Manipulation** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.25872) | — |
| 2026 | **TacForcing: Streaming Action Generation with Execution-Time Tactile Feedback** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.25798) | [GitHub](https://github.com/88runaway/tacforcing) |
| 2026 | **ViTacPhys: Physical Property-Aware Grasping from Human Visual-Tactile Demonstrations** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.21355) | — |
| 2026 | **HiTac-WAM: A Hierarchical Tactile World Action Model for Contact-Rich Robot Manipulation** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.19574) | — |
| 2026 | **SoftVTBench: A Deformation-Aware Visuo-Tactile Dataset and Benchmark for Deformable-Object Manipulation** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.18701) | [GitHub](https://github.com/TuojingAI/SoftVTBench) |
| 2026 | **Tactile Sim2Real without Tactile Simulation via Bottlenecked Latent Reconstruction** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.15897) | — |
| 2026 | **ViTaR: Visuo-Tactile Residual Adaptation for Foundation VLA Manipulation** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.15816) | [GitHub](https://github.com/ICR-Lab/ViTaR) |
| 2026 | **ReForce: Learning Force-aware Retargeting for Dexterous Manipulation** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.15560) | — |
| 2026 | **ViTacWorld: Scaling Visuo-Tactile WorldP Models for Contact-Rich Robot Manipulation** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.22530) | [GitHub](https://github.com/ViTacWorld/vitacworld.github.io) |
| 2026 | 🌟️ **N0-TWAM: A Tactile-Native World Action Model** | [arXiv 2026.07](https://research.neoteai.com/assets/n0-twam-paper.pdf) | [GitHub](https://github.com/neoteai/N0-TWAM) |
| 2026 | **TouchWorld: A Predictive and Reactive Tactile Foundation Model for Dexterous Manipulation** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.07287) | — |
| 2026 | **VT-WAM: Visual-Tactile World Action Model for Contact-Rich Manipulation** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.02503) | — |
| 2026 | **Human-Centric Transferable Tactile Pre-Training for Dexterous Robotic Manipulation** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.01067) | — |
| 2026 | **UniTacVLA: Unified Tactile Understanding and Prediction in Vision Language Action Models** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.31723) | — |
| 2026 | **ForceBand: Learning Forceful Manipulation with sEMG** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.26093) | [GitHub](https://github.com/Bottle101/ForceBand) |
| 2026 | **ContactWorld:What Matters in Vision-Tactile World Models for Contact-Rich Manipulation** | [arXiv 2026.06](https://www.alphaxiv.org/pdf/2606.13877) | [GitHub](https://github.com/PokuangZhou/ContactWorld) |
| 2026 | **NoContactNoWorries: Estimating Contact through Vision and Proprioception for In-Hand Dexterous Manipulation** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.24450) | — |
| 2026 | 🌟️ **T-Rex: Tactile-Reactive Dexterous Manipulation** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.17055) | — |
| 2026 | 🌟️ **FTP-1: A Generalist Foundation Tactile Policy Across Tactile Sensors for Contact-Rich Manipulation** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.13102) | [GitHub](https://github.com/michaelyuancb/ftp1-policy) |
| 2026 | **Dream-Tac: A Unified Tactile World Action Model for Contact-Rich Robot Manipulation** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.08737) | [GitHub](https://github.com/LYFCLOUDFAN/Dream-Tac) |
| 2026 | **FlexiTac: A Low-Cost, Open-Source, Scalable Tactile Sensing Solution for Robotic Systems** | [arXiv 2026.05](https://www.alphaxiv.org/abs/2605.28812) | [GitHub](https://github.com/FlexiTac/FlexiTac_Hardware_Repo) |
| 2026 | **Beyond Binary: Sim-to-Real Dexterous Manipulation with Physics-Grounded Contact Representation** | [arXiv 2026.04](https://www.alphaxiv.org/abs/2604.28156) | — |
| 2026 | **TAMEn: Tactile-Aware Manipulation Engine for Closed-Loop Data Collection in Contact-Rich Tasks** | [arXiv 2026.04](https://www.alphaxiv.org/pdf/2604.07335) | [GitHub](https://github.com/OpenDriveLab/TAMEn) |
| 2026 | **Feel Robot Feels: Tactile Feedback Array Glove for Dexterous Manipulation** | [arXiv 2026.03](https://www.alphaxiv.org/pdf/2603.28542) | [GitHub](https://github.com/InternRobotics/TAG) |
| 2026 | **TransDex: Pre-training Visuo-Tactile Policy with Point Cloud Reconstruction for Dexterous Manipulation of Transparent Objects** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.13869) | — |
| 2026 | **TacVLA: Contact-Aware Tactile Fusion for Robust Vision-Language-Action Manipulation** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.12665) | — |
| 2026 | **Tac2Real: Reliable and GPU Visuotactile Simulation for Online Reinforcement Learning and Zero-Shot Real-World Deployment** | [arXiv 2026.03](https://www.alphaxiv.org/pdf/2603.28475) | — |
| 2026 | **Contact-Grounded Policy: Dexterous Visuotactile Policy with Generative Contact Grounding** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.05687) | — |
| 2026 | 🌟️ **UniVTAC: A Unified Simulation Platform for Visuo-Tactile Manipulation Data Generation, Learning, and Benchmarking** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.10093) | [GitHub](https://github.com/univtac/UniVTAC) |
| 2026 | **DECO: Decoupled Multimodal Diffusion Transformer for Bimanual Dexterous Manipulation with a Plugin Tactile Adapter** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.05513) | [GitHub](https://github.com/BAAI-Humanoid/DECO) |
| 2026 | **DexTac: Learning Contact-aware Visuotactile Policies via Hand-by-hand Teaching** | [arXiv 2026.01](https://www.alphaxiv.org/abs/2601.21474) | — |
| 2026 | **Closing the Reality Gap: Zero-Shot Sim-to-Real Deployment for Dexterous Force-Based Grasping and Manipulation** | [arXiv 2026.01](https://www.alphaxiv.org/abs/2601.02778) | — |
| 2025 | **Learning to Feel the Future: DreamTacVLA for Contact-Rich Manipulation** | [arXiv 2025.12](https://www.alphaxiv.org/abs/2512.23864) | [GitHub](https://github.com/michaelyeah7/learning-to-feel-the-future) |
| 2025 | 🌟️ **Enhancing Tactile-based Reinforcement Learning for Robotic Control** | [arXiv 2025.10](https://www.alphaxiv.org/abs/2510.21609) | [GitHub](https://github.com/elle-miller/roto) |
| 2025 | 🌟️ **VT-Refine: Learning Bimanual Assembly with Visuo-Tactile Feedback via Simulation Fine-Tuning** | [arXiv 2025.10](https://www.alphaxiv.org/abs/2510.14930) | [GitHub](https://github.com/NVlabs/vt-refine) |
| 2025 | **DexSkin: High-Coverage Conformable Robotic Skin for Learning Contact-Rich Manipulation** | [arXiv 2025.09](https://www.alphaxiv.org/abs/2509.18830) | [GitHub](https://github.com/sdwistreich/dexskin) |
| 2025 | **FBI: Learning Dexterous In-hand Manipulation with Dynamic Visuotactile Shortcut Policy** | [arXiv 2025.08](https://www.alphaxiv.org/abs/2508.14441) | — |
| 2025 | **VLA-Touch: Enhancing Vision-Language-Action Models with Dual-Level Tactile Feedback** | [arXiv 2025.07](https://www.alphaxiv.org/abs/2507.17294) | [GitHub](https://github.com/jxbi1010/VLA-Touch) |
| 2025 | **Touch in the Wild: Learning Fine-Grained Manipulation with a Portable Visuo-Tactile Gripper** | [arXiv 2025.07](https://www.alphaxiv.org/abs/2507.15062) | [GitHub](https://github.com/YolandaXinyueZhu/touch_in_the_wild) |
| 2025 | **Tactile-VLA: Unlocking Vision-Language-Action Model's Physical Knowledge for Tactile Generalization** | [arXiv 2025.07](https://www.alphaxiv.org/abs/2507.09160) | — |
| 2025 | 🌟️ **ViTacFormer: Learning Cross-Modal Representation for Visuo-Tactile Dexterous Manipulation** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.15953) | [GitHub](https://github.com/RoboVerseOrg/ViTacFormer) |
| 2025 | **ForceVLA: Enhancing VLA Models with a Force-aware MoE for Contact-rich Manipulation** | [arXiv 2025.05](https://www.alphaxiv.org/pdf/2505.22159) | [GitHub](https://github.com/ft-robotic/ForceVLA) |
| 2025 | **Dexterous Contact-Rich Manipulation via the Contact Trust Region** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.02291) | — |
| 2025 | **Self-supervised perception for tactile skin covered dexterous hands** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.11420) | — |
| 2025 | **AnyTouch: Learning Unified Static-Dynamic Representation across Multiple Visuo-tactile Sensors** | [arXiv 2025.04](https://www.alphaxiv.org/pdf/2502.12191) | [GitHub](https://github.com/GeWu-Lab/AnyTouch) |
| 2025 | **PP-Tac: Paper Picking Using Tactile Feedback in Dexterous Robotic Hands** | [arXiv 2025.04](https://www.alphaxiv.org/abs/2504.16649) | — |
| 2025 | **Training Tactile Sensors to Learn Force Sensing from Each Other** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.01058) | [GitHub](https://github.com/Zhuochenn/GenForce_Code) |
| 2025 | **VTAO-BiManip: Masked Visual-Tactile-Action Pre-training with Object Understanding for Bimanual Dexterous Manipulation** | [arXiv 2025.01](https://www.alphaxiv.org/abs/2501.03606) | — |
| 2025 | **KineDex: Learning Tactile-Informed Visuomotor Policies via Kinesthetic Teaching for Dexterous Manipulation** | [Paper](https://proceedings.mlr.press/v305/zhang25l.html) | — |
| 2024 | 🌟️ **3D-ViTac: Learning Fine-Grained Manipulation with Visuo-Tactile Sensing** | [arXiv 2024.10](https://www.alphaxiv.org/abs/2410.24091) | [GitHub](https://github.com/NVlabs/vt-refine) |
| 2024 | **Just Add Force for Contact-Rich Robot Policies** | [arXiv 2024.10](https://www.alphaxiv.org/abs/2410.13124) | — |
| 2024 | **Canonical Representation and Force-Based Pretraining of 3D Tactile for Dexterous Visuo-Tactile Policy Learning** | [arXiv 2024.09](https://www.alphaxiv.org/abs/2409.17549) | [GitHub](https://github.com/tianhaowuhz/3dtacdex) |
| 2024 | **Learning a Shape-Conditioned Agent for Purely Tactile In-Hand Manipulation of Various Objects** | [arXiv 2024.07](https://www.alphaxiv.org/abs/2407.18834) | — |
| 2024 | **Learning In-Hand Translation Using Tactile Skin With Shear and Normal Force Sensing** | [arXiv 2024.07](https://www.alphaxiv.org/abs/2407.07885) | — |
| 2024 | 🌟️ **Learning Visuotactile Skills with Two Multifingered Hands** | [arXiv 2024.04](https://www.alphaxiv.org/abs/2404.16823) | [GitHub](https://github.com/ToruOwO/hato) |
| 2024 | **DexTouch: Learning to Seek and Manipulate Objects with Tactile Dexterity** | [arXiv 2024.01](https://www.alphaxiv.org/abs/2401.12496) | — |
| 2023 | **Neural feels with neural fields: Visuo-tactile perception for in-hand manipulation** | [arXiv 2023.12](https://www.alphaxiv.org/abs/2312.13469) | — |
| 2023 | **Sim2Real Bilevel Adaptation for Object Surface Classification using Vision-Based Tactile Sensors** | [arXiv 2023.11](https://www.alphaxiv.org/pdf/2311.01380) | [GitHub](https://github.com/hsp-iit/sim2real-surface-classification) |
| 2023 | **General In-Hand Object Rotation with Vision and Touch** | [arXiv 2023.09](https://www.alphaxiv.org/abs/2309.09979) | — |
|  |  |  | [Back to top ↑](#table-of-contents) |

### 2.5.2 Deformable

| Year | Title | Paper | GitHub |
|:----------:|-------|-------|-------|
| 2026 | **SoftVTBench: A Safety-Aware Visuo-Tactile Benchmark for Physically Constrained Robotic Manipulation of Deformable Objects** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.04234) | [GitHub](https://github.com/TuojingAI/SoftVTBench) |
| 2025 | **DexGarmentLab: Dexterous Garment Manipulation Environment with Generalizable Policy** | [arXiv 2025.11](https://www.alphaxiv.org/abs/2505.11032) | [GitHub](https://github.com/wayrise/DexGarmentLab) |
| 2024 | 🌟️ **GarmentLab: A Unified Simulation and Benchmark for Garment Manipulation** | [arXiv 2024.11](https://www.alphaxiv.org/abs/2411.01200) | [GitHub](https://github.com/GarmentLab/GarmentLab) |
| 2024 | **D-Cubed: Latent Diffusion Trajectory Optimisation for Dexterous Deformable Manipulation** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.12861) | — |
| 2023 | **DexDeform: Dexterous Deformable Object Manipulation with Human Demonstrations and Differentiable Physics** | [arXiv 2023.04](https://www.alphaxiv.org/abs/2304.03223) | [GitHub](https://github.com/sizhe-li/DexDeform) |
|  |  |  | [Back to top ↑](#table-of-contents) |
