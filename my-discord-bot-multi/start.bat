@echo off
cd /d "%~dp0"

python -m pip install --upgrade pip
pip install -r requirements.txt

:loop
    echo Starting Discord bots...
    python main.py
    echo Bots exited with errorlevel %ERRORLEVEL%. Restarting in 5 seconds...
    timeout /t 5 /nobreak >nul
goto loop
