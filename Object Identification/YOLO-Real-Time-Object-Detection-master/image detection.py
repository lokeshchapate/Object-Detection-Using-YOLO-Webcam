import cv2
from ultralytics import YOLO

# Load the YOLO model
model = YOLO('yolov8s.pt')  # This will download to YOLO's cache directory automatically

# Load the image
image_path = "Object Identification/YOLO-Real-Time-Object-Detection-master/download.jpeg"
image = cv2.imread(image_path)

# Perform inference
results = model(image)

# Process results
for result in results:
    # Get class names
    class_names = result.names

    # Iterate over each detected box
    for box in result.boxes:
        if box.conf[0] > 0.4:  # Confidence threshold
            # Get coordinates
            [x1, y1, x2, y2] = box.xyxy[0].int().tolist()

            # Get class index and name
            cls = int(box.cls[0])
            class_name = class_names[cls]

            # Draw bounding box and label
            cv2.rectangle(image, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.putText(image, f'{class_name} {box.conf[0]:.2f}', (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

# Show the image with detections
cv2.imshow('Detected Objects', image)
cv2.waitKey(0)
cv2.destroyAllWindows()