---

# Robo-Swarm-Fed v2

### Modular Physical AI Platform for Federated Multi-Robot Intelligence

Robo-Swarm-Fed v2 is a next-generation modular Physical AI framework integrating **Computer Vision, Federated Reinforcement Learning, and ROS2-based robotic systems** for scalable cloud-edge multi-robot intelligence.

This repository represents an architectural evolution from Robo-Swarm-Fed v1, shifting from a robotics-centered learning pipeline toward a research-grade, infrastructure-oriented Physical AI system.

---

# Why Version 2?

Robo-Swarm-Fed v1 focused on:

* ROS2-based robot control and simulation
* Structured phased development
* Offline supervised learning (MLP-based navigation brain)
* Flower-based federated learning orchestration

Version 1 validated:

* Clean separation between robot control and learning modules
* Reproducible offline training workflows
* Basic distributed training orchestration

However, as the project direction evolved toward distributed reinforcement learning and scalable Physical AI systems, the architectural constraints of v1 became evident:

* Learning logic was still embedded within system-specific assumptions
* Federated orchestration was designed around supervised learning
* Transport and middleware concerns were not abstracted
* Reinforcement learning was not yet integrated into the distributed framework

Version 2 is introduced to address these limitations.

---

# What Version 2 Introduces

Robo-Swarm-Fed v2 is not a feature extension — it is an architectural redesign.

It introduces:

### 1️⃣ Federated Reinforcement Learning

* Double DQN baseline implementation
* Future PPO integration
* Explicit gradient and weight aggregation strategies
* Federated RL experimentation layer

### 2️⃣ Transport Abstraction

* Learning core independent of ROS2
* Pluggable communication backends
* Local simulation transport
* Future gRPC / cloud-ready design

### 3️⃣ Modular Physical AI Stack

Clear separation between:

* Environment layer
* RL core
* Federated layer
* Transport layer
* Deployment layer

Each layer is independently testable and replaceable.

### 4️⃣ Computer Vision as a First-Class Layer

* Visual perception integration (planned)
* Multi-modal state encoding
* YOLO-based perception module (future integration)
* Vision-to-policy interface

Computer Vision is treated as a core architectural component, not an auxiliary feature.

---

# Architectural Philosophy

Version 1 was robotics-oriented.

Version 2 is infrastructure-oriented.

The goal is to build a scalable Physical AI framework capable of:

* Distributed policy optimization
* Multi-robot collaborative learning
* Cloud-edge synchronization
* Modular experimentation

---

# Repository Structure

```
robo-swarm-fed-v2/
│
├── core_rl/        # Reinforcement learning logic (algorithm only)
├── federated/      # Federated optimization layer
├── transport/      # Communication abstraction
├── env/            # Simulation and environment interfaces
├── deployment/     # Cloud and containerization support
├── experiments/    # Convergence & scalability studies
├── docs/           # Architecture and design reasoning
└── train.py        # Entry point
```

---

# Research Direction

This project investigates:

* Federated reinforcement learning convergence behavior
* Gradient vs weight aggregation trade-offs
* Synchronous vs asynchronous training
* Communication overhead in swarm learning
* Cloud-edge distributed optimization

---

# Long-Term Vision

Robo-Swarm-Fed v2 aims to become:

> A scalable Physical AI infrastructure platform combining perception, distributed learning, and robotics middleware into a unified multi-robot intelligence system.

---

# Author

Nguyen Quoc Khanh
Physical AI | Distributed Systems | Robotics | Computer Vision
