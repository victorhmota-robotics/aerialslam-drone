import time
from pymavlink import mavutil

class MAVLinkControl:
    def __init__(self, device="/dev/ttyAMA0", baud=57600):
        # Inicializa a conexão MAVLink
        # Use 'udpin:0.0.0.0:14550' para simulação ou 'tcp:127.0.0.1:5760' para SITL
        # Para Raspberry Pi e Flight Controller via UART, geralmente é /dev/ttyAMA0 ou /dev/ttyS0
        self.master = mavutil.mavlink_connection(device, baud=baud)
        self.master.wait_heartbeat() # Espera pelo primeiro heartbeat do Flight Controller
        print(f"Heartbeat do Flight Controller recebido! Sistema: {self.master.mav_type()}, Base Mode: {self.master.base_mode}")

    def arm_and_takeoff(self, aTargetAltitude):
        print("Armando motores...")
        self.master.mav.command_long_send(
            self.master.target_system,
            self.master.target_component,
            mavutil.mavlink.MAV_CMD_COMPONENT_ARM_DISARM,
            0, 1, 0, 0, 0, 0, 0, 0)

        # Espera os motores armarem
        self.master.motors_armed_wait()
        print("Motores armados!")

        print(f"Decolando para {aTargetAltitude} metros...")
        self.master.mav.command_long_send(
            self.master.target_system,
            self.master.target_component,
            mavutil.mavlink.MAV_CMD_NAV_TAKEOFF,
            0, 0, 0, 0, 0, 0, 0, aTargetAltitude)

        # Aguarda o drone atingir a altitude
        # Implementação mais robusta envolveria leitura de telemetria
        time.sleep(10) # Apenas para demonstração
        print("Decolagem completa.")

    def set_attitude(self, roll, pitch, yaw_rate, thrust):
        # Exemplo de como enviar um comando de atitude
        # Isso é um controle de baixo nível e geralmente é feito pelo Flight Controller
        # Para navegação autônoma, você enviaria waypoints ou comandos de velocidade
        self.master.mav.set_attitude_target_send(
            0, # time_boot_ms
            self.master.target_system, self.master.target_component,
            0b00000000, # type_mask (ignore body_roll_rate, body_pitch_rate, body_yaw_rate, thrust_setpoint)
            mavutil.mavlink.quaternion_from_euler(roll, pitch, 0), # quaternion
            0, 0, yaw_rate, # body_roll_rate, body_pitch_rate, body_yaw_rate
            thrust # thrust
        )

    def get_telemetry(self):
        # Exemplo de como ler mensagens de telemetria
        msg = self.master.recv_match(type=['ATTITUDE', 'GLOBAL_POSITION_INT'], blocking=True)
        if msg:
            print(f"Telemetria: {msg}")
        return msg

    def disarm(self):
        print("Desarmando motores...")
        self.master.mav.command_long_send(
            self.master.target_system,
            self.master.target_component,
            mavutil.mavlink.MAV_CMD_COMPONENT_ARM_DISARM,
            0, 0, 0, 0, 0, 0, 0, 0)
        self.master.motors_disarmed_wait()
        print("Motores desarmados.")

    def close(self):
        self.master.close()

if __name__ == "__main__":
    # Certifique-se de ter pymavlink instalado: pip install pymavlink
    # Para testar com SITL (Software In The Loop), inicie o simulador primeiro (e.g., sim_vehicle.py -v ArduCopter --console --map)
    # E use device='udpin:0.0.0.0:14550'
    # Para Raspberry Pi, use device='/dev/ttyAMA0' ou o caminho correto da UART
    try:
        mav_controller = MAVLinkControl(device='udpin:0.0.0.0:14550') # Altere para a porta serial correta no hardware
        # mav_controller.arm_and_takeoff(1) # Decola para 1 metro
        # time.sleep(5)
        # mav_controller.get_telemetry()
        # mav_controller.disarm()
        print("Controle MAVLink inicializado. Implementar lógica de navegação aqui.")
    except Exception as e:
        print(f"Erro ao inicializar o controle MAVLink: {e}")
    finally:
        # if 'mav_controller' in locals():
        #     mav_controller.close()
        pass
