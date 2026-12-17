@echo off
setlocal
cd /d "%~dp0"
where py >nul 2>nul
if errorlevel 1 goto python
py -3 -B verify.py %*
goto result
:python
where python >nul 2>nul
if errorlevel 1 goto missing
python -B verify.py %*
:result
set "rc=%ERRORLEVEL%"
if not "%rc%"=="0" echo Verification failed. See the first error above.
if "%~1"=="" pause
exit /b %rc%
:missing
echo Python 3.12 is needed. No software was installed.
pause
exit /b 1
