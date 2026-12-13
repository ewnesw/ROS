#!/usr/bin/env python
# Software License Agreement (BSD License)
#
# Copyright (c) 2008, Willow Garage, Inc.
# All rights reserved.
#
# Redistribution and use in source and binary forms, with or without
# modification, are permitted provided that the following conditions
# are met:
#
#  * Redistributions of source code must retain the above copyright
#    notice, this list of conditions and the following disclaimer.
#  * Redistributions in binary form must reproduce the above
#    copyright notice, this list of conditions and the following
#    disclaimer in the documentation and/or other materials provided
#    with the distribution.
#  * Neither the name of Willow Garage, Inc. nor the names of its
#    contributors may be used to endorse or promote products derived
#    from this software without specific prior written permission.
#
# THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS
# "AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT
# LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS
# FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE
# COPYRIGHT OWNER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT,
# INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING,
# BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES;
# LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER
# CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT
# LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN
# ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE
# POSSIBILITY OF SUCH DAMAGE.
#
# Revision $Id$

## Simple talker demo that listens to std_msgs/Strings published 
## to the 'chatter' topic
import math

import rospy
from std_msgs.msg import String
from std_msgs.msg import Int32 
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan
from nav_msgs.msg import Odometry
from tf.transformations import euler_from_quaternion  # not gonna use https://docs.ros.org/en/foxy/Tutorials/Intermediate/Tf2/Quaternion-Fundamentals.html 
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2

pose_state = Odometry() 
robot_rotating = 0 
f_counter = 0 
msg=Twist()

def laser_callback(data):
    rospy.loginfo(data.ranges[0:14])
    rospy.loginfo(data.ranges[344:359])
        
    obstacle_distance = min(   # https://github.com/ROBOTIS-GIT/turtlebot3/blob/main/turtlebot3_example/turtlebot3_example/turtlebot3_obstacle_detection/turtlebot3_obstacle_detection.py
            min(data.ranges[314:359]),
            min(data.ranges[0:44])
    )
    print(obstacle_distance)

    global msg 
    global robot_rotating
    if not robot_rotating:
        if obstacle_distance >= 0.4 : # since there is too much disparity in the result coming from simulation env / virtual machine etc... need to proper define a amrge of error like in the example, but miuch greater in our case
            # we could eventually make a small error correction algorithme based on the mean of n last values for example
            msg.linear.x = 0.1
            rospy.loginfo("vroum")
        else :
            msg.linear.x = 0.0
            rospy.loginfo("slowing down")
    rospy.Publisher('/cmd_vel', Twist, queue_size=1).publish(msg)

def cmd_vel_callback(data):
    rospy.loginfo(data)

def pose_callback(data):
    global pose_state
    global f_counter
    global robot_rotating
    global msg
    #rospy.loginfo(data)
    #rospy.loginfo(pose_state)

    if robot_rotating:
        z_prev_euler = euler_from_quaternion([data.pose.pose.orientation.x,data.pose.pose.orientation.y,data.pose.pose.orientation.z,data.pose.pose.orientation.w])
        z_euler = euler_from_quaternion([pose_state.pose.pose.orientation.x,pose_state.pose.pose.orientation.y,pose_state.pose.pose.orientation.z,pose_state.pose.pose.orientation.w])
        z = round(math.degrees(z_euler[2])-math.degrees(z_prev_euler[2]),3)
        print(z,math.degrees(z_prev_euler[2]),math.degrees(z_euler[2]))
        rospy.loginfo(z)
        if z > 15 or z < -15:   # can't place just Quaternion object beacuse : https://github.com/ros/geometry/blob/noetic-devel/tf/src/tf/transformations.py#L1174
            rospy.loginfo("finished rotating...")
            msg.angular.z = 0
            robot_rotating=0
        return

    x = round(((pose_state.pose.pose.position.x**2)-(data.pose.pose.position.x**2)),3) #since axes can be negatives using square 2 to put them on positive axis 
    y = round(((pose_state.pose.pose.position.y**2)-(data.pose.pose.position.y**2)),3)
    if  x < 0.001 and  y < 0.001:
        rospy.loginfo("robot not moving")
        if f_counter >90: # freq is defined as 30Hz so 1/30 ~= 0.03 so to wait 3s need 90cycles rostopic hz /odom
            rospy.loginfo("reached waiting point, rotating...")
            robot_rotating = 1
            msg.angular.z = 0.1
        else : 
            f_counter+=1
    else:
        rospy.loginfo("robot moving")
        f_counter = 0  # this reset is just to "hack" the init of the simulation since there is 25Hz of diff between /odom and /scan
    pose_state = data

def listener():

    # In ROS, nodes are uniquely named. If two nodes with the same
    # name are launched, the previous one is kicked off. The
    # anonymous=True flag means that rospy will choose a unique
    # name for our 'listener' node so that multiple listeners can
    # run simultaneously.
    rospy.init_node('listener', anonymous=True)
    s = rospy.Subscriber('scan', LaserScan, laser_callback)
    c = rospy.Subscriber('cmd_vel', Twist, cmd_vel_callback)
    p = rospy.Subscriber('odom', Odometry, pose_callback)

    # spin() simply keeps python from exiting until this node is stopped
    rospy.spin()

if __name__ == '__main__':
    listener()
