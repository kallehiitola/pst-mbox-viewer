@echo off
title Search a mail file
"%~dp0python\python.exe" -X utf8 "%~dp0pst-mbox-viewer.py" --ask "%~1"
pause
