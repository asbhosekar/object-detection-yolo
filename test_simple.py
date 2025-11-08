import cv2
import cvlib as cv
from cvlib.object_detection import draw_bbox

# Test with webcam
video = cv2.VideoCapture(0)

if not video.isOpened():
    print("Error: Could not open camera")
    exit()

print("Camera opened successfully!")
print("Press 'q' to quit")
print("Detecting objects using YOLOv3-tiny (faster, smaller model)...")

detected_objects = set()

while True:
    ret, frame = video.read()
    
    if not ret or frame is None:
        print("Error: Failed to capture frame")
        break
    
    # Use YOLOv3-tiny for faster detection
    bbox, label, conf = cv.detect_common_objects(frame, model='yolov3-tiny')
    
    output_image = draw_bbox(frame, bbox, label, conf)
    
    # Show detection window
    cv2.imshow("Object Detection - Press 'q' to quit", output_image)
    
    # Collect unique detected objects
    for item in label:
        if item not in detected_objects:
            detected_objects.add(item)
            print(f"Detected: {item}")
    
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# Cleanup
video.release()
cv2.destroyAllWindows()

print("\n=== Detection Summary ===")
if detected_objects:
    print(f"Found {len(detected_objects)} unique objects:")
    for obj in detected_objects:
        print(f"  - {obj}")
else:
    print("No objects detected")
