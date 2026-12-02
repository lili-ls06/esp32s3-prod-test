@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo ========================================
echo  Building apps\prod_test ...
echo ========================================
python build_project.py apps\prod_test fullclean build
echo.
echo Exit code: %errorlevel%
echo.
pause
