import rospy
from cv_bridge import CvBridge
from sensor_msgs.msg import Image

from ultralytics import YOLO

rospy.init_node("ultralytics")
bridge = CvBridge()
model = YOLO("yolo26n.pt")
publisher = rospy.Publisher("/ultralytics/detection/image", Image, queue_size=5)

def callback(message):
    """Detect objects in one frame and publish the frame with the boxes drawn."""
    image = bridge.imgmsg_to_cv2(message, desired_encoding="bgr8")  # Ultralytics expects BGR
    annotated = model(image)[0].plot()
    publisher.publish(bridge.cv2_to_imgmsg(annotated, encoding="bgr8", header=message.header))

# queue_size=1 and a 16 MB buffer: process the newest frame instead of a growing backlog
rospy.Subscriber("/camera/rgb/image_raw", Image, callback, queue_size=1, buff_size=2**24)
rospy.spin()
