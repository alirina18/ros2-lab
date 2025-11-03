#! /usr/bin/env python3
#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class CirclePublisher(Node):
    def __init__(self):
        super().__init__('circle_publisher')  # Registers your node
        self.publisher_ = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        timer_period = 0.5  # seconds
        self.timer = self.create_timer(timer_period, self.publish_velocity)
        self.get_logger().info('CirclePublisher node has started.')

    def publish_velocity(self):
        msg = Twist()
        msg.linear.x = 2.0   # Forward speed
        msg.angular.z = 1.0  # Rotation speed
        self.publisher_.publish(msg)
        self.get_logger().info('Publishing circular motion command')

def main(args=None):
    rclpy.init(args=args)
    node = CirclePublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()

