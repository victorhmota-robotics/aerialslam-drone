# Layout Interno do Drone

O layout interno dos componentes é crucial para o desempenho e a estabilidade do drone. A distribuição ideal visa otimizar o centro de gravidade e minimizar interferências.

## Distribuição dos Componentes

A disposição dos componentes no frame do quadricóptero de 250 mm é a seguinte, vista de cima para baixo:

```
            FRONT
              ▲

           Camera

            LiDAR

        Raspberry Pi

      Flight Controller

             PDB

           Battery
```

### Detalhes da Posição

*   **Câmera**: Posicionada na parte frontal do drone para uma visão desobstruída.
*   **LiDAR (RPLIDAR A2)**: Localizado logo atrás da câmera, permitindo uma varredura de 360° do ambiente.
*   **Raspberry Pi 5**: Situado no centro superior do frame, atuando como o cérebro do drone.
*   **Flight Controller**: Posicionado abaixo do Raspberry Pi, responsável pelo controle de voo.
*   **PDB (Power Distribution Board)**: Localizada abaixo do Flight Controller, para uma distribuição eficiente de energia.
*   **Bateria (LiPo)**: Fixada na parte inferior ou traseira do drone, buscando equilibrar o centro de gravidade.

### Outros Componentes

*   **ESCs (Electronic Speed Controllers)**: Montados nos braços do drone, próximos aos motores, para minimizar o comprimento dos cabos de alta corrente.
*   **VL53L1X (Sensor de Altura)**: Fixado na parte inferior do drone, para medição precisa da distância ao solo.

## Pontos Críticos de Engenharia

Para garantir o bom funcionamento e a longevidade do drone, alguns pontos críticos de engenharia devem ser observados:

### Isolamento de Vibração

É fundamental implementar isolamento de vibração para a **câmera** e o **Flight Controller**. Isso evita erros de leitura da IMU e distorções nas imagens, que poderiam comprometer o desempenho do SLAM e da visão computacional.

### Centro de Gravidade (CG)

O **centro de gravidade** do drone deve estar **exatamente no centro do frame**. Um CG desalinhado pode causar instabilidade no voo e dificultar o controle, exigindo mais esforço dos motores e do Flight Controller.

### Separação de Cabos

Cabos de alta corrente (bateria, ESCs) devem ser mantidos **longe de cabos de sensores e comunicação** (I2C, UART). Isso minimiza a interferência eletromagnética, que pode afetar a precisão dos sensores e a confiabilidade da comunicação de dados.
