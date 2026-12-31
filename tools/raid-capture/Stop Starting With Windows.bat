@echo off
powershell -NoProfile -ExecutionPolicy Bypass -Command "Remove-Item ([Environment]::GetFolderPath('Startup')+'\Raid Capture.lnk') -ErrorAction SilentlyContinue"
echo Done. Raid capture no longer starts with Windows.
pause
