import time
import rclpy
from rclpy.node import Node
from rclpy.action import ActionServer
from assistant_robot_msgs.action import VLACommand


class FakeVLANode(Node):
    def __init__(self):
        super().__init__('fake_vla')
        self.test_status = False
        self._action_server = ActionServer(
            self,
            VLACommand,
            'vla_actions',
            self._execute_callback,
        )
        self.get_logger().info("🦾 Fake VLA Action Server ready and listening...")

    def _execute_callback(self, goal_handle):
        request = goal_handle.request
        self.get_logger().info(
            f"📡 Received VLA action (id={request.action_id}): action={request.action}, object_1={request.object_1}, object_2={request.object_2}"
        )

        time.sleep(10)

        result = VLACommand.Result()
        result.action_id = request.action_id

        if self.test_status:
            result.status_id = 9
            self.test_status = False
            goal_handle.abort()
            self.get_logger().info(
                f"❌ Failed VLA action id={request.action_id}, status_id={result.status_id}."
            )
        else:
            result.status_id = 0
            self.test_status = True
            goal_handle.succeed()
            self.get_logger().info(
                f"✅ Succeed VLA action id={request.action_id}, status_id={result.status_id}."
            )

        return result


def main(args=None):
    rclpy.init(args=args)
    node = FakeVLANode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
