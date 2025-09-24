# #! /usr/bin/env python3

# import rospy

# from std_msgs.msg import String
# from geometry_msgs.msg import Twist
# from sensor_msgs.msg import Image

# import cv2 as cv
# from cv_bridge import CvBridge, CvBridgeError

# class followLine():
   
#     def __init__(self):
#         rospy.loginfo("initialized")
#         self.Kp = 100
#         self.Kd = 50
#         self.robotSpeed = 0.5 #m/s
#         self.lineLoc = 0
#         self.error = 0
#         self.lastError = 0
#         self.move = Twist()

#         rospy.init_node('topic_publisher')
#         inputImage = rospy.Subscriber("/robot/camera1/image_raw", Image, self.processImage)
#         self.pub = rospy.Publisher('/cmd_vel', Twist, queue_size=1)
#         self.rate = rospy.Rate(2)

#         while not rospy.is_shutdown():
#             self.pub.publish(self.move)
#             self.rate.sleep()

#     def processImage(self, image):
#         rospy.loginfo("image processing")
#         cvBridge = CvBridge()

#         try:
#             cvImage = cvBridge.imgmsg_to_cv2(image, desired_encoding="bgr8")
#         except CvBridgeError as e:
#             rospy.logerr(e)

#         gray = cv.cvtColor(cvImage, cv.COLOR_BGR2GRAY)
#         THRESHOLD = 100 #From looking at printed frame
#         _, threshold = cv.threshold(gray, THRESHOLD, 255, cv.THRESH_BINARY)
#         height, width = threshold.shape

        
#         left = 0
#         right = 0
#         self.lastError = self.error
#         for x in range(1, width):
#             if threshold[height - 1, x-1] - threshold[height - 1, x] == 255:
#                 left = x
#             elif threshold[height - 1, x-1] - threshold[height - 1, x] == 1:
#                 right = x

#         self.lineLoc = (left + right) / 2.0 #middle of line
#         #error is deviation from middle of screen 
#         self.error = width / 2.0 - self.lineLoc
#         proportional = self.Kp * self.error
#         if self.lastError != 0:
#             derivative = self.Kd * (self.error - self.lastError)
#         else: 
#             derivative = 0

#         #rotation = proportional + derivative
#         rotation = 0.5
#         self.move(rotation)

#     def move(self, rotation):   
#         self.move.linear.x = self.robotSpeed #forward / backward velocity (m/s)
#         self.move.angular.z = rotation #rotational velocity in rad/s, ccw is positive

# if __name__ == "__main__":
#     rospy.loginfo("running")
#     rospy.init_node('camera_read', anonymous = False)
#     followLine = followLine()
#     followLine.startLineFollow()