#! /usr/bin/env python3
import rclpy
from rclpy.node import Node
from turtlesim.msg import Pose
class PoseReader(Node):
	def __init__(self):
		super().__init__('PoseReader')
		self.subscription = self.create_subscription(Pose, '/turtle1/pose', self.listener_callback, 10)
		self.subscription

	def listener_callback(self, msg):
		self.get_logger().info(f'x: {msg.x:.2f}, y:{msg.y:.2f}, theta: {msg.theta:.2f}, '
					f'linear_vel: {msg.linear_velocity:.2f}, angular_vel: {msg.angular_velocity:.2f}')
def main(args=None):
	rclpy.init(args=args)
	node = PoseReader()
	rclpy.spin(node)
	node.destory_node()
	rclpy.shutdown()
if __name__ == '__main__':
	main()
