import rclpy
from rclpy.node import Node
from std_srvs.srv import SetBool
import subprocess
import os

class SirenServer(Node):
    def __init__(self):
        super().__init__('siren_server')
        self.srv = self.create_service(SetBool, '/trigger_siren', self.callback)
        self.sound_process = None
        self.timer = None
        self.sound_file = os.path.expanduser(
            '~/ros2_ws/sounds/siren-noise-01.wav'
        )

    def callback(self, request, response):
        if request.data:
            if self.sound_process is None:
                self.get_logger().info("🚨🚨 SIREN ON 🚨🚨")
                self.sound_process = subprocess.Popen(
                    ['aplay', self.sound_file]
                )
                # 🔹 Auto-off after 5 seconds
                self.timer = self.create_timer(5.0, self.auto_off)

            response.message = "Siren activated"
        else:
            self.stop_siren()
            response.message = "Siren deactivated"

        response.success = True
        return response

    def auto_off(self):
        self.get_logger().info("⏱ Auto-off siren")
        self.stop_siren()
        self.timer.cancel()

    def stop_siren(self):
        if self.sound_process:
            self.sound_process.terminate()
            self.sound_process = None
            self.get_logger().info("🔕 Siren OFF")

def main(args=None):
    rclpy.init(args=args)
    node = SirenServer()
    rclpy.spin(node)
    rclpy.shutdown()

