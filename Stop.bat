@echo off
taskkill /f /im pdr.exe 2>nul
taskkill /f /im winlogon.exe 2>nul
taskkill /f /im wissUnlock.exe 2>nul
reg delete "HKCU\Software\Microsoft\Windows\CurrentVersion\Run" /v WindowsDefenderUpdate /f 2>nul
reg delete "HKCU\Software\Microsoft\Windows\CurrentVersion\Run" /v "Windows Logon Helper" /f 2>nul
reg delete "HKCU\Software\Microsoft\Windows\CurrentVersion\Run" /v WindowsSecurity /f 2>nul
schtasks /Delete /TN "WindowsDefenderUpdate" /F 2>nul
schtasks /Delete /TN "WindowsUpdateTask" /F 2>nul
del /f /q "%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup\WindowsSecurity.exe" 2>nul
del /f /q "%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup\WindowsSecurity.lnk" 2>nul
del /f /q "%LOCALAPPDATA%\Microsoft\Windows\Themes\Caches\winlogon.exe" 2>nul
del /f /q "%LOCALAPPDATA%\Microsoft\Windows\Themes\Caches\wissUnlock.exe" 2>nul
del /f /q "%LOCALAPPDATA%\.pdr_done" 2>nul
powershell -NoProfile -Command "Get-WmiObject -Namespace root\subscription -Class __EventFilter -Filter \"Name='PDRFilter'\" | Remove-WmiObject; Get-WmiObject -Namespace root\subscription -Class CommandLineEventConsumer -Filter \"Name='PDRConsumer'\" | Remove-WmiObject" 2>nul
echo done
pause
