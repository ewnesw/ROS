Zebi

#!/usr/bin/env python3

import math
import rospy

from geometry_msgs.msg import Twist
from nav_msgs.msg import Odometry
from std_msgs.msg import Int32
from tf.transformations import euler_from_quaternion


def angle_difference(a, b):
    return math.atan2(math.sin(a - b), math.cos(a - b))


class Explorer:
    def __init__(self):
        rospy.init_node("exploration")

        self.cmd_pub = rospy.Publisher(
            "/cmd_vel", Twist, queue_size=10
        )

        self.obstacle = 1
        self.direction = 1
        self.yaw = None

        self.last_scan_time = None
        self.last_odom_time = None

        self.turning = False
        self.target_yaw = None

        self.speed = 0.10
        self.turn_speed = 0.35
        self.turn_angle = math.radians(80)

        rospy.Subscriber(
            "/obstacle_detection",
            Int32,
            self.obstacle_callback
        )

        rospy.Subscriber(
            "/turn_direction",
            Int32,
            self.direction_callback
        )

        rospy.Subscriber(
            "/odom",
            Odometry,
            self.odom_callback
        )

        rospy.on_shutdown(self.stop)

    def obstacle_callback(self, msg):
        self.obstacle = msg.data
        self.last_scan_time = rospy.get_time()

    def direction_callback(self, msg):
        self.direction = 1 if msg.data >= 0 else -1

    def odom_callback(self, msg):
        q = msg.pose.pose.orientation

        quaternion = [q.x, q.y, q.z, q.w]
        _, _, self.yaw = euler_from_quaternion(quaternion)

        self.last_odom_time = rospy.get_time()

    def stop(self):
        self.cmd_pub.publish(Twist())

    def run(self):
        rate = rospy.Rate(10)

        while not rospy.is_shutdown():
            cmd = Twist()
            now = rospy.get_time()

            # Arret si aucun capteur disponible ou donnees anciennes.
            sensors_ok = (
                self.yaw is not None
                and self.last_scan_time is not None
                and self.last_odom_time is not None
                and now - self.last_scan_time < 1.0
                and now - self.last_odom_time < 1.0
            )

            if not sensors_ok:
                rospy.logwarn_throttle(
                    3, "Attente du LiDAR et de l'odometrie."
                )
                self.cmd_pub.publish(cmd)
                rate.sleep()
                continue

            if not self.turning and self.obstacle:
                self.turning = True
                self.target_yaw = self.yaw + (
                    self.direction * self.turn_angle
                )

                rospy.loginfo("Obstacle : rotation.")

            if self.turning:
                remaining = angle_difference(
                    self.target_yaw, self.yaw
                )

                if abs(remaining) < math.radians(5):
                    self.turning = False
                    rospy.loginfo("Rotation terminee.")

                else:
                    cmd.angular.z = (
                        self.turn_speed if remaining > 0
                        else -self.turn_speed
                    )

            elif not self.obstacle:
                cmd.linear.x = self.speed

            self.cmd_pub.publish(cmd)
            rate.sleep()


if __name__ == "__main__":
    try:
        explorer = Explorer()
        explorer.run()
    except rospy.ROSInterruptException:
        pass