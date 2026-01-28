import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from std_msgs.msg import Bool
from cv_bridge import CvBridge
import cv2

class MotionDetector(Node):
    def __init__(self):
        super().__init__('motion_detector')

        self.bridge = CvBridge()
        self.prev_frame = None

        self.sub = self.create_subscription(
            Image,
            '/camera/image',
            self.callback,
            10
        )

        self.pub = self.create_publisher(
            Bool,
            '/motion_detected',
            10
        )

    def callback(self, msg):
        frame = self.bridge.imgmsg_to_cv2(msg, 'bgr8')
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # 🔹 Smaller blur → keeps small head motion
        gray = cv2.GaussianBlur(gray, (11, 11), 0)

        if self.prev_frame is None:
            self.prev_frame = gray
            return

        # 🔹 Frame differencing
        diff = cv2.absdiff(self.prev_frame, gray)

        # 🔹 Lower threshold → subtle motion detection
        thresh = cv2.threshold(diff, 15, 255, cv2.THRESH_BINARY)[1]

        # 🔹 Count changed pixels (captures slow/small motion)
        changed_pixels = cv2.countNonZero(thresh)

        contours, _ = cv2.findContours(
            thresh,
            cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE
        )

        motion_detected = False

        # 🔹 Pixel-based detection (head movement)
        if changed_pixels > 1200:
            motion_detected = True

        # 🔹 Contour-based detection (bigger motion)
        for contour in contours:
            if cv2.contourArea(contour) < 500:
                continue

            (x, y, w, h) = cv2.boundingRect(contour)
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0, 255), 2)
            motion_detected = True

        if motion_detected:
            self.get_logger().info("🚨 Motion Detected!")

        # 🔹 Publish motion state
        msg_out = Bool()
        msg_out.data = motion_detected
        self.pub.publish(msg_out)

        # 🔹 Display window
        cv2.imshow("Motion Detection", frame)
        cv2.waitKey(1)

        self.prev_frame = gray

def main(args=None):
    rclpy.init(args=args)
    node = MotionDetector()
    rclpy.spin(node)
    cv2.destroyAllWindows()
    rclpy.shutdown()

