@echo off

cd /d "%~dp0"

call ".venv\Scripts\activate.bat"

python -m pytest -v -s testClasses/SwagLabLoginTest6.py -n 2 --html=Reports/SwagLabs.html --self-contained-html

pause