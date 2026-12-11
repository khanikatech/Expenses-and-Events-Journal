@echo off
cd /d "%~dp0.."
node tools\license-tool.js desk
echo.
pause
