#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class InfoSubscriber(Node):
    def __init__(self):
        super().__init__('info_subscriber')

        # Create one subscriber for each topic
        self.name_sub = self.create_subscription(String, 'user_name', self.name_callback, 10)
        self.height_sub = self.create_subscription(String, 'user_height', self.height_callback, 10)
        self.location_sub = self.create_subscription(String, 'user_location', self.location_callback, 10)

    def name_callback(self, msg):
        self.get_logger().info(f"Received name: {msg.data}")

    def height_callback(self, msg):
        self.get_logger().info(f"Received height: {msg.data} cm")

    def location_callback(self, msg):
        self.get_logger().info(f"Received location: {msg.data}")

def main(args=None):
    rclpy.init(args=args)
    node = InfoSubscriber()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
