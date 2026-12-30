@echo off
cd /d "%~dp0"
python -m pip install -r requirements.txt || (pause & exit /b 1)
python -m streamlit run app.py
pause
