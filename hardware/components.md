# Componentes Detalhados

Esta seção fornece detalhes adicionais sobre os principais componentes de hardware utilizados no projeto do drone.

## Computador de Bordo: Raspberry Pi 5

O Raspberry Pi 5 é o coração computacional do drone, responsável por tarefas de alto nível como visão computacional e navegação. Ele será equipado com um microSD de 64GB para o sistema operacional (Raspberry Pi OS) e armazenamento de dados, além de um cooler ativo para garantir o desempenho sob carga.

## Controlador de Voo: ArduPilot Compatível

Um Flight Controller compatível com o firmware ArduPilot será utilizado para o controle de voo de baixo nível. Suas funções incluem estabilização do drone, leitura da IMU (Unidade de Medida Inercial) e controle preciso dos motores via ESCs.

## Sensores

### Câmera: Raspberry Pi Camera Module 3

Conectada via interface CSI, a câmera é essencial para a visão computacional e detecção de features no ambiente.

### LiDAR: RPLIDAR A2

O RPLIDAR A2, conectado via USB, fornece mapeamento 360° do ambiente e é crucial para a detecção de obstáculos e a construção de mapas para o SLAM.

### Sensor de Altura: VL53L1X

Este sensor, conectado via I2C, oferece medição precisa da distância ao solo, fundamental para o controle de altitude e pousos suaves.

## Sistema de Propulsão

### Motores: 2204 2300KV

Quatro motores brushless 2204 2300KV fornecem a propulsão necessária para o voo, controlados pelos ESCs.

### ESCs: 30A

Quatro Electronic Speed Controllers de 30A regulam a potência fornecida aos motores, permitindo o controle preciso da velocidade e direção.

### Hélices: 5045

Hélices 5045 são escolhidas para otimizar o empuxo e a eficiência do voo com os motores selecionados.

### Power Distribution Board (PDB)

A PDB é responsável por distribuir a energia da bateria LiPo para todos os componentes que necessitam de alimentação, incluindo os ESCs e o Buck Converter.

## Sistema de Alimentação

### Bateria: LiPo 4S 1500–2200mAh

Uma bateria LiPo de 4 células (4S) com capacidade entre 1500mAh e 2200mAh será a fonte de energia principal do drone.

### Buck Converter: 5V 5A

Um conversor Buck de 5V e 5A é necessário para fornecer energia regulada ao Raspberry Pi 5 e seus periféricos a partir da PDB.

