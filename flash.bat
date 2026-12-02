@echo off
chcp 65001 >nul
cd /d "%~dp0"
set /p COMPORT=请输入串口(例如 COM5): 
python build_project.py apps\prod_test -p %COMPORT% flash monitor
echo.
pause
