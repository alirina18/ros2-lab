#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class InfoPublisher(Node):
    def __init__(self):
        super().__init__('info_publisher')

        # Create publishers for each topic
        self.name_pub = self.create_publisher(String, 'user_name', 10)
        self.height_pub = self.create_publisher(String, 'user_height', 10)
        self.location_pub = self.create_publisher(String, 'user_location', 10)

        # Ask questions one by one
        self.publish_user_info()

    def publish_user_info(self):
        # 1. Name
        name = input("Hello! What is your name? ")
        msg = String()
        msg.data = name
        self.name_pub.publish(msg)
        self.get_logger().info(f"Published name: {name}")

        # 2. Height
        height = input("What is your height (in cm)? ")
        msg.data = height
        self.height_pub.publish(msg)
        self.get_logger().info(f"Published height: {height}")

        # 3. Location
        location = input("Where are you from? ")
        msg.data = location
        self.location_pub.publish(msg)
        self.get_logger().info(f"Published location: {location}")

def main(args=None):
    rclpy.init(args=args)
    node = InfoPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
