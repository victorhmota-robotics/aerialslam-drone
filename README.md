# 🚁 AerialSLAM Drone

Este repositório contém o projeto de um drone autônomo com visão computacional e SLAM (Simultaneous Localization and Mapping). O objetivo é construir um drone capaz de voar de forma estável, perceber o ambiente, mapear o espaço, detectar obstáculos e permitir controle manual de segurança.

O sistema é baseado em ArduPilot para controle de voo e OpenCV para visão computacional.

## Estrutura do Repositório

```
aerialslam-drone
│
├── README.md
│
├── docs
│ ├── architecture.md
│ ├── electrical_diagram.md
│ ├── pinout.md
│ └── layout.md
│
├── hardware
│ ├── bom.md
│ └── components.md
│
├── software
│ ├── vision
│ │ └── vision_pipeline.py
│ │
│ ├── navigation
│ │ └── mavlink_control.py
│ │
│ └── sensors
│ └── vl53l1x_reader.py
│
└── images
 ├── architecture.png
 ├── wiring.png
 └── layout.png
```

## Visão Geral do Projeto

Este projeto envolve robótica aérea, visão computacional, fusão sensorial, sistemas embarcados e controle de voo, equivalente a projetos de laboratórios de robótica de alto nível.

Com a arquitetura definida, lista de materiais (BOM), diagrama elétrico, mapa de pinos e layout interno, o projeto está completamente especificado e pronto para ser construído.
