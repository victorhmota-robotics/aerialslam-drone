import smbus
import time

# Endereço I2C padrão do VL53L1X
VL53L1X_ADDRESS = 0x29

class VL53L1XReader:
    def __init__(self, bus_id=1):
        self.bus = smbus.SMBus(bus_id)
        print("VL53L1XReader inicializado. Certifique-se de que o sensor está conectado e o I2C está habilitado.")
        # Implementação real exigiria inicialização e configuração do sensor
        # Este é um placeholder simplificado.

    def read_distance(self):
        # Placeholder para leitura de distância
        # Em um cenário real, você leria os registradores do sensor
        # e converteria para uma distância em mm ou cm.
        try:
            # Exemplo de leitura de um registrador fictício para simular dados
            # Isso NÃO é uma leitura real do VL53L1X sem a biblioteca completa
            # Para uma implementação completa, use a biblioteca oficial ou uma porta Python.
            # distance_high = self.bus.read_byte_data(VL53L1X_ADDRESS, 0x00) # Exemplo
            # distance_low = self.bus.read_byte_data(VL53L1X_ADDRESS, 0x01) # Exemplo
            # distance = (distance_high << 8) | distance_low
            distance = 150 # Distância simulada em mm
            return distance
        except IOError:
            print("Erro de I/O ao tentar ler o sensor VL53L1X. Verifique as conexões I2C.")
            return -1

if __name__ == "__main__":
    # Para usar, certifique-se de que o I2C está habilitado no Raspberry Pi
    # e que o usuário tem permissões para acessar /dev/i2c-1
    # sudo apt-get install python3-smbus
    # sudo usermod -a -G i2c ubuntu
    try:
        sensor = VL53L1XReader()
        while True:
            dist = sensor.read_distance()
            if dist != -1:
                print(f"Distância: {dist} mm")
            time.sleep(1)
    except KeyboardInterrupt:
        print("Leitura interrompida pelo usuário.")
    except Exception as e:
        print(f"Ocorreu um erro: {e}")
