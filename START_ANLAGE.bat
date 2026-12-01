@echo off
rem Ersatz fuer START_ANLAGE.exe (falls die EXE blockiert wird): oeffnet das Startmenue der Sortieranlage.
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0START_ANLAGE.ps1" %*
