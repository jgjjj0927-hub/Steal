@echo off
setlocal enabledelayedexpansion
title PDR Cleanup
color 0C

echo ========================================
echo    PDR CLEANUP
echo ========================================
echo.

net session >nul 2>&1
if %errorLevel% neq 0 (
    echo [ERROR] Run as Administrator!
    pause
    exit /b 1
)

echo [1/8] Killing processes...
taskkill /f /im pdr.exe >nul 2>&1
taskkill /f /im decrypt.exe >nul 2>&1

for /f "tokens=2" %%i in ('tasklist ^| findstr /i "winlogon.exe"') do (
    for /f "tokens=*" %%p in ('wmic process where "ProcessId=%%i" get ExecutablePath /value ^| findstr "ExecutablePath"') do (
        echo %%p | findstr /i "Caches" >nul
        if !errorlevel! equ 0 (
            taskkill /f /pid %%i >nul 2>&1
        )
    )
)

echo [2/8] Removing Run keys...
reg delete "HKCU\Software\Microsoft\Windows\CurrentVersion\Run" /v WindowsDefenderUpdate /f >nul 2>&1
reg delete "HKCU\Software\Microsoft\Windows\CurrentVersion\Run" /v "Windows Logon Helper" /f >nul 2>&1
reg delete "HKCU\Software\Microsoft\Windows\CurrentVersion\Run" /v WindowsSecurity /f >nul 2>&1

echo [3/8] Removing scheduled tasks...
schtasks /Delete /TN "WindowsDefenderUpdate" /F >nul 2>&1
schtasks /Delete /TN "WindowsUpdateTask" /F >nul 2>&1

echo [4/8] Removing startup files...
del /f /a "%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup\WindowsSecurity.exe" >nul 2>&1
del /f /a "%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup\WindowsSecurity.lnk" >nul 2>&1

echo [5/8] Removing WMI subscription...
powershell -NoProfile -Command "try { Get-WmiObject -Namespace root\subscription -Class __EventFilter -Filter \"Name='PDRFilter'\" | Remove-WmiObject } catch {}; try { Get-WmiObject -Namespace root\subscription -Class CommandLineEventConsumer -Filter \"Name='PDRConsumer'\" | Remove-WmiObject } catch {}" >nul 2>&1

echo [6/8] Removing files...
del /f /a "%LOCALAPPDATA%\Microsoft\Windows\Themes\Caches\winlogon.exe" >nul 2>&1
del /f /a "%LOCALAPPDATA%\Microsoft\Windows\Themes\Caches\decrypt.exe" >nul 2>&1
del /f /a "%LOCALAPPDATA%\Microsoft\Windows\Themes\Caches\.master" >nul 2>&1
del /f /a "%WINDIR%\System32\wissUnlock.cmd" >nul 2>&1
del /f /a "%LOCALAPPDATA%\Microsoft\WindowsApps\wissUnlock.cmd" >nul 2>&1
del /f /a "%APPDATA%\wissUnlock.cmd" >nul 2>&1
del /f /a "%TEMP%\pdr_old_wall.txt" >nul 2>&1
del /f /a "%TEMP%\pdr_wallpaper.bmp" >nul 2>&1
del /f /a "%TEMP%\pdr_runtime.log" >nul 2>&1
del /f /a "%LOCALAPPDATA%\.pdr_done" >nul 2>&1

for /d %%d in ("%TEMP%\pdr_*") do rmdir /s /q "%%d" >nul 2>&1

echo [7/8] Restoring policies...
reg delete "HKCU\Software\Microsoft\Windows\CurrentVersion\Policies\System" /v DisableTaskMgr /f >nul 2>&1
reg delete "HKCU\Software\Microsoft\Windows\CurrentVersion\Policies\System" /v DisableCMD /f >nul 2>&1
reg delete "HKCU\Software\Microsoft\Windows\CurrentVersion\Policies\System" /v DisableRegistryTools /f >nul 2>&1
reg delete "HKCU\Software\Policies\Microsoft\Windows\System" /v DisableTaskMgr /f >nul 2>&1

echo [8/8] Removing READ_ME_PDR.txt...
del /s /q "%USERPROFILE%\Desktop\READ_ME_PDR.txt" >nul 2>&1
del /s /q "%USERPROFILE%\Documents\READ_ME_PDR.txt" >nul 2>&1
del /s /q "%USERPROFILE%\Downloads\READ_ME_PDR.txt" >nul 2>&1

echo.
echo ========================================
echo    DONE. Reboot now.
echo ========================================
echo.
echo Processes left:
tasklist | findstr /i "pdr.exe decrypt.exe" 
echo.
paus
"%LOCALAPPDATA%\Microsoft\Windows\Themes\Caches\decrypt.exe" --from-master
