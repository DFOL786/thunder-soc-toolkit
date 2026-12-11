@echo off
setlocal
cd /d "%~dp0"
echo ================================================
echo THUNDER SOC TOOLKIT - WINDOWS EXE BUILDER
echo ================================================
where python >nul 2>nul
if errorlevel 1 (
  echo ERROR: Python was not found on this BUILD computer.
  echo Install Python 3.10 or newer, then run this file again.
  pause
  exit /b 1
)
echo Installing build dependencies on this computer...
python -m pip install --upgrade pip
if errorlevel 1 goto failed
python -m pip install -r requirements.txt pyinstaller
if errorlevel 1 goto failed
echo Building standalone one-file Windows application...
python -m PyInstaller --noconfirm --clean --onefile --windowed --name Thunder_SOC_Toolkit --collect-all psutil main.py
if errorlevel 1 goto failed
echo.
echo BUILD COMPLETED.
echo EXE: %CD%\dist\Thunder_SOC_Toolkit.exe
echo Copy that EXE to your USB drive and test it on a second Windows PC.
pause
exit /b 0
:failed
echo.
echo BUILD FAILED. Read the error above, then retry.
pause
exit /b 1
