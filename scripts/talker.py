#!/usr/bin/env python3
import rospy
from my_first_pkg.msg import MyMsg

def talker():
    pub = rospy.Publisher('custom_chatter', MyMsg, queue_size=10)
    rospy.init_node('talker', anonymous=True)
    rate = rospy.Rate(1)  # 1 Hz
    while not rospy.is_shutdown():
        msg = MyMsg()
        msg.data = "Hello from custom message!"
        rospy.loginfo(msg.data)
        pub.publish(msg)
        rate.sleep()

if __name__ == '__main__':
    try:
        talker()
    except rospy.ROSInterruptException:
        pass
