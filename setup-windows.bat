@echo off
echo Setting up Agentic AI with MCP and Strands for Windows...

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher from https://python.org
    pause
    exit /b 1
)

REM Check if pip is available
pip --version >nul 2>&1
if errorlevel 1 (
    echo Error: pip is not available
    echo Please ensure pip is installed with Python
    pause
    exit /b 1
)

REM Create virtual environment if it doesn't exist
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Upgrade pip
echo Upgrading pip...
python -m pip install --upgrade pip

REM Install Windows-specific requirements
echo Installing Windows-specific requirements...
pip install -r requirements-windows.txt

REM Install additional Windows dependencies
echo Installing Windows-specific system dependencies...
pip install pywin32 wmi psutil

echo.
echo Setup complete! 
echo.
echo To activate the environment in the future, run:
echo   venv\Scripts\activate.bat
echo.
echo To run the teacher's assistant example:
echo   cd strands_multi_agent_example
echo   python teachers_assistant.py
echo.
pause