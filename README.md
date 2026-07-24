# YOLO Object Detection Project

A comprehensive object detection system using YOLO (You Only Look Once) models for real-time video processing and image analysis.

## Features

- **Real-time Video Detection**: Process video files with YOLOv3-tiny for fast detection
- **Image Detection**: High-accuracy object detection on static images using YOLOv8
- **Webcam Detection**: Live object detection from webcam feed
- **Multiple YOLO Models**: Support for both YOLOv3 and YOLOv8 architectures

## Project Structure

```
object detection final - Copy/
├── Object Identification/
│   ├── cfg/
│   │   └── yolov3-tiny.cfg          # YOLOv3 configuration
│   ├── weight/
│   │   └── yolov3-tiny.weights      # YOLOv3 model weights
│   └── YOLO-Real-Time-Object-Detection-master/
│       ├── real_time_yolo_detector1.py    # Video detection script
│       ├── image detection.py             # Image detection script
│       ├── real_time_yolo_webcam.py       # Webcam detection script
│       ├── coco.names                     # Object class names
│       ├── yolov8s.pt                     # YOLOv8 model
│       ├── uk.mp4                         # Sample video
│       └── download.jpeg                  # Sample image
└── README.md
```

## Requirements

```bash
pip install opencv-python
pip install ultralytics
pip install numpy
```

## Usage

### 1. Image Detection (YOLOv8)
```bash
python "Object Identification/YOLO-Real-Time-Object-Detection-master/image detection.py"
```
- Uses YOLOv8 for high-accuracy detection
- Processes static images
- Displays results with bounding boxes

### 2. Video Detection (YOLOv3-tiny)
```bash
python "Object Identification/YOLO-Real-Time-Object-Detection-master/real_time_yolo_detector1.py"
```
- Uses YOLOv3-tiny for fast real-time processing
- Processes video files
- Shows FPS counter
- Press ESC to exit

### 3. Webcam Detection
```bash
python "Object Identification/YOLO-Real-Time-Object-Detection-master/real_time_yolo_webcam.py"
```
- Live detection from webcam
- Real-time object tracking

## Models Used

- **YOLOv3-tiny**: Lightweight model for real-time video processing
- **YOLOv8s**: State-of-the-art model for accurate image detection

## Controls

- **ESC**: Exit video/webcam detection
- **Any key**: Close image detection window

## Configuration

- **Confidence threshold**: 0.4 (image detection), 0.2 (video detection)
- **Input size**: 416x416 (YOLOv3), auto (YOLOv8)
- **Classes**: 80 COCO dataset classes

## Supported Objects

The system can detect 80 different object classes including:
- People, vehicles, animals
- Household items, electronics
- Sports equipment, food items
- And many more (see coco.names file)

## Performance

- **YOLOv3-tiny**: ~30-60 FPS (depending on hardware)
- **YOLOv8s**: High accuracy with moderate speed

## Troubleshooting

1. **Model download issues**: Ensure internet connection for automatic model download
2. **Path errors**: Run scripts from the project root directory
3. **Camera not found**: Check webcam connection for live detection

## Author

Lokesh Chapate - Object Detection Project
