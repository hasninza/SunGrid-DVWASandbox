@echo off
setlocal
set "SCRIPT_DIR=%~dp0"
py -3 "%SCRIPT_DIR%host\verify.py" %*
exit /b %ERRORLEVEL%
