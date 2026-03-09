# Diagrama Elétrico

O diagrama elétrico detalha as conexões de energia e comunicação entre os principais componentes do drone, garantindo uma integração correta e segura do sistema.

## Visão Geral das Conexões

O sistema de alimentação é centralizado na Power Distribution Board (PDB), que distribui energia da bateria LiPo para os ESCs e para o Raspberry Pi 5 através de um conversor Buck de 5V. As conexões de dados são estabelecidas entre o Raspberry Pi 5 e o Flight Controller via UART, e com os sensores (VL53L1X via I2C, RPLIDAR A2 via USB, e Câmera via CSI).

## Diagrama de Fiação

![Diagrama de Fiação](https://raw.githubusercontent.com/aerialslam-drone/images/wiring.png)

## Detalhes das Conexões

### Sistema de Alimentação

*   **Bateria LiPo (4S 1500–2200mAh)**: Principal fonte de energia do drone, conectada à PDB.
*   **Power Distribution Board (PDB)**: Distribui a energia da bateria para os ESCs e para o conversor Buck.
*   **ESCs (30A)**: Quatro controladores eletrônicos de velocidade, cada um conectado a um motor e à PDB.
*   **Buck Converter (5V 5A)**: Reduz a tensão da PDB para 5V, alimentando o Raspberry Pi 5 e seus periféricos.

### Conexões de Dados

*   **Raspberry Pi 5 ↔ Flight Controller**: Conexão UART para comunicação MAVLink. GPIO14 (TX) do Raspberry Pi 5 conecta ao RX do Flight Controller, e GPIO15 (RX) do Raspberry Pi 5 conecta ao TX do Flight Controller.
*   **VL53L1X ↔ Raspberry Pi 5**: Conexão I2C para o sensor de distância. GPIO2 (SDA) e GPIO3 (SCL) do Raspberry Pi 5 são utilizados.
*   **RPLIDAR A2 ↔ Raspberry Pi 5**: Conexão USB para o LiDAR de mapeamento 360°.
*   **Raspberry Pi Camera Module 3 ↔ Raspberry Pi 5**: Conexão CSI para a câmera de visão computacional.
*   **Rádio Receptor ↔ Flight Controller**: Conexão SBUS para controle manual de segurança.
