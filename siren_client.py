import rclpy
from rclpy.node import Node
from std_msgs.msg import Bool
from std_srvs.srv import SetBool

class SirenClient(Node):
    def __init__(self):
        super().__init__('siren_client')
        self.cli = self.create_client(SetBool, '/trigger_siren')
        self.sub = self.create_subscription(
            Bool, '/motion_detected', self.callback, 10
        )

    def callback(self, msg):
        if not self.cli.wait_for_service(timeout_sec=1.0):
            return
        req = SetBool.Request()
        req.data = msg.data
        self.cli.call_async(req)

def main(args=None):
    rclpy.init(args=args)
    node = SirenClient()
    rclpy.spin(node)
    rclpy.shutdown()
