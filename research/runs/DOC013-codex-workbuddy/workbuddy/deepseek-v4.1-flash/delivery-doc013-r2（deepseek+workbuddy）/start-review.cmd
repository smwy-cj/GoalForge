@echo off
setlocal
set "folder=%~dp0"
:find
if exist "%folder%skills\goal-model-building\scripts\serve_model.py" goto launch
for %%I in ("%folder%..") do set "parent=%%~fI\"
if /i "%parent%"=="%folder%" goto missing
set "folder=%parent%"
goto find
:launch
python -B -X utf8 "%folder%skills\goal-model-building\scripts\serve_model.py" "%~dp0." --open --latest
if errorlevel 1 pause
exit /b
:missing
echo Place this delivery inside the GoalForge project or run serve_model.py with its full path.
pause
exit /b 1
