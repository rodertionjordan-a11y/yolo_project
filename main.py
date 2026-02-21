from imageai.Detection import ObjectDetection
import cv2 

detector = ObjectDetection()


detector.setModelTypeAsYOLOv3()
detector.setModelPath("yolov3.pt")
detector.loadModel()


detections = detector.detectObjectsFromImage(input_image="test.jpg", output_image_path="itog.jpg", minimum_percentage_probability=30)

print(detections)

def detect_objects_on_road(x):
    return x.values()

#print(detect_objects_on_road(detections))
