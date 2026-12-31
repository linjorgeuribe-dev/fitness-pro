@echo off
title Fitness Pro - Tanda 2
cd /d "%~dp0"
set "B="
for /f "delims=" %%f in ('dir /b /s "%ProgramFiles%\Blender Foundation\blender.exe" 2^>nul') do set "B=%%f"
if not defined B (
  echo No encontre Blender en "%ProgramFiles%\Blender Foundation". Manda una foto de esta ventana a Claude.
  pause
  exit /b 1
)
echo Usando: %B%
echo Blender se reinicia cada 8 videos para no llenar la memoria de la tarjeta grafica.
echo Puedes minimizar esta ventana. Si la cierras, vuelve a abrir este archivo y continua donde se quedo.
for %%p in (1 2) do (
  for /L %%i in (140,8,251) do call :lote %%i
)
echo.
echo ===== TANDA 2 TERMINADA =====
dir /b videos\*.mp4 | find /c ".mp4"
echo Deben ser 252 videos. Avisale a Claude.
pause
exit /b 0
:lote
set /a F=%1+8
"%B%" -b -P render.py -- producir %1 %F% 2>&1 | findstr /B /C:">>>" /C:"Faltan" /C:"Error" /C:"Traceback"
exit /b 0
