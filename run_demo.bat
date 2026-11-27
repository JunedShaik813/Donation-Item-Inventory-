@echo off
title Donation Item Inventory - Django Framework Edition
color 0B
cls

echo ===============================================================================
echo       DONATION ITEM INVENTORY ^| DJANGO ENTERPRISE RESOURCE TRACKER
echo ===============================================================================
echo.
echo   [1] Launch Django Web Application Portal (http://127.0.0.1:8000)
echo   [2] Launch Interactive Terminal Interface (CLI)
echo   [3] Launch Desktop Graphical Interface (Tkinter GUI)
echo   [4] Run Full Test Suite (Django ORM + Unit Tests: 71 Tests)
echo   [5] Export Multi-Format Compliance Reports (MD, HTML, CSV, TXT)
echo   [6] Seed Database with Realistic Demo Dataset (35+ Items)
echo   [7] Show Executive KPI Summary in Console
echo   [8] Create Django Superuser / Admin Account
echo   [0] Exit
echo.
echo ===============================================================================
set /p opt="Enter your choice [0-8]: "

if "%opt%"=="1" (
    cls
    echo Starting Django Web Application...
    echo Opening browser at http://127.0.0.1:8000
    start http://127.0.0.1:8000
    python manage.py runserver
    goto :eof
)
if "%opt%"=="2" (
    cls
    python main.py
    pause
    goto :eof
)
if "%opt%"=="3" (
    cls
    python main.py --gui
    goto :eof
)
if "%opt%"=="4" (
    cls
    echo Running Django test suite (26 tests)...
    python manage.py test inventory -v 2
    echo.
    echo Running Core unit tests (45 tests)...
    python -m unittest discover tests -v
    echo.
    pause
    goto :eof
)
if "%opt%"=="5" (
    cls
    python manage.py export_reports
    echo.
    pause
    goto :eof
)
if "%opt%"=="6" (
    cls
    python manage.py seed_inventory --force
    echo.
    pause
    goto :eof
)
if "%opt%"=="7" (
    cls
    python manage.py inventory_summary
    echo.
    pause
    goto :eof
)
if "%opt%"=="8" (
    cls
    echo Creating Django Superuser (Admin account)...
    python manage.py createsuperuser
    pause
    goto :eof
)
if "%opt%"=="0" (
    exit /b
)

echo Invalid choice.
pause
