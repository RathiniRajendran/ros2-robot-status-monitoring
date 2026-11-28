import rclpy
from rclpy.node import Node
from std_msgs.msg import String
import random


class RobotStatusPublisher(Node):

    def __init__(self):
        super().__init__('robot_status_publisher')

        self.publisher_ = self.create_publisher(
            String,
            '/robot_1/status',
            10
        )

        self.battery = 100

        self.timer = self.create_timer(1.0, self.publish_status)

        self.get_logger().info('Robot Status Publisher Started')

    def publish_status(self):

        speed = random.uniform(0.0, 2.0)

        if speed > 0.1:
            state = 'moving'
        else:
            state = 'idle'

        msg = String()

        msg.data = (
            f'robot_id=robot_1, '
            f'battery={self.battery}, '
            f'speed={speed:.2f}, '
            f'state={state}'
        )

        self.publisher_.publish(msg)

        self.get_logger().info(f'Published: {msg.data}')

        self.battery -= 2

        if self.battery <= 0:
            self.battery = 100


def main(args=None):

    rclpy.init(args=args)

    node = RobotStatusPublisher()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
