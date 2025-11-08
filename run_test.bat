@echo off
REM Run the simple test without speech/food facts
echo Starting Simple Object Detection Test...
echo.
echo Instructions:
echo - A window will open showing your webcam feed
echo - Objects will be detected and printed to console
echo - Press 'q' to quit and see the summary
echo.
pause
cd /d "%~dp0"
c:\Users\asbho\objdet_env\Scripts\python.exe test_simple.py
pause
