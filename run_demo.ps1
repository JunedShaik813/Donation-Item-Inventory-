# Windows PowerShell Runner for Donation Item Inventory (Django Framework Edition)
Clear-Host
Write-Host "===============================================================================" -ForegroundColor Cyan
Write-Host "      DONATION ITEM INVENTORY | DJANGO ENTERPRISE RESOURCE TRACKER" -ForegroundColor White
Write-Host "===============================================================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "  [1] Launch Django Web Application Portal (http://127.0.0.1:8000)" -ForegroundColor Cyan
Write-Host "  [2] Launch Interactive Terminal Interface (CLI)" -ForegroundColor Yellow
Write-Host "  [3] Launch Desktop Graphical Interface (Tkinter GUI)" -ForegroundColor Green
Write-Host "  [4] Run Full Test Suite (Django ORM + Unit Tests: 71 Tests)" -ForegroundColor Magenta
Write-Host "  [5] Export Multi-Format Compliance Reports (MD, HTML, CSV, TXT)" -ForegroundColor Yellow
Write-Host "  [6] Seed Database with Realistic Demo Dataset (35+ Items)" -ForegroundColor White
Write-Host "  [7] Show Executive KPI Summary in Console" -ForegroundColor Green
Write-Host "  [8] Create Django Superuser / Admin Account" -ForegroundColor Cyan
Write-Host "  [0] Exit" -ForegroundColor Red
Write-Host ""
Write-Host "===============================================================================" -ForegroundColor Cyan

$opt = Read-Host "Enter your choice [0-8]"

switch ($opt) {
    "1" { 
        Clear-Host
        Write-Host "Launching Django Web Server..." -ForegroundColor Cyan
        Start-Process "http://127.0.0.1:8000"
        python manage.py runserver
    }
    "2" { Clear-Host; python main.py }
    "3" { Clear-Host; python main.py --gui }
    "4" { 
        Clear-Host
        Write-Host "Running Django test suite (26 tests)..." -ForegroundColor Cyan
        python manage.py test inventory -v 2
        Write-Host ""
        Write-Host "Running Core unit tests (45 tests)..." -ForegroundColor Cyan
        python -m unittest discover tests -v
    }
    "5" { Clear-Host; python manage.py export_reports }
    "6" { Clear-Host; python manage.py seed_inventory --force }
    "7" { Clear-Host; python manage.py inventory_summary }
    "8" { Clear-Host; python manage.py createsuperuser }
    "0" { exit }
    default { Write-Host "Invalid choice." -ForegroundColor Red }
}
