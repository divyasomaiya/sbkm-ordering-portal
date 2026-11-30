@echo off
cd /d "%~dp0"
where node >nul 2>nul || (echo Install Node.js 22.13 or newer first. & pause & exit /b 1)
echo Opening the local SBKM demo. Keep this window open.
node server\local.mjs
pause
