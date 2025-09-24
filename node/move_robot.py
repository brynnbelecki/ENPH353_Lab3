## @package follow line
#  Processes image data from rospy camera so that robot follows line on course
#

#! /usr/bin/env python3

import rospy
from geometry_msgs.msg import Twist
from sensor_msgs.msg import Image

import cv2 as cv
from cv_bridge import CvBridge, CvBridgeError
import time

error = 0
kp = 0.0013
kd = 0.01
min_interval = .2
last_processed_time = time.time()

test = -1

move = Twist()
cvBridge = CvBridge()

def process(image):
    global last_processed_time
    current_time = time.time()
    if current_time - last_processed_time >= min_interval:

        print("loop")
        try:
            cvImage = cvBridge.imgmsg_to_cv2(image, desired_encoding="bgr8")
        except CvBridgeError as e:
            rospy.logerr(e)


        gray = cv.cvtColor(cvImage, cv.COLOR_BGR2GRAY)
        filename = "/Brynn/GrayOutput/gray.png"
        cv.imwrite(filename, gray)
        
        THRESHOLD = 100 #From looking at printed frame
        _, threshold = cv.threshold(gray, THRESHOLD, 255, cv.THRESH_BINARY)
        height, width = threshold.shape

        left = 0
        right = 0
        global error
        lastError = error 
        found = False
        y = height - 3
        for x in range(1, width):
            if threshold[y - 1, x-1] - threshold[y - 1, x] == 255:            
                left = x
            elif threshold[y - 1, x-1] - threshold[y - 1, x] == 1:                    
                right = x
                if right - left > 10:
                    found = True

        print("left")
        print(left)
        print("right")
        print(right)

        lineLoc = (left + right) / 2.0 #middle of line
        #print(lineLoc)
        #error is deviation from middle of screen 
        error = width / 2.0 - lineLoc
        #print(error)
        
        proportional = kp * error 
        if error == width / 2.0: 
            proportional *= -1
        if abs(error) > 300:
            proportional *= 3
        global move
        move.linear.x = 0.1
        print(proportional)
        move.angular.z = proportional
        
        if lastError != 0:
            derivative = kd * (error - lastError)
        else: 
            derivative = 0

        cv.waitKey(3) #to prevent refresh errors / freezing

        
        pub.publish(move)

        last_processed_time = current_time

rospy.init_node('topic_publisher')
pub = rospy.Publisher('/cmd_vel', Twist, 
  queue_size=1)
rate = rospy.Rate(30)

while not rospy.is_shutdown():
   inputImage = rospy.Subscriber("/robot/camera1/image_raw", Image, process)
   rate.sleep()

