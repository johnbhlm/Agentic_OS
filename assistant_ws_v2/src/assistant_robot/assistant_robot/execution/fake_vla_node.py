import time
import rclpy
from rclpy.node import Node
from rclpy.action import ActionServer
from assistant_robot_msgs.action import ActionVLA


class FakeVLANode(Node):
    def __init__(self):
        super().__init__('fake_vla')
        self.test_status = False
        self._action_server = ActionServer(
            self,
            ActionVLA,
            'vla_actions',
            self._execute_callback,
        )
        self.get_logger().info("🦾 Fake VLA Action Server ready and listening...")

    def _execute_callback(self, goal_handle):
        request = goal_handle.request
        self.get_logger().info(
            f"📡 Received VLA action (id={request.action_id}): action_type={request.action_type}, target_object={request.target_object}, target_location={request.target_location}, gripper_hand={request.gripper_hand}, fixed_hand={request.fixed_hand}"
        )

        time.sleep(10)

        result = ActionVLA.Result()

        if self.test_status:
            result.success = False
            result.final_state = 9
            result.error_code = 9
            result.result_msg = "mock failed"
            self.test_status = False
            goal_handle.abort()
            self.get_logger().info(
                f"❌ Failed VLA action id={request.action_id}, error_code={result.error_code}."
            )
        else:
            result.success = True
            result.final_state = 0
            result.error_code = 0
            result.result_msg = "mock succeed"
            self.test_status = True
            goal_handle.succeed()
            self.get_logger().info(
                f"✅ Succeed VLA action id={request.action_id}, final_state={result.final_state}."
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
