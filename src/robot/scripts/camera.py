import rospy
from cv_bridge import CvBridge
from sensor_msgs.msg import Image
from std_msgs.msg import Int32 
from ultralytics import YOLO

rospy.init_node("ultralytics")
bridge = CvBridge()
model = YOLO("yolo26n.pt")
publisher = rospy.Publisher("/ball_detected", Int32, queue_size=5)

def callback(message):
    """Detect objects in one frame and publish the frame with the boxes drawn."""
    msg = 0
    image = bridge.imgmsg_to_cv2(message, desired_encoding="bgr8")  # Ultralytics expects BGR
    result = model(image)[0]
    annotated = result.plot() 

    for cls, score in zip(result.boxes.cls, result.boxes.conf):
        print(result.names[int(cls)], float(score))
        if result.names[int(cls)] == "sports ball" and score > 0.5:
            msg = 1          
    publisher.publish(msg)


# queue_size=1 and a 16 MB buffer: process the newest frame instead of a growing backlog
rospy.Subscriber("/camera/rgb/image_raw", Image, callback, queue_size=1, buff_size=2**24)
rospy.spin()
