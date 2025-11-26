[![Stars](https://img.shields.io/github/stars/zaleao/libreoffice-python-windows-fix?style=social)](https://github.com/zaleao/libreoffice-python-windows-fix/stargazers)

# LibreOffice + Python Externo en Windows 11: La Solución Definitiva (2025)

¡Si alguna vez has intentado ejecutar un script Python desde una macro de LibreOffice en Windows 11 y te has vuelto loco con errores como "SRE module mismatch", PATH roto o consolas que se cierran solas... **este es tu salvavidas**!

Esta guía resuelve el problema paso a paso, probada en:
- **Windows 11 Pro** (builds 2024-2025)
- **LibreOffice 25.8.3.2 (x86_64)**
- **Python 3.13** (instalado en `C:\Python313\`)

## El Problema
- Tu script Python funciona perfecto desde la terminal: `python update_binance.py` → OK.
- Pero desde una macro con `Shell("python script.py", 0)` → falla por conflictos con el Python **interno de LibreOffice** (versión 3.11.14), PATH limitado, DLL mismatches o bloqueos de Windows Defender/Smart App Control.
- Errores comunes: "SRE module mismatch", consola abre y cierra, o simplemente nada pasa.

## La Solución (100% Funcional)
Usamos un archivo `.bat` "blindado" que fuerza el PATH correcto, aísla el Python externo y evita herencias tóxicas de LibreOffice. Tu macro se reduce a **una sola línea**.

### Paso 1: Crea el archivo batch (`lanzar_python.bat`)
Guárdalo en la misma carpeta que tu script Python (ej: `C:\Users\%USERNAME%\Documents\LibreO\`).

```bat
@echo off
rem ===== FIX DEFINITIVO: Forzamos PATH completo para Python externo en LibreOffice =====
setlocal

rem Limpiamos variables de Python de LibreOffice
set PYTHONHOME=
set PYTHONPATH=

rem Agregamos tu Python al PATH (ajusta C:\Python313 si tu ruta es distinta)
set PATH=C:\Python313;C:\Python313\Scripts;%PATH%

rem Cambiamos al directorio del script
cd /d "C:\Users\%USERNAME%\Documents\LibreO"

rem Lanzamos con py.exe (launcher) o fallback a pythonw.exe (sin consola)
where py >nul 2>&1 && (py -3.13 "update_binance.py") || ("C:\Python313\pythonw.exe" "update_binance.py")

endlocal