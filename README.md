# Object Detection with YOLO and Speech

A real-time object detection application using YOLOv3-tiny that detects objects through your webcam and provides:
- Live object detection with bounding boxes
- Text-to-speech announcements of detected objects
- Nutritional facts for detected food items via API

## Features

- **Real-time Detection**: Uses YOLOv3-tiny for fast object detection
- **Voice Feedback**: Text-to-speech announces what objects were detected
- **Food Facts**: Automatically fetches nutritional information for food items
- **80+ Object Classes**: Can detect common objects like people, phones, laptops, cups, bottles, food items, and more

## Requirements

- Python 3.13+
- Webcam
- Windows OS (paths configured for Windows)

## Installation

1. Create a virtual environment:
```bash
python -m venv objdet_env
```

2. Activate the environment:
```bash
objdet_env\Scripts\activate
```

3. Install required packages:
```bash
pip install opencv-contrib-python cvlib gtts pygame requests tensorflow keras progressbar2
```

## Usage

### Quick Start with Batch Files

Double-click or run:
- `run_app.bat` - Full application with speech and food facts
- `run_test.bat` - Simple test without speech features

### Command Line

```bash
python main1.py
```

### Controls

- The webcam window will open automatically
- Objects are detected in real-time with colored bounding boxes
- Press **'q'** to stop detection and hear the summary

### How it Works

1. Opens your default webcam (camera index 0)
2. Continuously detects objects using YOLOv3-tiny model
3. Draws bounding boxes around detected objects
4. When you press 'q':
   - Closes the camera
   - Announces detected objects via text-to-speech
   - Fetches nutritional data for food items from CalorieNinjas API
   - Displays nutritional information

## Files

- `main1.py` - Main application with all features
- `test_simple.py` - Simplified version without speech/API
- `food_facts.py` - Nutritional data fetcher
- `run_app.bat` - Windows batch file to run main app
- `run_test.bat` - Windows batch file to run simple test
- `sounds/` - Directory for generated speech audio files

## Configuration

### Change Camera
If you have multiple cameras, modify line 37 in `main1.py`:
```python
video = cv2.VideoCapture(0)  # Change 0 to 1, 2, etc.
```

### API Key
The CalorieNinjas API key is included in `food_facts.py`. For production use, replace with your own key from [calorieninjas.com](https://calorieninjas.com/)

## Troubleshooting

### Camera Not Opening
- Ensure no other application is using the webcam
- Try changing the camera index (0, 1, 2)

### Module Not Found Errors
- Make sure all dependencies are installed
- Activate the virtual environment before running

### YOLO Model Downloads
First run will download YOLOv3-tiny model files (~35MB). This is automatic and only happens once.

## Credits

- Object Detection: cvlib library
- YOLO Model: YOLOv3-tiny by Joseph Redmon
- Nutritional Data: CalorieNinjas API
- Speech: Google Text-to-Speech (gTTS)

## License

MIT License - Feel free to use and modify!
