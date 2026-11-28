import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class RobotStatusSubscriber(Node):

    def __init__(self):
        super().__init__('robot_status_subscriber')

        self.subscription = self.create_subscription(
            String,
            '/robot_1/status',
            self.status_callback,
            10
        )

        self.get_logger().info('Robot Status Subscriber Started')

    def status_callback(self, msg):

        # Receive robot status
        self.get_logger().info(f'Received: {msg.data}')

        # Extract information
        try:
            data = {}

            for item in msg.data.split(','):
                key, value = item.strip().split('=')
                data[key] = value

            battery = int(data['battery'])
            speed = float(data['speed'])

            # Check battery level
            if battery < 20:
                self.get_logger().warn(
                    f'LOW BATTERY WARNING: {battery}%'
                )

            # Check robot speed
            if speed > 1.5:
                self.get_logger().error(
                    f'HIGH SPEED ALERT: {speed} m/s'
                )

        except (ValueError, KeyError) as error:
            self.get_logger().error(f'Invalid status message: {error}')


def main(args=None):

    rclpy.init(args=args)

    node = RobotStatusSubscriber()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
