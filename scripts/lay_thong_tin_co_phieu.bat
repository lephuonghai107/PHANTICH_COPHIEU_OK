@echo off
rem Lay goi thong tin/du lieu/giong van mot ma tu vn-equity-report-intelligence.
rem Vi du: scripts\lay_thong_tin_co_phieu.bat BCM --pipeline
setlocal
cd /d "%~dp0.."
python scripts\lay_thong_tin_co_phieu.py %*
endlocal
