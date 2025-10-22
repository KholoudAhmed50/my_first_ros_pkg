#!/usr/bin/env python3
import rospy
from my_first_pkg.msg import MyMsg  # Make sure this matches your package and message name

def callback(msg):
    rospy.loginfo(f"Received: x={msg.x}, y={msg.y}, speed={msg.speed}")

def listener():
    rospy.init_node('listener', anonymous=True)
    rospy.Subscriber('chatter', MyMsg, callback)
    rospy.spin()  # keeps Python from exiting

if __name__ == '__main__':
    listener()
