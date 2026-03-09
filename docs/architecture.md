# Arquitetura do Sistema

A arquitetura do sistema do drone autônomo é baseada no conceito de **Companion Computer**, onde um Raspberry Pi 5 atua como o computador principal para tarefas de alto nível, enquanto um Flight Controller compatível com ArduPilot gerencia o controle de voo de baixo nível.

## Diagrama de Arquitetura

![Diagrama de Arquitetura](https://raw.githubusercontent.com/aerialslam-drone/images/architecture.png)

## Responsabilidades dos Componentes

### Raspberry Pi 5

O Raspberry Pi 5 é responsável pelas seguintes funções:

*   **Visão Computacional**: Processamento de imagens da câmera para detecção de features, reconhecimento de objetos e outras tarefas visuais.
*   **Percepção do Ambiente**: Coleta e interpretação de dados de diversos sensores para construir um modelo do ambiente ao redor do drone.
*   **Fusão de Sensores**: Combinação de dados de diferentes sensores (câmera, LiDAR, ToF) para obter uma compreensão mais robusta e precisa do ambiente.
*   **Tomada de Decisão**: Execução de algoritmos de navegação e SLAM, gerando comandos de alto nível para o Flight Controller.

### Flight Controller (ArduPilot)

O Flight Controller, com firmware ArduPilot, é encarregado das seguintes tarefas críticas de voo:

*   **Estabilização**: Manutenção da estabilidade do drone em voo, compensando perturbações externas.
*   **Controle PID**: Implementação de laços de controle Proporcional-Integral-Derivativo para ajustar a potência dos motores e manter a atitude e posição desejadas.
*   **Leitura da IMU**: Aquisição e processamento de dados da Unidade de Medida Inercial (IMU) para determinar a orientação e aceleração do drone.
*   **Controle dos Motores**: Envio de sinais PWM (Pulse Width Modulation) para os ESCs, controlando a velocidade e direção dos motores.

## Fluxo de Comunicação

A comunicação entre o Raspberry Pi 5 e o Flight Controller é realizada via **UART**, utilizando o protocolo **MAVLink**. Este protocolo permite a troca eficiente de dados de telemetria, comandos de voo e informações de status entre os dois sistemas.
