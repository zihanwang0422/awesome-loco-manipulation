# 3. Locomotion

## Table of Contents

- [3.1 Blind Locomotion](#31-blind-locomotion)
- [3.2 Vision Locomotion](#32-vision-locomotion)
- [3.3 Navigation Locomotion](#33-navigation-locomotion)
- [3.4 Generalist Models / World Models Locomotion](#34-generalist-models--world-models-locomotion)
- [3.5 Cross-Embodied Locomotion](#35-cross-embodied-locomotion)
- [3.6 Multi-Agent Locomotion](#36-multi-agent-locomotion)

## 3.1 Blind Locomotion

| Year | Title | Paper | GitHub |
|:----:|-------|-------|--------|
| 2026 | **Toward Lunar Legged Robots: Field Deployment Lessons at LUNA** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.12276) | — |
| 2026 | **TactileStep: Sole Tactile Learning for Regulating Foot-Terrain Interaction in Humanoid Locomotion** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.28959) | [Project](https://tactilestep.github.io/) |
| 2026 | **Physics-Guided Biomechanical Gait Adaptation for Humanoid Locomotion on Extreme Sloped Terrains** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.07830) | — |
| 2026 | **Predictive Style Matching: Natural and Robust Humanoid Locomotion** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.07083) | [Project](https://simeon-ned.github.io/predictive-style-matching/)<br>[GitHub](https://github.com/simeon-ned/predictive-style-matching) |
| 2026 | **Bridging the Gap: Enabling Soft Actor Critic for High Performance Legged Locomotion** | [arXiv 2026.05](https://www.alphaxiv.org/abs/2605.24975) | [Project](https://sabagian.github.io/sac_release_project/)<br>[GitHub](https://github.com/leggedrobotics/rsl_rl_sac) |
| 2026 | **Task-Aware Actuator Parameter Allocation for Multibody Robots** | [Paper 2026.03](https://doi.org/10.1109/lra.2026.3674006) | [Project](https://mkakanov.github.io/actorob/)<br>[GitHub](https://github.com/SmbdOnceTldMe/actorob) |
| 2025 | **Contrastive Representation Learning for Robust Sim-to-Real Transfer of Adaptive Humanoid Locomotion** | [arXiv 2025.09](https://www.alphaxiv.org/abs/2509.12858) | [Project](https://lu-yidan.github.io/cra-loco/) |
| 2025 | **Towards bridging the gap: Systematic sim-to-real transfer for diverse legged robots** | [arXiv 2025.09](https://www.alphaxiv.org/abs/2509.06342) | [Project](https://pace.filipbjelonic.com/)<br>[GitHub](https://github.com/leggedrobotics/pace-sim2real) |
| 2026 | **WARL: Wrench-Augmented Reinforcement Learning for Task-Agnostic Learning in Legged Robots** | [arXiv 2026.07](https://www.alphaxiv.org/abs/2607.24036) | [Project](https://keitayoneda.github.io/kleiyn-warl/) |
| 2026 | **Mixture-of-Experts RL for Fault-Tolerant Legged Locomotion** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.25965) | [GitHub](https://github.com/iit-DLSLab/fault-locomotion-isaaclab) |
| 2026 | 🌟️🌟️ **FlashSAC: Fast and Stable Off-Policy Reinforcement Learning for High-Dimensional Robot Control** | [arXiv 2026.04](https://www.alphaxiv.org/abs/2604.04539) | [Project](https://holiday-robot.github.io/FlashSAC/)<br>[GitHub](https://github.com/Holiday-Robot/FlashSAC) |
| 2026 | **MUJICA: Multi-skill Unified Joint Integration of Control Architecture for Wheeled-Legged Robots** | [arXiv 2026.05](https://www.alphaxiv.org/abs/2605.13058) | — |
| 2026 | **Toward Reliable Sim-to-Real Predictability for MoE-based Robust Quadrupedal Locomotion** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.00678) | [Project](https://robogauge.github.io/complete/)<br>[GitHub](https://github.com/robogauge/code)<br>[GitHub](https://github.com/wty-yy/go2_rl_lab) |
| 2026 | **KiRAS: Keyframe Guided Self-Imitation for Robust and Adaptive Skill Learning in Quadruped Robots** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.15179) | — |
| 2026 | 🌟️ **Flow Policy Gradients for Robot Control** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.02481) | [Project](https://hongsukchoi.github.io/fpo-control/)<br>[GitHub](https://github.com/amazon-far/fpo-control) |
| 2025 | **PPL: Point Cloud Supervised Proprioceptive Locomotion Reinforcement Learning for Legged Robots in Crawl Spaces** | [arXiv 2025.08](https://www.alphaxiv.org/abs/2508.09950) | — |
| 2025 | **Learning Sim-to-Real Humanoid Locomotion in 15 Minutes** | [arXiv 2025.12](https://www.alphaxiv.org/abs/2512.01996) | [Project](https://younggyo.me/fastsac-humanoid/)<br>[GitHub](https://github.com/amazon-far/holosoma) |
| 2025 | **Constrained Style Learning from Imperfect Demonstrations under Task Optimality** | [arXiv 2025.07](https://www.alphaxiv.org/abs/2507.09371) | — |
| 2025 | 🌟️ **RSL-RL: A Learning Library for Robotics Research** | [arXiv 2025.09](https://www.alphaxiv.org/abs/2509.10771) | [Project](https://leggedrobotics.github.io/rsl_rl/)<br>[GitHub](https://github.com/leggedrobotics/rsl_rl) |
| 2025 | **Primal-Dual iLQR for GPU-Accelerated Learning and Control in Legged Robots** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.07823) | [GitHub](https://github.com/iit-DLSLab/mpx) |
| 2025 | **Quadrupedal Robot Skateboard Mounting via Reverse Curriculum Learning** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.06561) | [GitHub](https://github.com/dancher00/quadruped-skateboard-mounting) |
| 2025 | **Motion Priors Reimagined: Adapting Flat-Terrain Skills for Complex Quadruped Mobility** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.16084) | — |
| 2025 | **Divide, Discover, Deploy: Factorized Skill Learning with Symmetry and Style Priors** | [arXiv 2025.08](https://www.alphaxiv.org/abs/2508.19953) | [Project](https://leggedrobotics.github.io/d3-skill-discovery/)<br>[GitHub](https://github.com/leggedrobotics/d3-skill-discovery) |
| 2025 | **Unsupervised Skill Discovery as Exploration for Learning Agile Locomotion** | [arXiv 2025.08](https://www.alphaxiv.org/abs/2508.08982) | — |
| 2025 | **Discrete-Time Hybrid Automata Learning: Legged Locomotion Meets Skateboarding** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.01842) | [Project](https://umich-curly.github.io/DHAL/)<br>[GitHub](https://github.com/UMich-CURLY/DHAL) |
| 2024 | **GRAM: Generalization in Deep RL with a Robust Adaptation Module** | [arXiv 2024.12](https://www.alphaxiv.org/abs/2412.04323) | [GitHub](https://github.com/merlresearch/gram) |
| 2024 | **Adaptive Non-linear Centroidal MPC with Stability Guarantees for Robust Locomotion of Legged Robots** | [arXiv 2024.09](https://www.alphaxiv.org/abs/2409.01144) | [GitHub](https://github.com/iit-DLSLab/Quadruped-PyMPC) |
| 2024 | **Spatio-Temporal Motion Retargeting for Quadruped Robots** | [arXiv 2024.04](https://www.alphaxiv.org/abs/2404.11557) | [Project](https://taerimyoon.me/Spatio-Temporal-Motion-Retargeting-for-Quadruped-Robots/) |
| 2025 | 🌟️ **FastTD3: Simple, Fast, and Capable Reinforcement Learning for Humanoid Control** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.22642) | [Project](https://younggyo.me/fast_td3/)<br>[GitHub](https://github.com/younggyoseo/FastTD3) |
| 2025 | **MoE-Loco: Mixture of Experts for Multitask Locomotion** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.08564) | [GitHub](https://github.com/hrh6666/MoE-Loco) |
| 2025 | **Sampling-Based System Identification with Active Exploration for Legged Robot Sim2Real Learning** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.14266) | [Project](https://lecar-lab.github.io/spi-active_/)<br>[GitHub](https://github.com/LeCAR-Lab/SPI-Active) |
| 2025 | **FACET: Force-Adaptive Control via Impedance Reference Tracking for Legged Robots** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.06883) | [Project](https://facet.pages.dev/) |
| 2025 | **SATA: Safe and Adaptive Torque-Based Locomotion Policies Inspired by Animal Learning** | [arXiv 2025.02](https://www.alphaxiv.org/abs/2502.12674) | [GitHub](https://github.com/marmotlab/SATA) |
| 2024 | **On the Benefits of GPU Sample-Based Stochastic Predictive Controllers for Legged Locomotion** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.11383) | [GitHub](https://github.com/iit-DLSLab/Quadruped-PyMPC) |
| 2024 | **Accelerating Model Predictive Control for Legged Robots through Distributed Optimization** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.11742) | [Project](https://sites.google.com/view/dwmpc/home)<br>[GitHub](https://github.com/iit-DLSLab/DWMPC) |
| 2024 | **Integrating model-based footstep planning with model-free reinforcement learning for dynamic legged locomotion** | [Paper 2024](https://ieeexplore.ieee.org/abstract/document/10801468) | [GitHub](https://github.com/hojae-io/ModelBasedFootstepPlanning-IROS2024) |
| 2023 | **Generalized Animal Imitator: Agile Locomotion with Versatile Motion Prior** | [arXiv 2023.10](https://www.alphaxiv.org/abs/2310.01408) | [Project](https://rchalyang.github.io/VIM/) |
| 2025 | **Robust Humanoid Walking on Compliant and Uneven Terrain with Deep Reinforcement Learning** | [arXiv 2025.04](https://www.alphaxiv.org/abs/2504.13619) | [GitHub](https://github.com/rohanpsingh/LearningHumanoidWalking) |
| 2024 | **Morphological Symmetries in Robotics** | [arXiv 2024.02](https://www.alphaxiv.org/abs/2402.15552) | [Project](https://danfoa.github.io/MorphoSymm/)<br>[GitHub](https://github.com/Danfoa/MorphoSymm) |
| 2024 | **Leveraging Symmetry in RL-based Legged Locomotion Control** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.17320) | — |
| 2025 | **Continuous Control of Diverse Skills in Quadruped Robots Without Complete Expert Datasets** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.03476) | — |
| 2025 | **Humanoid Whole-Body Locomotion on Narrow Terrain via Dynamic Balance and Reinforcement Learning** | [arXiv 2025.02](https://www.alphaxiv.org/abs/2502.17219) | [Project](https://whole-body-loco.github.io) |
| 2024 | **RobotKeyframing: Learning Locomotion with High-Level Objectives via Mixture of Dense and Sparse Rewards** | [arXiv 2024.07](https://www.alphaxiv.org/abs/2407.11562) | — |
| 2024 | 🌟️ **Learning Smooth Humanoid Locomotion through Lipschitz-Constrained Policies** | [arXiv 2024.10](https://www.alphaxiv.org/abs/2410.11825) | [Project](https://lipschitz-constrained-policy.github.io)<br>[GitHub](https://github.com/zixuan417/smooth-humanoid-locomotion) |
| 2024 | **SLR: Learning Quadruped Locomotion without Privileged Information** | [arXiv 2024.06](https://www.alphaxiv.org/abs/2406.04835) | [Project](https://11chens.github.io/SLR/)<br>[GitHub](https://github.com/11chens/SLR-master) |
| 2024 | **Learning Quadruped Locomotion Using Differentiable Simulation** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.14864) | — |
| 2024 | **Learning Humanoid Locomotion over Challenging Terrain** | [arXiv 2024.10](https://www.alphaxiv.org/abs/2410.03654) | [Project](https://humanoid-challenging-terrain.github.io) |
| 2024 | 🌟️ **Stage-Wise Reward Shaping for Acrobatic Robots: A Constrained Multi-Objective Reinforcement Learning Approach** | [arXiv 2024.09](https://www.alphaxiv.org/abs/2409.15755) | [GitHub](https://github.com/rllab-snu/Stage-Wise-CMORL) |
| 2024 | **OGMP: Oracle Guided Multi-mode Policies for Agile and Versatile Robot Control** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.04205) | [MuJoCo](https://github.com/DRCL-USC/ogmp)<br>[Isaac](https://github.com/DRCL-USC/ogmp_isaac) |
| 2024 | **CTS: Concurrent Teacher-Student Reinforcement Learning for Legged Locomotion** | [arXiv 2024.05](https://www.alphaxiv.org/abs/2405.10830) | [Project](https://clearlab-sustech.github.io/concurrentTS/) |
| 2024 | **Reinforcement Learning for Versatile, Dynamic, and Robust Bipedal Locomotion Control** | [arXiv 2024.01](https://www.alphaxiv.org/abs/2401.16889) | [GitHub](https://github.com/z-taylcr7/Adaptivity) |
| 2024 | 🌟️ **Berkeley Humanoid: A Research Platform for Learning-based Control** | [arXiv 2024.07](https://www.alphaxiv.org/abs/2407.21781) | [Project](https://berkeley-humanoid.com)<br>[Hardware](https://github.com/HybridRobotics/Berkeley-Humanoid-Lite)<br>[Train](https://github.com/HybridRobotics/isaac_berkeley_humanoid) |
| 2023 | **Not Only Rewards But Also Constraints: Applications on Legged Robot Locomotion** | [arXiv 2023.08](https://www.alphaxiv.org/abs/2308.12517) | — |
| 2023 | 🌟️ **Lifelike Agility and Play in Quadrupedal Robots using Reinforcement Learning and Generative Pre-trained Models** | [arXiv 2023.08](https://www.alphaxiv.org/abs/2308.15143) | [Project](https://tencent-roboticsx.github.io/lifelike-agility-and-play/)<br>[GitHub](https://github.com/Tencent-RoboticsX/lifelike-agility-and-play) |
| 2024 | **Learning Bipedal Walking on a Quadruped Robot via Adversarial Motion Priors** | [arXiv 2024.07](https://www.alphaxiv.org/abs/2407.02282) | — |
| 2024 | **Learning H-Infinity Locomotion Control** | [arXiv 2024.04](https://www.alphaxiv.org/abs/2404.14405) | [Project](https://junfenglong.com/HINF/)<br>[GitHub](https://github.com/Sage-PhysicalAI/HIMLoco) |
| 2024 | **DrEureka: Language Model Guided Sim-To-Real Transfer** | [arXiv 2024.06](https://www.alphaxiv.org/abs/2406.01967) | [Project](https://eureka-research.github.io/dr-eureka/)<br>[GitHub](https://github.com/eureka-research/DrEureka) |
| 2024 | 🌟️ **Humanoid-Gym: Reinforcement Learning for Humanoid Robot with Zero-Shot Sim2Real Transfer** | [arXiv 2024.04](https://www.alphaxiv.org/abs/2404.05695) | [Project](https://sites.google.com/view/humanoid-gym/)<br>[GitHub](https://github.com/roboterax/humanoid-gym) |
| 2023 | **Learning Risk-Aware Quadrupedal Locomotion using Distributional Reinforcement Learning** | [arXiv 2023.09](https://www.alphaxiv.org/abs/2309.14246) | [Project](https://sites.google.com/leggedrobotics.com/risk-aware-locomotion) |
| 2024 | **Symmetry Considerations for Learning Task Symmetric Robot Policies** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.04359) | — |
| 2024 | **Dexterous Legged Locomotion in Confined 3D Spaces with Reinforcement Learning** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.03848) | — |
| 2023 | **Learning Agile Bipedal Motions on a Quadrupedal Robot** | [arXiv 2023.11](https://www.alphaxiv.org/abs/2311.05818) | [Project](https://sites.google.com/view/bipedal-motions-quadruped)<br>[GitHub](https://github.com/IrisLi17/legged_stand_dance) |
| 2024 | **FLD: Fourier Latent Dynamics for Structured Motion Representation and Learning** | [arXiv 2024.02](https://www.alphaxiv.org/abs/2402.13820) | [Project](https://sites.google.com/view/iclr2024-fld/home)<br>[GitHub](https://github.com/mit-biomimetics/fld) |
| 2024 | **Reinforcement Learning for Blind Stair Climbing with Legged and Wheeled-Legged Robots** | [arXiv 2024.02](https://www.alphaxiv.org/abs/2402.06143) | — |
| 2023 | 🌟️ **Hybrid Internal Model: Learning Agile Legged Locomotion with Simulated Robot Response** | [arXiv 2023.12](https://www.alphaxiv.org/abs/2312.11460) | [Project](https://junfenglong.com/HIMLoco/)<br>[GitHub](https://github.com/InternRobotics/HIMLoco)<br>[go2w](https://github.com/TrackinBIT/HIMLoco-for-Go2W) |
| 2023 | **Real-World Humanoid Locomotion with Reinforcement Learning** | [arXiv 2023.03](https://www.alphaxiv.org/abs/2303.03381) | [Project](https://learning-humanoid-locomotion.github.io) |
| 2023 | **LocoMuJoCo: A Comprehensive Imitation Learning Benchmark for Locomotion** | [arXiv 2023.11](https://www.alphaxiv.org/abs/2311.02496) | [Project](https://loco-mujoco.readthedocs.io/en/latest/)<br>[GitHub](https://github.com/robfiras/loco-mujoco) |
| 2023 | **Grow Your Limits: Continuous Improvement with Real-World RL for Robotic Locomotion** | [arXiv 2023.10](https://www.alphaxiv.org/abs/2310.17634) | [Project](https://sites.google.com/berkeley.edu/aprl)<br>[GitHub](https://github.com/realquantumcookie/APRL) |
| 2023 | **Guardians as You Fall: Active Mode Transition for Safe Falling** | [arXiv 2023.10](https://www.alphaxiv.org/abs/2310.04828) | [Project](https://sites.google.com/view/guardians-as-you-fall/)<br>[GitHub](https://github.com/ykwang20/Guardians_as_You_Fall) |
| 2023 | **Learning Robust, Agile, Natural Legged Locomotion Skills in the Wild** | [arXiv 2023.04](https://www.alphaxiv.org/abs/2304.10888) | — |
| 2023 | **Learning Bipedal Walking for Humanoids with Current Feedback** | [arXiv 2023.03](https://www.alphaxiv.org/abs/2303.03724) | — |
| 2023 | **Learning Multiple Gaits within Latent Space for Quadruped Robots** | [arXiv 2023.08](https://www.alphaxiv.org/abs/2308.03014) | — |
| 2022 | **VAE-Loco: Versatile Quadruped Locomotion by Learning a Disentangled Gait Representation** | [arXiv 2022.05](https://www.alphaxiv.org/abs/2205.01179) | — |
| 2023 | **On discrete symmetries of robotics systems: A group-theoretic and data-driven analysis** | [arXiv 2023.02](https://www.alphaxiv.org/abs/2302.10433) | — |
| 2023 | **DeepTransition: Viability Leads to the Emergence of Gait Transitions in Learning Anticipatory Quadrupedal Locomotion Skills** | [arXiv 2023.06](https://www.alphaxiv.org/abs/2306.07419) | — |
| 2023 | **Learning and Adapting Agile Locomotion Skills by Transferring Experience** | [arXiv 2023.04](https://www.alphaxiv.org/abs/2304.09834) | — |
| 2022 | **Sim-to-Real Transfer for Quadrupedal Locomotion via Terrain Transformer** | [arXiv 2022.12](https://www.alphaxiv.org/abs/2212.07740) | — |
| 2023 | 🌟️ **DreamWaQ: Learning Robust Quadrupedal Locomotion With Implicit Terrain Imagination via Deep Reinforcement Learning** | [arXiv 2023.01](https://www.alphaxiv.org/abs/2301.10602) | [go1](https://github.com/Manaro-Alpha/DreamWaQ)<br>[go2w](https://github.com/yusongmin1/Dreamwaq)<br>[g1](https://github.com/liuyufei-nubot/HumanoidDreamWaq)<br>[g1](https://github.com/liuyufei-nubot/G1DWAQ_Lab)<br>[go2w](https://github.com/ShengqianChen/DreamWaQ_Go2W) |
| 2022 | **Versatile Skill Control via Self-supervised Adversarial Imitation of Unlabeled Mixed Motions** | [arXiv 2022.09](https://www.alphaxiv.org/abs/2209.07899) | [GitHub](https://github.com/martius-lab/cassi) |
| 2022 | **Walk These Ways: Tuning Robot Control for Generalization with Multiplicity of Behavior** | [arXiv 2022.12](https://www.alphaxiv.org/abs/2212.03238) | [Project](https://gmargo11.github.io/walk-these-ways/)<br>[GitHub](https://github.com/Improbable-AI/walk-these-ways) |
| 2022 | **Learning Agile Skills via Adversarial Imitation of Rough Partial Demonstrations** | [arXiv 2022.06](https://www.alphaxiv.org/abs/2206.11693) | [GitHub](https://github.com/martius-lab/wasabi) |
| 2022 | **Quad-SDK: Full Stack Software Framework for Agile Quadrupedal Locomotion** | [Paper 2022](https://www.andrew.cmu.edu/user/amj1/papers/QuadSDK_IROS23_Update.pdf) | [GitHub](https://github.com/robomechanics/quad-sdk) |
| 2021 | 🌟️ **Learning to Walk in Minutes Using Massively Parallel Deep Reinforcement Learning** | [arXiv 2021.09](https://www.alphaxiv.org/abs/2109.11978) | [Project](https://leggedrobotics.github.io/legged_gym/)<br>[GitHub](https://github.com/leggedrobotics/legged_gym) |
| 2022 | 🌟️ **A Walk in the Park: Learning to Walk in 20 Minutes With Model-Free Reinforcement Learning** | [arXiv 2022.08](https://www.alphaxiv.org/abs/2208.07860) | [GitHub](https://github.com/ikostrikov/walk_in_the_park) |
| 2022 | **Rapid Locomotion via Reinforcement Learning** | [arXiv 2022.05](https://www.alphaxiv.org/abs/2205.02824) | [GitHub](https://github.com/Improbable-AI/rapid-locomotion-rl) |
| 2022 | 🌟️🌟️ **Adversarial Motion Priors Make Good Substitutes for Complex Reward Functions** | [arXiv 2022.03](https://www.alphaxiv.org/abs/2203.15103) | [GitHub](https://github.com/Alescontrela/AMP_for_hardware)<br>[go2](https://github.com/ak1raljl/amp_go2) |
| 2022 | **Advanced Skills through Multiple Adversarial Motion Priors in Reinforcement Learning** | [arXiv 2022.03](https://www.alphaxiv.org/abs/2203.14912) | — |
| 2021 | **Legged Robots that Keep on Learning: Fine-Tuning Locomotion Policies in the Real World** | [arXiv 2021.10](https://www.alphaxiv.org/abs/2110.05457) | [GitHub](https://github.com/lauramsmith/fine-tuning-locomotion) |
| 2021 | **Fast Contact-Implicit Model-Predictive Control** | [arXiv 2021.07](https://www.alphaxiv.org/abs/2107.05616) | [GitHub](https://github.com/dojo-sim/ContactImplicitMPC.jl) |
| 2021 | 🌟️ **RMA: Rapid Motor Adaptation for Legged Robots** | [arXiv 2021.07](https://www.alphaxiv.org/abs/2107.04034) | [Project](https://ashish-kmr.github.io/rma-legged-robots/)<br>[GitHub](https://github.com/antonilo/rl_locomotion)<br>[GitHub](https://github.com/Manaro-Alpha/legged_gym_RMA) |
| 2021 | **Legged Robot State Estimation using Invariant Kalman Filtering and Learned Contact Events** | [Paper 2021](https://openreview.net/forum?id=yt3tDB67lc5) | [GitHub](https://github.com/UMich-CURLY/deep-contact-estimator) |
| 2020 | **Learning a Contact-Adaptive Controller for Robust, Efficient Legged Locomotion** | [arXiv 2020.09](https://www.alphaxiv.org/abs/2009.10019) | — |
| 2020 | 🌟️ **Learning Quadrupedal Locomotion over Challenging Terrain** | [arXiv 2020.10](https://www.alphaxiv.org/abs/2010.11251) | [Project](https://leggedrobotics.github.io/rl-blindloco/)<br>[GitHub](https://github.com/leggedrobotics/learning_quadrupedal_locomotion_over_challenging_terrain_supplementary) |
| 2020 | 🌟️ **Learning Agile Robotic Locomotion Skills by Imitating Animals** | [arXiv 2020.04](https://www.alphaxiv.org/abs/2004.00784) | [Project](https://xbpeng.github.io/projects/Robotic_Imitation/index.html)<br>[GitHub](https://github.com/erwincoumans/motion_imitation) |
| 2019 | **Data Efficient Reinforcement Learning for Legged Robots** | [arXiv 2019.07](https://www.alphaxiv.org/abs/1907.03613) | — |
| 2019 | **Sim-to-Real Transfer for Biped Locomotion** | [arXiv 2019.03](https://www.alphaxiv.org/abs/1903.01390) | — |
| 2018 | 🌟️ **Learning to Walk via Deep Reinforcement Learning** | [arXiv 2018.12](https://www.alphaxiv.org/abs/1812.11103) | — |
| 2019 | 🌟️ **Learning agile and dynamic motor skills for legged robots** | [arXiv 2019.01](https://www.alphaxiv.org/abs/1901.08652) | [GitHub](https://github.com/junja94/anymal_science_robotics_supplementary) |
| 2018 | **Sim-to-Real: Learning Agile Locomotion For Quadruped Robots** | [arXiv 2018.04](https://www.alphaxiv.org/abs/1804.10332) | — |
| 2018 | **Learning Symmetric and Low-energy Locomotion** | [arXiv 2018.01](https://www.alphaxiv.org/abs/1801.08093) | — |
| 2018 | **Gait and Trajectory Optimization for Legged Systems through Phase-based End-Effector Parameterization** | [Paper 2018](https://ieeexplore.ieee.org/document/8283570) | [GitHub](https://github.com/ethz-adrl/towr) |
| 2016 | **Free Gait – An Architecture for the Versatile Control of Legged Robots** | [Paper 2016.11](https://doi.org/10.1109/humanoids.2016.7803401) | [GitHub](https://github.com/leggedrobotics/free_gait) |
|  |  |  | [Back to top ↑](#table-of-contents) |

## 3.2 Vision Locomotion

论文已整合至 [6.3 Real2Sim & Parkour](README.md#63-real2sim--parkour)：

- [6.3.1 Elevation Map Locomotion](README.md#631-elevation-map-locomotion)
- [6.3.2 Depth Locomotion](README.md#632-depth-locomotion)
- [6.3.3 Parkour](README.md#633-parkour)
- [6.3.4 Real2Sim](README.md#634-real2sim)

## 3.3 Navigation Locomotion

| Year | Title | Paper | GitHub |
|:----:|-------|-------|--------|
| 2026 | **LoNG: Learning Unified Humanoid Locomotion, Navigation, and Gaze** | [arXiv 2026.12](https://www.alphaxiv.org/abs/2612.15247) | — |
| 2026 | **E2DRL: End-to-End Differentiable Reinforcement Learning for 3D Obstacle Avoidance in Quadruped Robots** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.19627) | — |
| 2026 | **ASENA: Self-evolving Agents for Embodied Navigation** | [arXiv 2026.09](https://www.alphaxiv.org/abs/2609.39207) | [Project](https://research.nvidia.com/labs/gear/asena/) |
| 2026 | **LightNav-0: Eliciting VLM Spatial Intelligence for Generalist Embodied Navigation** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.30935) | [GitHub](https://github.com/lightorigins/LightNav-0) |
| 2026 | **Scaffolding Foundation Models into Physical-World Agents Pushes the Frontier of Long-Horizon Navigation** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.30396) | — |
| 2026 | **TONAV: Task-Oriented Navigation and Action-Velocity Chunk Learning for Articulated Object Quadrupedal Mobile Manipulation** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.22296) | [Project](https://haochen611.github.io/TONAV/) |
| 2026 | **Robot-Body-Aware Traversal Risk Graph Planning for Wheeled-Legged Robots in Complex Terrain** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.16433) | [GitHub](https://github.com/ZhiqiaoGuo/RB-TRG) |
| 2026 | **HumanoidVLN: A Physics-Grounded Simulator and Benchmark for Vision-Language Navigation Across Diverse Humanoid Embodiments** | [arXiv 2026.08](https://www.alphaxiv.org/abs/2608.12860) | [Project](https://humanoid-vln.github.io) |
| 2026 | **SCAN-Planner: Spatial Collision-Aware Local Planning for Route-Guided Long-Range Quadruped Navigation** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.19555) | [Project](https://wuyi2121.github.io/SCAN-Planner/)<br>[GitHub](https://github.com/wuyi2121/SCAN-Planner) |
| 2026 | **IR-SIM: A Lightweight Declarative Simulator for Navigation Learning and Benchmarking** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.08729) | [Project](https://ir-sim.github.io/)<br>[GitHub](https://github.com/hanruihua/ir-sim) |
| 2026 | **HoloAgent-0: A Unified Embodied Agent Framework with 3D Spatial Memory** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.23565) | [Project](https://horizonrobotics.github.io/robot_lab/holoagent/)<br>[GitHub](https://github.com/HorizonRobotics/HoloAgent) |
| 2026 | **GuideWalk: Learning Unified Autonomous Navigation and Locomotion for Humanoid Robots across Versatile Terrains** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.10449) | [Project](https://guide-walk.github.io/GuideWalk/) |
| 2026 | **Elevator-LIO: Robust LiDAR-Inertial Odometry for Multi-Floor Navigation under Elevator-Induced Non-Inertial Motion** | [arXiv 2026.05](https://www.alphaxiv.org/abs/2605.24495) | [GitHub](https://github.com/xiaofan4122/Elevator-LIO) |
| 2026 | **A Proprioceptive-Only Benchmark for Quadruped State Estimation: ATE, RPE, and Runtime Trade-offs Between Filters and Smoothers** | [arXiv 2026.05](https://www.alphaxiv.org/abs/2605.11674) | [GitHub](https://github.com/iit-DLSLab/state_estimation_benchmark) |
| 2026 | **Terrain Consistent Reference-Guided RL for Humanoid Navigation Autonomy** | [arXiv 2026.05](https://www.alphaxiv.org/abs/2605.15517) | — |
| 2026 | **DreamFlow: Local Navigation Beyond Observation via Conditional Flow Matching in the Latent Space** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.02976) | [Project](https://dreamflow-icra.github.io) |
| 2026 | **SEA-Nav: Efficient Policy Learning for Safe and Agile Quadruped Navigation in Cluttered Environments** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.09460) | [Project](https://11chens.github.io/sea-nav/)<br>[GitHub](https://github.com/11chens/SEA-Nav-Code) |
| 2026 | **Reinforcement Learning for Active Perception in Autonomous Navigation** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.01266) | [GitHub](https://github.com/ntnu-arl/active-perception-RL-navigation) |
| 2026 | **GrandTour: A Legged Robotics Dataset in the Wild for Multi-Modal Perception and State Estimation** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.18164) | [Project](https://grand-tour.leggedrobotics.com)<br>[GitHub](https://github.com/leggedrobotics/grand_tour_box)<br>[GitHub](https://github.com/leggedrobotics/grand_tour_dataset) |
| 2026 | **Contact-Anchored Proprioceptive Odometry for Legged and Wheel-Legged Robots** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.17393) | [GitHub](https://github.com/ShineMinxing/CAPO-LeggedRobotOdometry) |
| 2026 | **FocusNav: Spatial Selective Attention with Waypoint Guidance for Humanoid Local Navigation** | [arXiv 2026.01](https://www.alphaxiv.org/abs/2601.12790) | — |
| 2025 | **SimWorld: An Open-ended Realistic Simulator for Autonomous Agents in Physical and Social Worlds** | [arXiv 2025.12](https://www.alphaxiv.org/abs/2512.01078) | [Project](https://simworld.org/)<br>[GitHub](https://github.com/SimWorld-AI/SimWorld) |
| 2025 | **REASAN: Learning Reactive Safe Navigation for Legged Robots** | [arXiv 2025.12](https://www.alphaxiv.org/abs/2512.09537) | [Project](https://asig-x.github.io/reasan_web/)<br>[GitHub](https://github.com/ASIG-X/REASAN) |
| 2025 | **Towards Physically Executable 3D Gaussian for Embodied Navigation** | [arXiv 2025.10](https://www.alphaxiv.org/abs/2510.21307) | [Project](https://sage-3d.github.io/)<br>[GitHub](https://github.com/Galery23/SAGE-3D_Official) |
| 2025 | **OceanGym: A Benchmark Environment for Underwater Embodied Agents** | [arXiv 2025.09](https://www.alphaxiv.org/abs/2509.26536) | [GitHub](https://github.com/OceanGPT/OceanGym) |
| 2025 | **JanusVLN: Decoupling Semantics and Spatiality with Dual Implicit Memory for Vision-Language Navigation** | [arXiv 2025.09](https://www.alphaxiv.org/abs/2509.22548) | [Project](https://miv-xjtu.github.io/JanusVLN.github.io/)<br>[GitHub](https://github.com/MIV-XJTU/JanusVLN) |
| 2026 | **UEREBot: Learning Safe Quadrupedal Locomotion under Unstructured Environments and High-Speed Dynamic Obstacles** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.07363) | [Project](https://uerebot-2026.github.io/) |
| 2026 | **Large-Scale Autonomous Gas Monitoring for Volcanic Environments: A Legged Robot on Mount Etna** | [arXiv 2026.01](https://www.alphaxiv.org/abs/2601.07362) | — |
| 2026 | **Collision-Free Humanoid Traversal in Cluttered Indoor Scenes** | [arXiv 2026.01](https://www.alphaxiv.org/abs/2601.16035) | [Project](https://axian12138.github.io/CAT/)<br>[GitHub](https://github.com/GalaxyGeneralRobotics/Click-and-Traverse) |
| 2025 | **AutoOdom: Learning Auto-regressive Proprioceptive Odometry for Legged Locomotion** | [arXiv 2025.11](https://www.alphaxiv.org/abs/2511.18857) | — |
| 2025 | **InEKFormer: A Hybrid State Estimator for Humanoid Robots** | [arXiv 2025.11](https://www.alphaxiv.org/abs/2511.16306) | — |
| 2025 | **Move to Understand a 3D Scene: Bridging Visual Grounding and Exploration for Efficient and Versatile Embodied Navigation** | [arXiv 2025.07](https://www.alphaxiv.org/abs/2507.04047) | [Project](https://mtu3d.github.io/)<br>[GitHub](https://github.com/MTU3D/MTU3D) |
| 2025 | **cuVSLAM: CUDA accelerated visual odometry and mapping** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.04359) | [Project](https://nvidia-isaac.github.io/cuVSLAM/cpp/)<br>[GitHub](https://github.com/nvidia-isaac/cuVSLAM) |
| 2025 | **TrackVLA: Embodied Visual Tracking in the Wild** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.23189) | [GitHub](https://github.com/ShaoanWang/TrackVLA) |
| 2025 | **Reinforcement Learning for Ballbot Navigation in Uneven Terrain** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.18417) | [GitHub](https://github.com/salehiac/OpenBallBot-RL) |
| 2025 | **NavDP: Learning Sim-to-Real Navigation Diffusion Policy with Privileged Information Guidance** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.08712) | [GitHub](https://github.com/Sage-PhysicalAI/NavDP) |
| 2025 | **Let Humanoids Hike! Integrative Skill Development on Complex Trails** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.06218) | [Project](https://lego-h-humanoidrobothiking.github.io/) |
| 2025 | **Holistic Fusion: Task- and Setup-Agnostic Robot Localization and State Estimation with Factor Graphs** | [arXiv 2025.04](https://www.alphaxiv.org/abs/2504.06479) | [Project](https://leggedrobotics.github.io/holistic_fusion/)<br>[GitHub](https://github.com/leggedrobotics/holistic_fusion) |
| 2025 | **UniGoal: Towards Universal Zero-shot Goal-oriented Navigation** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.10630) | [Project](https://bagh2178.github.io/UniGoal/)<br>[GitHub](https://github.com/bagh2178/UniGoal) |
| 2025 | **OceanSim: A GPU-Accelerated Underwater Robot Perception Simulation Framework** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.01074) | [Project](https://umfieldrobotics.github.io/OceanSim/)<br>[GitHub](https://github.com/umfieldrobotics/OceanSim) |
| 2025 | **MUSE: A Real-Time Multi-Sensor State Estimator for Quadruped Robots** | [arXiv 2025.03](https://www.alphaxiv.org/abs/2503.12101) | [GitHub](https://github.com/iit-DLSLab/muse) |
| 2025 | **Wheeled Lab: Modern Sim2Real for Low-cost, Open-source Wheeled Robotics** | [arXiv 2025.02](https://www.alphaxiv.org/abs/2502.07380) | [Project](https://uwrobotlearning.github.io/WheeledLab/)<br>[GitHub](https://github.com/UWRobotLearning/WheeledLab) |
| 2025 | **SLABIM: A SLAM-BIM Coupled Dataset in HKUST Main Building** | [arXiv 2025.02](https://www.alphaxiv.org/abs/2502.16856) | [GitHub](https://github.com/HKUST-Aerial-Robotics/SLABIM) |
| 2025 | **COMPASS: Cross-embodiment Mobility Policy via Residual RL and Skill Synthesis** | [arXiv 2025.02](https://www.alphaxiv.org/abs/2502.16372) | [Project](https://nvlabs.github.io/COMPASS/)<br>[GitHub](https://github.com/NVlabs/COMPASS) |
| 2025 | **APREBot: Active Perception System for Reflexive Evasion Robot** | [arXiv 2025.09](https://www.alphaxiv.org/abs/2509.24733) | [Project](https://aprebot-2026.github.io/) |
| 2025 | **Spatially-Enhanced Recurrent Memory for Long-Range Mapless Navigation via End-to-End Reinforcement Learning** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.05997) | [Project](https://michaelfyang.github.io/sru-project-website/)<br>[GitHub](https://github.com/ManifoldTechLtd/SRU-Odin)<br>[GitHub](https://github.com/leggedrobotics/sru-depth-pretraining)<br>[GitHub](https://github.com/leggedrobotics/sru-navigation-learning)<br>[GitHub](https://github.com/leggedrobotics/sru-robot-deployment)<br>[GitHub](https://github.com/leggedrobotics/sru-pytorch-spatial-learning) |
| 2025 | **Hand-Eye Autonomous Delivery: Learning Humanoid Navigation, Locomotion and Reaching** | [arXiv 2025.08](https://www.alphaxiv.org/abs/2508.03068) | [Project](https://tml.stanford.edu/HEAD/)<br>[GitHub](https://github.com/Stanford-TML/HEAD_release)<br>[GitHub](https://github.com/Stanford-TML/HEAD_rl_training) |
| 2025 | **FOCI: Trajectory Optimization on Gaussian Splats** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.08510) | [Project](https://rffr.leggedrobotics.com/works/foci/)<br>[GitHub](https://github.com/leggedrobotics/foci) |
| 2025 | **Humanoid Occupancy: Enabling A Generalized Multimodal Occupancy Perception System on Humanoid Robots** | [arXiv 2025.07](https://www.alphaxiv.org/abs/2507.20217) | [Project](https://humanoid-occupancy.github.io/)<br>[GitHub](https://github.com/Open-X-Humanoid/Humanoid-Occupancy) |
| 2025 | **TANGO: Traversability-Aware Navigation with Local Metric Control for Topological Goals** | [Paper 2025](https://github.com/podgorki/TANGO/blob/master/data/ICRA2025-TANGO-Navigation.pdf) | [Project](https://podgorki.github.io/TANGO/)<br>[GitHub](https://github.com/podgorki/TANGO) |
| 2024 | **Navigation World Models** | [arXiv 2024.12](https://www.alphaxiv.org/abs/2412.03572) | [Project](https://www.amirbar.net/nwm/)<br>[GitHub](https://github.com/facebookresearch/nwm) |
| 2024 | **CityWalker: Learning Embodied Urban Navigation from Web-Scale Videos** | [arXiv 2024.11](https://www.alphaxiv.org/abs/2411.17820) | [Project](https://ai4ce.github.io/CityWalker/)<br>[GitHub](https://github.com/ai4ce/CityWalker) |
| 2024 | **TRIP: Terrain Traversability Mapping With Risk-Aware Prediction for Enhanced Online Quadrupedal Robot Navigation** | [arXiv 2024.11](https://www.alphaxiv.org/abs/2411.17134) | — |
| 2024 | **SG-Nav: Online 3D Scene Graph Prompting for LLM-based Zero-shot Object Navigation** | [arXiv 2024.10](https://www.alphaxiv.org/abs/2410.08189) | [Project](https://bagh2178.github.io/SG-Nav/)<br>[GitHub](https://github.com/bagh2178/SG-Nav) |
| 2024 | **Llama-Mob: Instruction-Tuning Llama-3-8B Excels in City-Scale Mobility Prediction** | [arXiv 2024.10](https://www.alphaxiv.org/abs/2410.23692) | [GitHub](https://github.com/TANGHULU6/Llama3-8B-Mob) |
| 2024 | **X-MOBILITY: End-To-End Generalizable Navigation via World Modeling** | [arXiv 2024.10](https://www.alphaxiv.org/abs/2410.17491) | [Project](https://nvlabs.github.io/X-MOBILITY/)<br>[GitHub](https://github.com/NVlabs/X-MOBILITY) |
| 2024 | **One Map to Find Them All: Real-time Open-Vocabulary Mapping for Zero-shot Multi-Object Navigation** | [arXiv 2024.09](https://www.alphaxiv.org/abs/2409.11764) | [Project](https://www.finnbusch.com/OneMap/)<br>[GitHub](https://github.com/KTH-RPL/OneMap) |
| 2024 | **Leg-KILO: Robust Kinematic-Inertial-Lidar Odometry for Dynamic Legged Robots** | [Paper 2024.08](https://doi.org/10.1109/lra.2024.3440730) | [GitHub](https://github.com/ouguangjun/Leg-KILO) |
| 2024 | **FAST-LIVO2: Fast, Direct LiDAR-Inertial-Visual Odometry** | [arXiv 2024.08](https://www.alphaxiv.org/abs/2408.14035) | [GitHub](https://github.com/hku-mars/FAST-LIVO2) |
| 2024 | **SF-TIM: A Simple Framework for Enhancing Quadrupedal Robot Jumping Agility by Combining Terrain Imagination and Measurement** | [arXiv 2024.08](https://www.alphaxiv.org/abs/2408.00486) | [Project](https://flysoaryun.github.io/SF-TIM/) |
| 2025 | **High-speed control and navigation for quadrupedal robots on complex and discrete terrain** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.02835) | — |
| 2024 | **Zero-shot Object-Centric Instruction Following: Integrating Foundation Models with Traditional Navigation** | [arXiv 2024.11](https://www.alphaxiv.org/abs/2411.07848) | — |
| 2025 | 🌟️ **Learned Perceptive Forward Dynamics Model for Safe and Platform-aware Robotic Navigation** | [arXiv 2025.04](https://www.alphaxiv.org/abs/2504.19322) | [Project](https://leggedrobotics.github.io/fdm.github.io/)<br>[GitHub](https://github.com/leggedrobotics/fdm) |
| 2024 | **NaVILA: Legged Robot Vision-Language-Action Model for Navigation** | [arXiv 2024.12](https://www.alphaxiv.org/abs/2412.04453) | [Project](https://navila-bot.github.io/)<br>[GitHub](https://github.com/AnjieCheng/NaVILA) |
| 2024 | **Traversability-Aware Legged Navigation by Learning from Real-World Visual Data** | [arXiv 2024.10](https://www.alphaxiv.org/abs/2410.10621) | — |
| 2024 | **State Estimation Transformers for Agile Legged Locomotion** | [arXiv 2024.10](https://www.alphaxiv.org/abs/2410.13496) | — |
| 2024 | **SARO: Space-Aware Robot System for Terrain Crossing via Vision-Language Model** | [arXiv 2024.07](https://www.alphaxiv.org/abs/2407.16412) | [Project](https://saro-vlm.github.io/) |
| 2024 | **Learning Semantic Traversability with Egocentric Video and Automated Annotation Strategy** | [arXiv 2024.06](https://www.alphaxiv.org/abs/2406.02989) | — |
| 2024 | **Implicit Swept Volume SDF: Enabling Continuous Collision-Free Trajectory Generation for Arbitrary Shapes** | [arXiv 2024.05](https://www.alphaxiv.org/abs/2405.00362) | [GitHub](https://github.com/ZJU-FAST-Lab/Implicit-SVSDF-Planner) |
| 2024 | **BenchNav: Simulation Platform for Benchmarking Off-road Navigation Algorithms with Probabilistic Traversability** | [arXiv 2024.05](https://www.alphaxiv.org/abs/2405.13318) | [GitHub](https://github.com/masafumiendo/benchnav) |
| 2024 | **RTAB-Map as an Open-Source Lidar and Visual SLAM Library for Large-Scale and Long-Term Online Operation** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.06341) | [Project](https://introlab.github.io/rtabmap/)<br>[GitHub](https://github.com/introlab/rtabmap) |
| 2024 | **NeuPAN: Direct Point Robot Navigation with End-to-End Model-based Learning** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.06828) | [Project](https://hanruihua.github.io/neupan_project/)<br>[GitHub](https://github.com/KevinLADLee/neupan_ros2)<br>[GitHub](https://github.com/hanruihua/NeuPAN) |
| 2024 | **Hierarchical Open-Vocabulary 3D Scene Graphs for Language-Grounded Robot Navigation** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.17846) | [Project](https://hovsg.github.io/)<br>[GitHub](https://github.com/hovsg/HOV-SG) |
| 2024 | **GaussNav: Gaussian Splatting for Visual Navigation** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.11625) | [Project](https://xiaohanlei.github.io/projects/GaussNav/)<br>[GitHub](https://github.com/XiaohanLei/GaussNav) |
| 2024 | **Efficient Global Navigational Planning in 3-D Structures Based on Point Cloud Tomography** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.07631) | [Project](https://byangw.github.io/projects/tmech2024/)<br>[GitHub](https://github.com/byangw/PCT_planner) |
| 2024 | **Splat-Nav: Safe Real-Time Robot Navigation in Gaussian Splatting Maps** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.02751) | [Project](https://chengine.github.io/splatnav/)<br>[GitHub](https://github.com/chengine/splatnav) |
| 2024 | **WayFASTER: a Self-Supervised Traversability Prediction for Increased Navigation Awareness** | [arXiv 2024.02](https://www.alphaxiv.org/abs/2402.00683) | [GitHub](https://github.com/matval/wayfaster) |
| 2024 | **FM-Fusion: Instance-aware Semantic Mapping Boosted by Vision-Language Foundation Models** | [arXiv 2024.02](https://www.alphaxiv.org/abs/2402.04555) | [GitHub](https://github.com/HKUST-Aerial-Robotics/FM-Fusion) |
| 2024 | **Vision-Based Software System for Indoor Quadrupedal Locomotion: Integrated with SLAM, Foothold Planning, and Multimodal Gait** | [Paper 2024.01](https://doi.org/10.1109/sii58957.2024.10417432) | [GitHub](https://github.com/guru-narayana/Aliengo_2D_Nav-sim) |
| 2024 | **Pixel to Elevation: Learning to Predict Elevation Maps at Long Range using Images for Autonomous Offroad Navigation** | [arXiv 2024.01](https://www.alphaxiv.org/abs/2401.17484) | — |
| 2024 | **RLRoverLAB: An Advanced Reinforcement Learning Suite for Planetary Rover Simulation and Training** | [Paper 2024](https://ieeexplore.ieee.org/abstract/document/10687686) | [GitHub](https://github.com/abmoRobotics/RLRoverLab) |
| 2024 | **Learning Self-Supervised Traversability With Navigation Experiences of Mobile Robots: A Risk-Aware Self-Training Approach** | [Paper 2024](https://doi.org/10.1109/LRA.2024.3376148) | [GitHub](https://github.com/Ikhyeon-Cho/TraverseSet) |
| 2023 | **Proprioceptive Invariant Robot State Estimation** | [arXiv 2023.11](https://www.alphaxiv.org/abs/2311.04320) | [GitHub](https://github.com/UMich-CURLY/drift) |
| 2023 | **NoMaD: Goal Masked Diffusion Policies for Navigation and Exploration** | [arXiv 2023.10](https://www.alphaxiv.org/abs/2310.07896) | [Project](https://general-navigation-models.github.io/nomad/index.html)<br>[GitHub](https://github.com/robodhruv/visualnav-transformer) |
| 2023 | **Active Visual Localization for Multi-Agent Collaboration: A Data-Driven Approach** | [arXiv 2023.10](https://www.alphaxiv.org/abs/2310.02650) | — |
| 2023 | 🌟️ **ViPlanner: Visual Semantic Imperative Learning for Local Navigation** | [arXiv 2023.10](https://www.alphaxiv.org/abs/2310.00982) | [Project](https://leggedrobotics.github.io/viplanner.github.io/)<br>[GitHub](https://github.com/leggedrobotics/viplanner) |
| 2024 | **Learning Robust Autonomous Navigation and Locomotion for Wheeled-Legged Robots** | [arXiv 2024.05](https://www.alphaxiv.org/abs/2405.01792) | — |
| 2024 | **Wild Visual Navigation: Fast Traversability Learning via Pre-Trained Models and Online Self-Supervision** | [arXiv 2024.04](https://www.alphaxiv.org/abs/2404.07110) | [GitHub](https://github.com/leggedrobotics/wild_visual_navigation) |
| 2024 | **Agile and Safe Trajectory Planning for Quadruped Navigation with Motion Anisotropy Awareness** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.10101) | [GitHub](https://github.com/ZWT006/agile_navigation) |
| 2023 | **Sampling-Based Model Predictive Control Leveraging Parallelizable Physics Simulations** | [arXiv 2023.07](https://www.alphaxiv.org/abs/2307.09105) | [GitHub](https://github.com/tud-amr/mppi-isaac) |
| 2023 | **Efficient volumetric mapping of multi-scale environments using wavelet-based compression** | [Paper 2023.07](https://doi.org/10.15607/rss.2023.xix.065) | [GitHub](https://github.com/ethz-asl/wavemap) |
| 2023 | **ProNav: Proprioceptive Traversability Estimation for Legged Robot Navigation in Outdoor Environments** | [arXiv 2023.07](https://www.alphaxiv.org/abs/2307.09754) | — |
| 2023 | **Learning to See Physical Properties with Active Sensing Motor Policies** | [arXiv 2023.11](https://www.alphaxiv.org/abs/2311.01405) | [Project](https://gmargo11.github.io/active-sensing-loco/) |
| 2023 | **ViNT: A Foundation Model for Visual Navigation** | [arXiv 2023.06](https://www.alphaxiv.org/abs/2306.14846) | [Project](https://general-navigation-models.github.io/vint/index.html)<br>[GitHub](https://github.com/robodhruv/visualnav-transformer) |
| 2023 | **SMUG Planner: A Safe Multi-Goal Planner for Mobile Robots in Challenging Environments** | [arXiv 2023.06](https://www.alphaxiv.org/abs/2306.05309) | [GitHub](https://github.com/leggedrobotics/smug_planner) |
| 2023 | **Dynablox: Real-time Detection of Diverse Dynamic Objects in Complex Environments** | [arXiv 2023.04](https://www.alphaxiv.org/abs/2304.10049) | [GitHub](https://github.com/ethz-asl/dynablox) |
| 2023 | **Onboard dynamic-object detection and tracking for autonomous robot navigation with RGB-D camera** | [arXiv 2023.03](https://www.alphaxiv.org/abs/2303.00132) | [GitHub](https://github.com/Zhefan-Xu/onboard_detector) |
| 2023 | **Continuous Implicit SDF Based Any-shape Robot Trajectory Optimization** | [arXiv 2023.03](https://www.alphaxiv.org/abs/2303.01330) | [GitHub](https://github.com/ZJU-FAST-Lab/Implicit-SDF-Planner) |
| 2023 | **PIRLNav: Pretraining with Imitation and RL Finetuning for ObjectNav** | [arXiv 2023.01](https://www.alphaxiv.org/abs/2301.07302) | [Project](https://ram81.github.io/projects/pirlnav)<br>[GitHub](https://github.com/Ram81/pirlnav) |
| 2022 | **RDA: An Accelerated Collision Free Motion Planner for Autonomous Navigation in Cluttered Environments** | [arXiv 2022.10](https://www.alphaxiv.org/abs/2210.00192) | [GitHub](https://github.com/hanruihua/RDA-planner) |
| 2022 | **Probabilistic Traversability Model for Risk-Aware Motion Planning in Off-Road Environments** | [arXiv 2022.10](https://www.alphaxiv.org/abs/2210.00153) | [GitHub](https://github.com/mit-acl/mppi_numba) |
| 2022 | **GNM: A General Navigation Model to Drive Any Robot** | [arXiv 2022.10](https://www.alphaxiv.org/abs/2210.03370) | [Project](https://general-navigation-models.github.io)<br>[GitHub](https://github.com/robodhruv/visualnav-transformer)<br>[GitHub](https://github.com/robodhruv/drive-any-robot) |
| 2022 | 🌟️ **ViNL: Visual Navigation and Locomotion Over Obstacles** | [arXiv 2022.10](https://www.alphaxiv.org/abs/2210.14791) | [Project](https://joannetruong.com/projects/vinl.html)<br>[GitHub](https://github.com/SimarKareer/ViNL) |
| 2023 | **Resilient Legged Local Navigation: Learning to Traverse with Compromised Perception End-to-End** | [arXiv 2023.10](https://www.alphaxiv.org/abs/2310.03581) | — |
| 2023 | **SayTap: Language to Quadrupedal Locomotion** | [arXiv 2023.06](https://www.alphaxiv.org/abs/2306.07580) | [Project](https://saytap.github.io) |
| 2023 | 🌟️ **ANYmal Parkour: Learning Agile Navigation for Quadrupedal Robots** | [arXiv 2023.06](https://www.alphaxiv.org/abs/2306.14874) | — |
| 2023 | 🌟️ **iPlanner: Imperative Path Planning** | [arXiv 2023.02](https://www.alphaxiv.org/abs/2302.11434) | [GitHub](https://github.com/leggedrobotics/iPlanner) |
| 2023 | **Barkour: Benchmarking Animal-level Agility with Quadruped Robots** | [arXiv 2023.05](https://www.alphaxiv.org/abs/2305.14654) | [GitHub](https://github.com/google-deepmind/barkour_robot) |
| 2023 | **ArtPlanner: Robust Legged Robot Navigation in the Field** | [arXiv 2023.03](https://www.alphaxiv.org/abs/2303.01420) | [GitHub](https://github.com/leggedrobotics/art_planner) |
| 2022 | **Advanced Skills by Learning Locomotion and Local Navigation End-to-End** | [arXiv 2022.09](https://www.alphaxiv.org/abs/2209.12827) | — |
| 2022 | **Learning to Walk by Steering: Perceptive Quadrupedal Locomotion in Dynamic Environments** | [arXiv 2022.09](https://www.alphaxiv.org/abs/2209.09233) | [Project](https://ut-austin-rpl.github.io/PRELUDE/)<br>[GitHub](https://github.com/UT-Austin-RPL/PRELUDE) |
| 2022 | **LM-Nav: Robotic Navigation with Large Pre-Trained Models of Language, Vision, and Action** | [arXiv 2022.07](https://www.alphaxiv.org/abs/2207.04429) | [GitHub](https://github.com/blazejosinski/lm_nav) |
| 2022 | **ALITA: A Large-scale Incremental Dataset for Long-term Autonomy** | [arXiv 2022.05](https://www.alphaxiv.org/abs/2205.10737) | [GitHub](https://github.com/MetaSLAM/ALITA) |
| 2022 | **WayFAST: Navigation with Predictive Traversability in the Field** | [arXiv 2022.03](https://www.alphaxiv.org/abs/2203.12071) | [Project](https://mateusgasparino.com/wayfast-traversability-navigation/)<br>[GitHub](https://github.com/matval/WayFAST) |
| 2022 | **PUTN: A Plane-fitting based Uneven Terrain Navigation Framework** | [arXiv 2022.03](https://www.alphaxiv.org/abs/2203.04541) | [GitHub](https://github.com/jianzhuozhuTHU/putn) |
| 2022 | **FAST-LIVO: Fast and Tightly-coupled Sparse-Direct LiDAR-Inertial-Visual Odometry** | [arXiv 2022.03](https://www.alphaxiv.org/abs/2203.00893) | [GitHub](https://github.com/hku-mars/FAST-LIVO) |
| 2022 | **CoWs on Pasture: Baselines and Benchmarks for Language-Driven Zero-Shot Object Navigation** | [arXiv 2022.03](https://www.alphaxiv.org/abs/2203.10421) | [GitHub](https://github.com/real-stanford/cow) |
| 2022 | **Hydra: A Real-time Spatial Perception System for 3D Scene Graph Construction and Optimization** | [arXiv 2022.01](https://www.alphaxiv.org/abs/2201.13360) | [GitHub](https://github.com/MIT-SPARK/Hydra) |
| 2022 | **Goal-Driven Autonomous Exploration Through Deep Reinforcement Learning** | [Paper 2022](https://ieeexplore.ieee.org/document/9645287) | [GitHub](https://github.com/reiniscimurs/DRL-robot-navigation)<br>[GitHub](https://github.com/reiniscimurs/GDAE) |
| 2021 | **Coupling Vision and Proprioception for Navigation of Legged Robots** | [arXiv 2021.12](https://www.alphaxiv.org/abs/2112.02094) | [Project](https://navigation-locomotion.github.io)<br>[GitHub](https://github.com/MarkFzp/navigation-locomotion) |
| 2022 | **Learning Forward Dynamics Model and Informed Trajectory Sampler for Safe Quadruped Navigation** | [arXiv 2022.04](https://www.alphaxiv.org/abs/2204.08647) | [GitHub](https://github.com/awesomericky/complex-env-navigation) |
| 2022 | **Concurrent Training of a Control Policy and a State Estimator for Dynamic and Robust Legged Locomotion** | [arXiv 2022.02](https://www.alphaxiv.org/abs/2202.05481) | — |
| 2021 | **Vision-Only Robot Navigation in a Neural Radiance World** | [arXiv 2021.10](https://www.alphaxiv.org/abs/2110.00168) | [Project](https://mikh3x4.github.io/nerf-navigation/)<br>[GitHub](https://github.com/mikh3x4/nerf-navigation) |
| 2021 | **Direct LiDAR Odometry: Fast Localization with Dense Point Clouds** | [arXiv 2021.10](https://www.alphaxiv.org/abs/2110.00605) | [GitHub](https://github.com/vectr-ucla/direct_lidar_odometry) |
| 2021 | **Towards Autonomous Robotic Precision Harvesting: Mapping, Localization, Planning and Control for a Legged Tree Harvester** | [arXiv 2021.04](https://www.alphaxiv.org/abs/2104.10110) | [GitHub](https://github.com/leggedrobotics/se2_navigation) |
| 2021 | **Super odometry: IMU-centric LiDAR-visual-inertial estimator for challenging environments** | [arXiv 2021.04](https://www.alphaxiv.org/abs/2104.14938) | [Project](https://superodometry.com/)<br>[GitHub](https://github.com/superxslam/SuperOdom) |
| 2020 | **DeepSeqSLAM: A Trainable CNN+RNN for Joint Global Description and Sequence-based Place Recognition** | [arXiv 2020.11](https://www.alphaxiv.org/abs/2011.08518) | [GitHub](https://github.com/mchancan/deepseqslam) |
| 2020 | **Graph-based Subterranean Exploration Path Planning Using Aerial and Legged Robots** | [Paper 2020.11](https://doi.org/10.1002/rob.21993) | [Project](https://www.autonomousrobotslab.com/mbplanner.html)<br>[GitHub](https://github.com/ntnu-arl/gbplanner_ros) |
| 2020 | **Visual Navigation in Real-World Indoor Environments Using End-to-End Deep Reinforcement Learning** | [arXiv 2020.10](https://www.alphaxiv.org/abs/2010.10903) | [GitHub](https://github.com/jkulhanek/robot-visual-navigation) |
| 2020 | **A Unified Approach for Autonomous Volumetric Exploration of Large Scale Environments under Severe Odometry Drift** | [arXiv 2020.10](https://www.alphaxiv.org/abs/2010.09859) | [GitHub](https://github.com/ethz-asl/glocal_exploration) |
| 2020 | **Fast Global Motion Planning for Dynamic Legged Robots** | [Paper 2020.10](https://doi.org/10.1109/IROS45743.2020.9341438) | — |
| 2020 | **OpenBot: Turning Smartphones into Robots** | [arXiv 2020.08](https://www.alphaxiv.org/abs/2008.10631) | [Project](https://www.openbot.org)<br>[GitHub](https://github.com/ob-f/OpenBot) |
| 2020 | **Object Goal Navigation using Goal-Oriented Semantic Exploration** | [arXiv 2020.07](https://www.alphaxiv.org/abs/2007.00643) | [Project](https://devendrachaplot.github.io/projects/semantic-exploration)<br>[GitHub](https://github.com/devendrachaplot/Object-Goal-Navigation) |
| 2020 | **Voxgraph: Globally Consistent, Volumetric Mapping using Signed Distance Function Submaps** | [arXiv 2020.04](https://www.alphaxiv.org/abs/2004.13154) | [GitHub](https://github.com/ethz-asl/voxgraph) |
| 2020 | **Beyond the Nav-Graph: Vision-and-Language Navigation in Continuous Environments** | [arXiv 2020.04](https://www.alphaxiv.org/abs/2004.02857) | [Project](https://jacobkrantz.github.io/vlnce/)<br>[GitHub](https://github.com/jacobkrantz/VLN-CE) |
| 2020 | **Spatio-temporal voxel layer: A view on robot perception for the dynamic world** | [Paper 2020.03](https://doi.org/10.1177/1729881420910530) | [GitHub](https://github.com/SteveMacenski/spatio_temporal_voxel_layer) |
| 2019 | **Kimera: an Open-Source Library for Real-Time Metric-Semantic Localization and Mapping** | [arXiv 2019.10](https://www.alphaxiv.org/abs/1910.02490) | [GitHub](https://github.com/MIT-SPARK/Kimera) |
| 2019 | **Autonomous Navigation via Deep Reinforcement Learning for Resource Constraint Edge Nodes using Transfer Learning** | [arXiv 2019.10](https://www.alphaxiv.org/abs/1910.05547) | [GitHub](https://github.com/aqeelanwar/DRLwithTL_real) |
| 2019 | **Visual Odometry Revisited: What Should Be Learnt?** | [arXiv 2019.09](https://www.alphaxiv.org/abs/1909.09803) | [GitHub](https://github.com/best-of-acrv/toposlam) |
| 2019 | **Contact-Aided Invariant Extended Kalman Filtering for Robot State Estimation** | [arXiv 2019.04](https://www.alphaxiv.org/abs/1904.09251) | — |
| 2019 | **A General Optimization-based Framework for Local Odometry Estimation with Multiple Sensors** | [arXiv 2019.01](https://www.alphaxiv.org/abs/1901.03638) | [GitHub](https://github.com/HKUST-Aerial-Robotics/VINS-Fusion) |
| 2018 | **Composable Action-Conditioned Predictors: Flexible Off-Policy Learning for Robot Navigation** | [arXiv 2018.10](https://www.alphaxiv.org/abs/1810.07167) | [GitHub](https://github.com/gkahn13/CAPs) |
| 2018 | **Motion Planning Among Dynamic, Decision-Making Agents with Deep Reinforcement Learning** | [arXiv 2018.05](https://www.alphaxiv.org/abs/1805.01956) | [GitHub](https://github.com/mit-acl/cadrl_ros) |
| 2017 | **Legged Robot State-Estimation Through Combined Forward Kinematic and Preintegrated Contact Factors** | [arXiv 2017.12](https://www.alphaxiv.org/abs/1712.05873) | — |
| 2017 | **Self-supervised Deep Reinforcement Learning with Generalized Computation Graphs for Robot Navigation** | [arXiv 2017.09](https://www.alphaxiv.org/abs/1709.10489) | [GitHub](https://github.com/gkahn13/gcg) |
| 2016 | **A Universal Grid Map Library: Implementation and Use Case for Rough Terrain Navigation** | [Paper 2016.02](https://doi.org/10.1007/978-3-319-26054-9_5) | [GitHub](https://github.com/ANYbotics/grid_map) |
|  |  |  | [Back to top ↑](#table-of-contents) |

## 3.4 Generalist Models / World Models Locomotion

| Year | Title | Paper | GitHub |
|:----:|-------|-------|--------|
| 2026 | **UniReLo: Learning a Unified Humanoid Policy from Fall Recovery to Locomotion across Diverse Terrains** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.08922) | [Project](https://vsislab.github.io/UniReLo/) |
| 2026 | **Towards Bridging the Gap between Large-Scale Pretraining and Efficient Finetuning for Humanoid Control** | [arXiv 2026.01](https://www.alphaxiv.org/abs/2601.21363) | [Project](https://lift-humanoid.github.io)<br>[GitHub](https://github.com/bigai-ai/LIFT-humanoid) |
| 2025 | **Uncertainty-Aware Robotic World Model Makes Offline Model-Based Reinforcement Learning Work on Real Robots** | [arXiv 2025.04](https://www.alphaxiv.org/abs/2504.16680) | — |
| 2025 | 🌟️ **Robotic World Model: A Neural Network Simulator for Robust Policy Optimization in Robotics** | [arXiv 2025.01](https://www.alphaxiv.org/abs/2501.10100) | [GitHub](https://github.com/leggedrobotics/robotic_world_model)<br>[Train](https://github.com/leggedrobotics/robotic_world_model_lite)<br>[GitHub](https://github.com/leggedrobotics/rsl_rl_rwm) |
| 2025 | **Flexible Locomotion Learning with Diffusion Model Predictive Control** | [arXiv 2025.10](https://www.alphaxiv.org/abs/2510.04234) | [GitHub](https://github.com/hrh6666/Flexible-Locomotion-Learning-with-Diffusion-Model-Predictive-Control) |
| 2025 | **Integrating Diffusion-based Multi-task Learning with Online Reinforcement Learning for Robust Quadruped Robot Control** | [arXiv 2025.07](https://www.alphaxiv.org/abs/2507.05674) | [GitHub](https://github.com/queenxy/DMLoco) |
| 2024 | **Diffusion Model Predictive Control** | [arXiv 2024.10](https://www.alphaxiv.org/abs/2410.05364) | [GitHub](https://github.com/hrh6666/Flexible-Locomotion-Learning-with-Diffusion-Model-Predictive-Control) |
| 2024 | **PIP-Loco: A Proprioceptive Infinite Horizon Planning Framework for Quadrupedal Robot Locomotion** | [arXiv 2024.09](https://www.alphaxiv.org/abs/2409.09441) | [Project](https://aceofspades07.github.io/blog/pip-loco.html)<br>[GitHub](https://github.com/aceofspades07/pip-loco) |
| 2024 | **Preference Aligned Diffusion Planner for Quadrupedal Locomotion Control** | [arXiv 2024.10](https://www.alphaxiv.org/abs/2410.13586) | [Project](https://shangjaven.github.io/preference-aligned-diffusion-legged/) |
| 2025 | **Learning Humanoid Locomotion with World Model Reconstruction** | [arXiv 2025.02](https://www.alphaxiv.org/abs/2502.16230) | — |
| 2024 | **World Model-based Perception for Visual Legged Locomotion** | [arXiv 2024.09](https://www.alphaxiv.org/abs/2409.16784) | [Project](https://wmp-loco.github.io/)<br>[GitHub](https://github.com/bytedance/WMP) |
| 2024 | **Full-Order Sampling-Based MPC for Torque-Level Locomotion Control via Diffusion-Style Annealing** | [arXiv 2024.09](https://www.alphaxiv.org/abs/2409.15610) | [Project](https://lecar-lab.github.io/dial-mpc/)<br>[GitHub](https://github.com/LeCAR-Lab/dial-mpc) |
| 2024 | **Advancing Humanoid Locomotion: Mastering Challenging Terrains with Denoising World Model Learning** | [arXiv 2024.08](https://www.alphaxiv.org/abs/2408.14472) | — |
| 2024 | 🌟️ **DiffuseLoco: Real-Time Legged Locomotion Control with Diffusion from Offline Datasets** | [arXiv 2024.04](https://www.alphaxiv.org/abs/2404.19264) | [Project](https://diffuselo.co)<br>[GitHub](https://github.com/HybridRobotics/DiffuseLoco) |
| 2023 | **Robust Recovery Motion Control for Quadrupedal Robots via Learned Terrain Imagination** | [arXiv 2023.06](https://www.alphaxiv.org/abs/2306.12712) | — |
| 2022 | 🌟️ **DayDreamer: World Models for Physical Robot Learning** | [arXiv 2022.06](https://www.alphaxiv.org/abs/2206.14176) | [Project](https://danijar.com/daydreamer)<br>[GitHub](https://github.com/danijar/daydreamer) |
|  |  |  | [Back to top ↑](#table-of-contents) |

## 3.5 Cross-Embodied Locomotion

| Year | Title | Paper | GitHub |
|:----:|-------|-------|--------|
| 2026 | **PolyMorph: Learning Locomotion Policy for Cross-Embodiment Adaptation** | [arXiv 2026.10](https://www.alphaxiv.org/abs/2610.19615) | — |
| 2025 | **Multi-Embodiment Robotic Retargeting via Guided Diffusion Model** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.20857) | — |
| 2026 | **X-Morph: Human Motion Priors for Scalable Robot Learning Across Morphologies** | [arXiv 2026.06](https://www.alphaxiv.org/abs/2606.30290) | [Project](https://maker-rat.github.io/morph/)<br>[GitHub](https://github.com/Maker-Rat/morph) |
| 2026 | **Any2Any: Efficient Cross-Embodiment Transfer for Humanoid Whole-Body Tracking** | [arXiv 2026.05](https://www.alphaxiv.org/abs/2605.23733) | [Project](https://any2any.top/)<br>[GitHub](https://github.com/Ming827/any2any_sonic2Oli) |
| 2026 | **Scalable and General Whole-Body Control for Cross-Humanoid Locomotion** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.05791) | — |
| 2026 | **Articulated-Body Dynamics Network: Dynamics-Grounded Prior for Robot Learning** | [arXiv 2026.03](https://www.alphaxiv.org/abs/2603.19078) | — |
| 2026 | **Embodiment-Aware Generalist Specialist Distillation for Unified Humanoid Whole-Body Control** | [arXiv 2026.02](https://www.alphaxiv.org/abs/2602.02960) | [Project](https://eagle-wbc.github.io/) |
| 2025 | **H-Zero: Cross-Humanoid Locomotion Pretraining Enables Few-shot Novel Embodiment Transfer** | [arXiv 2025.12](https://www.alphaxiv.org/abs/2512.00971) | — |
| 2024 | 🌟️ **One Policy to Run Them All: an End-to-end Learning Approach to Multi-Embodiment Locomotion** | [arXiv 2024.09](https://www.alphaxiv.org/abs/2409.06366) | [Project](https://nico-bohlinger.github.io/one_policy_to_run_them_all_website/)<br>[GitHub](https://github.com/nico-bohlinger/one_policy_to_run_them_all) |
| 2024 | **MorAL: Learning Morphologically Adaptive Locomotion Controller for Quadrupedal Robots on Challenging Terrains** | [RA-L 2024.05](https://doi.org/10.1109/LRA.2024.3375086) | [Project Page](https://arclab-hku.github.io/MorAL_Quadruped_Robots/) |
| 2025 | 🌟️ **LocoFormer: Generalist Locomotion via Long-context Adaptation** | [arXiv 2025.09](https://www.alphaxiv.org/abs/2509.23745) | [Project](https://generalist-locomotion.github.io/)<br>[GitHub](https://github.com/lucidrains/locoformer)<br>[GitHub](https://github.com/linden713/BabyLocoFormer) |
| 2025 | **Towards Embodiment Scaling Laws in Robot Locomotion** | [arXiv 2025.05](https://www.alphaxiv.org/abs/2505.05753) | [Project](https://embodiment-scaling-laws.github.io/)<br>[GitHub](https://github.com/BoAi01/embodiment-scaling-laws) |
| 2025 | **UniLegs: Universal Multi-Legged Robot Control through Morphology-Agnostic Policy Distillation** | [arXiv 2025.07](https://www.alphaxiv.org/abs/2507.22653) | — |
| 2025 | **Multi-Loco: Unifying Multi-Embodiment Legged Locomotion via Reinforcement Learning Augmented Diffusion** | [arXiv 2025.06](https://www.alphaxiv.org/abs/2506.11470) | — |
| 2024 | **PEAC: Unsupervised Pre-training for Cross-Embodiment Reinforcement Learning** | [arXiv 2024.05](https://www.alphaxiv.org/abs/2405.14073) | [Project](https://yingchengyang.github.io/ceurl)<br>[GitHub](https://github.com/thu-ml/CEURL) |
| 2024 | **MetaLoco: Universal Quadrupedal Locomotion with Meta-Reinforcement Learning and Motion Imitation** | [arXiv 2024.07](https://www.alphaxiv.org/abs/2407.17502) | — |
| 2024 | **Body Transformer: Leveraging Robot Embodiment for Policy Learning** | [arXiv 2024.08](https://www.alphaxiv.org/abs/2408.06316) | [Project](https://sferrazza.cc/bot_site/)<br>[GitHub](https://github.com/carlosferrazza/BodyTransformer) |
| 2023 | **ManyQuadrupeds: Learning a Single Locomotion Policy for Diverse Quadruped Robots** | [arXiv 2023.10](https://www.alphaxiv.org/abs/2310.10486) | [Project](https://miladshafiee.github.io/ManyQuadrupeds/) |
| 2023 | **CrossLoco: Human Motion Driven Control of Legged Robots via Guided Unsupervised Reinforcement Learning** | [arXiv 2023.09](https://www.alphaxiv.org/abs/2309.17046) | — |
| 2022 | **Multi-embodiment Legged Robot Control as a Sequence Modeling Problem** | [arXiv 2022.12](https://www.alphaxiv.org/abs/2212.09078) | — |
| 2022 | 🌟️ **GenLoco: Generalized Locomotion Controllers for Quadrupedal Robots** | [arXiv 2022.09](https://www.alphaxiv.org/abs/2209.05309) | [GitHub](https://github.com/HybridRobotics/GenLoco) |
| 2022 | **Evolution Gym: A Large-Scale Benchmark for Evolving Soft Robots** | [arXiv 2022.01](https://www.alphaxiv.org/abs/2201.09863) | [Project](https://evolutiongym.github.io/)<br>[GitHub](https://github.com/EvolutionGym/evogym) |
|  |  |  | [Back to top ↑](#table-of-contents) |

## 3.6 Multi-Agent Locomotion

- [alphaXiv shared collection](https://www.alphaxiv.org/shared/folder/019f3561-8958-7973-92ef-fd5a89f342ea)

| Year | Title | Paper | GitHub |
|:----:|-------|-------|--------|
| 2025 | **Diffusion Forcing for Multi-Agent Interaction Sequence Modeling** | [arXiv 2025.12](https://www.alphaxiv.org/abs/2512.17900) | [Project](https://von31.github.io/MAGNet/)<br>[GitHub](https://github.com/Von31/MAGNet-code) |
| 2026 | **RoboStriker: Hierarchical Decision-Making for Autonomous Humanoid Boxing** | [arXiv 2026.01](https://www.alphaxiv.org/abs/2601.22517) | — |
| 2025 | **It Takes Two: Learning Interactive Whole-Body Control Between Humanoid Robots** | [arXiv 2025.10](https://www.alphaxiv.org/abs/2510.10206) | [GitHub](https://github.com/ZuhongLIU/Harmanoid) |
| 2024 | **Learning Decentralized Multi-Biped Control for Payload Transport** | [arXiv 2024.06](https://www.alphaxiv.org/abs/2406.17279) | [Project](https://decmbc.github.io/)<br>[GitHub](https://github.com/osudrl/decentralized_multibiped_controller) |
| 2024 | **MQE: Unleashing the Power of Interaction with Multi-agent Quadruped Environment** | [arXiv 2024.03](https://www.alphaxiv.org/abs/2403.16015) | [Project](https://ziyanx02.github.io/multiagent-quadruped-environment/)<br>[GitHub](https://github.com/ziyanx02/multiagent-quadruped-environment) |
| 2025 | **A Framework for Scalable Heterogeneous Multi-Agent Adversarial Reinforcement Learning in IsaacLab** | [arXiv 2025.10](https://www.alphaxiv.org/abs/2510.01264) | [Project](https://directlab.dev/IsaacLab-HARL/)<br>[GitHub](https://github.com/DIRECTLab/IsaacLab-HARL) |
|  |  |  | [Back to top ↑](#table-of-contents) |
