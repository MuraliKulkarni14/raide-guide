@echo off
set "RC=%~dp0RaidCapture.ps1"
powershell -NoProfile -ExecutionPolicy Bypass -Command "$s=(New-Object -ComObject WScript.Shell).CreateShortcut([Environment]::GetFolderPath('Startup')+'\Raid Capture.lnk'); $s.TargetPath='powershell.exe'; $s.Arguments='-NoProfile -ExecutionPolicy Bypass -File '+[char]34+$env:RC+[char]34; $s.WindowStyle=7; $s.Save()"
echo Raid capture will start with Windows.
pause
