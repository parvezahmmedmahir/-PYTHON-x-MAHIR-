@echo off
title MAHIR X PYTHON QUOTEX - Premium Trading System
color 0B

echo.
echo ╔═══════════════════════════════════════════════════════════════════╗
echo ║                                                                   ║
echo ║              MAHIR X PYTHON QUOTEX                                ║
echo ║         Premium Trading Signal Generator                          ║
echo ║                                                                   ║
echo ╚═══════════════════════════════════════════════════════════════════╝
echo.
echo Starting system...
echo.

py -3.12 MAHIR_QUOTEX_LAUNCHER.py

if errorlevel 1 (
    echo.
    echo ╔═══════════════════════════════════════════════════════════════════╗
    echo ║  ERROR: Python 3.12 not found!                                    ║
    echo ║  Please install Python 3.12 from python.org                       ║
    echo ╚═══════════════════════════════════════════════════════════════════╝
    echo.
    pause
    exit
)

pause
