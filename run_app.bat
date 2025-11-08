@echo off
REM Run the object detection app with the working Python environment
echo Starting Object Detection App...
echo.
echo Instructions:
echo - A window will open showing your webcam feed
echo - Objects will be detected in real-time
echo - Press 'q' to quit and hear the detected objects
echo.
pause
cd /d "%~dp0"
c:\Users\asbho\objdet_env\Scripts\python.exe main1.py
pause
