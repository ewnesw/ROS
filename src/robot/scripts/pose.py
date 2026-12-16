Zebi

#!/usr/bin/env python3

import math
import rospy

from sensor_msgs.msg import LaserScan
from std_msgs.msg import Int32


class LaserDetector:
    def __init__(self):
        rospy.init_node("laser_detector")

        self.stop_distance = rospy.get_param(
            "~stop_distance", 0.45
        )

        self.obstacle_pub = rospy.Publisher(
            "/obstacle_detection", Int32, queue_size=10
        )

        self.direction_pub = rospy.Publisher(
            "/turn_direction", Int32, queue_size=10
        )

        rospy.Subscriber(
            "/scan", LaserScan, self.scan_callback,
            queue_size=1
        )

        rospy.loginfo("Detection LiDAR demarree.")

    def sector_distances(self, scan, start_deg, end_deg):
        distances = []

        for i, distance in enumerate(scan.ranges):
            angle = scan.angle_min + i * scan.angle_increment

            # Ramener l'angle entre -180 et +180 degres.
            angle = math.degrees(
                math.atan2(math.sin(angle), math.cos(angle))
            )

            if not start_deg <= angle <= end_deg:
                continue

            # Ignorer NaN et les valeurs hors limites.
            if math.isnan(distance):
                continue

            if math.isinf(distance):
                if distance > 0:
                    distances.append(scan.range_max)
                continue

            if scan.range_min <= distance <= scan.range_max:
                distances.append(distance)

        return distances

    def scan_callback(self, scan):
        front = self.sector_distances(scan, -30, 30)
        left = self.sector_distances(scan, 30, 100)
        right = self.sector_distances(scan, -100, -30)

        # Sans donnees fiables devant, ne pas avancer.
        if not front:
            self.obstacle_pub.publish(Int32(data=1))
            self.direction_pub.publish(Int32(data=1))
            return

        front_distance = min(front)

        obstacle = int(front_distance < self.stop_distance)

        self.obstacle_pub.publish(Int32(data=obstacle))

        left_distance = min(left) if left else 0.0
        right_distance = min(right) if right else 0.0

        # 1 = tourner a gauche ; -1 = tourner a droite.
        direction = 1 if left_distance >= right_distance else -1

        self.direction_pub.publish(Int32(data=direction))

        rospy.loginfo_throttle(
            2,
            "Distance avant : %.2f m | Obstacle : %d",
            front_distance,
            obstacle
        )


if __name__ == "__main__":
    try:
        LaserDetector()
        rospy.spin()
    except rospy.ROSInterruptException:
        pass