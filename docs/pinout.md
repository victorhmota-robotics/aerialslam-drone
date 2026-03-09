# Mapa de Pinos do Raspberry Pi

O Raspberry Pi 5 serve como o computador de bordo do drone, gerenciando a visão computacional, navegação e fusão de sensores. A seguir, detalhamos o uso dos pinos GPIO para as conexões com o Flight Controller e o sensor VL53L1X.

## GPIOs Utilizados

A tabela abaixo lista os pinos GPIO do Raspberry Pi 5 e suas respectivas funções no projeto:

| GPIO   | Função                 |
| ------ | ---------------------- |
| GPIO14 | TX → Flight Controller |
| GPIO15 | RX ← Flight Controller |
| GPIO2  | SDA (VL53L1X)          |
| GPIO3  | SCL (VL53L1X)          |
| 5V     | Alimentação            |
| GND    | Terra                  |

## Outras Conexões de Sensores

Além das conexões GPIO, o Raspberry Pi 5 se comunica com outros sensores através de interfaces dedicadas:

*   **Câmera**: Conectada via interface **CSI** (Camera Serial Interface) para aquisição de imagens de alta velocidade.
*   **LiDAR**: Conectado via interface **USB** para o mapeamento 360° e detecção de obstáculos.
