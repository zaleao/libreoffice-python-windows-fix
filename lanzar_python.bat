@echo of@echo off
setlocal
set PYTHONHOME=
set PYTHONPATH=
set PATH=C:\Python313;C:\Python313\Scripts;%PATH%
cd /d "C:\Users\Zaleao\Documents\LibreO"
where py >nul 2>&1 && (py -3.13 "update_binance.py") || ("C:\Python313\pythonw.exe" "update_binance.py")
endlocal