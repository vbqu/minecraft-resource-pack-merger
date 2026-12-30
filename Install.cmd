@echo off
setlocal
set "dest=%LOCALAPPDATA%\Programs\PackWeave"
set "menu=%APPDATA%\Microsoft\Windows\Start Menu\Programs"
echo Install PackWeave for this user and add it to Start?
choice /C YN
if errorlevel 2 exit /b
if not exist "%dest%" mkdir "%dest%" || goto failed
copy /y "%~dp0index.html" "%dest%\index.html" >nul || goto failed
for %%F in (fflate.js LICENSE-fflate LICENSE) do copy /y "%~dp0%%F" "%dest%\%%F" >nul || goto failed
copy /y "%~dp0PackWeave.cmd" "%menu%\PackWeave.cmd" >nul || goto failed
start "" "%dest%\index.html"
exit /b
:failed
echo Setup failed. Extract the entire ZIP and try again.
pause
