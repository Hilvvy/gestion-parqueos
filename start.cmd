@echo off
rem Inicia la aplicacion en Windows sin depender de la politica de ejecucion de PowerShell.
rem Uso: start.cmd  o  start.cmd -Port 8001
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0start.ps1" %*
