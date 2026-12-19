@echo off
chcp 65001 >nul
cd /d "%~dp0"
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0_VietHoa\GoCaiDat.ps1" -Game "%~dp0."
pause
