@echo off
title BC Tech Support
cd /d "%~dp0"
echo Starting BC Tech Support server...
start "" http://127.0.0.1:5050
python app.py
pause
