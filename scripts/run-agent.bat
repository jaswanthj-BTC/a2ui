@echo off
REM Navigate to the agent directory
cd /d %~dp0\..\agent || exit /b 1

REM Run the agent using uv
python __main__.py --host localhost --port 10002
