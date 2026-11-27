# 📦 Donation Item Inventory (Django Framework Edition)

> **Domain:** Safety & Community | **Architecture:** Django 6+ Enterprise Framework + Full-Stack Relief Resource Hub  
> **Interfaces:** Modern Responsive Django Web Portal &bull; Django Admin Portal &bull; RESTful JSON API &bull; Desktop GUI (Tkinter) &bull; Terminal CLI

An integrated, enterprise-grade inventory management and relief distribution system built for disaster relief groups, community shelters, food banks, and charitable organizations. Powered by the **Django Web Framework**, it provides a relational database ORM (SQLite / PostgreSQL ready), automated migrations, atomic transaction control, real-time expiration and safety threshold alerts, interactive Chart.js analytics, multi-format executive reporting, and dual user interfaces.

---

## 📑 Table of Contents

- [Key Highlights & Enhancements](#-key-highlights--enhancements)
- [System Architecture](#-system-architecture)
- [Django Framework Structure](#-django-framework-structure)
- [Django Models & Database Schema](#-django-models--database-schema)
- [Quick Start Guide](#-quick-start-guide)
  - [1. Running Django Web Portal](#1-running-django-web-portal)
  - [2. Database Migrations](#2-database-migrations)
  - [3. Management Commands](#3-django-management-commands)
  - [4. Django Admin Portal](#4-django-admin-portal)
  - [5. Interactive Terminal Interface (CLI)](#5-interactive-terminal-interface-cli)
  - [6. Desktop GUI (Tkinter)](#6-desktop-gui-tkinter)
- [RESTful JSON API Reference](#-restful-json-api-reference)
- [Multi-Format Report Export Center](#-multi-format-report-export-center)
- [Testing & Quality Assurance (71 Tests)](#-testing--quality-assurance-71-tests)
- [One-Click Windows Launchers](#-one-click-windows-launchers)
- [License](#-license)

---

## 🌟 Key Highlights & Enhancements

1. **Django Web Framework Architecture:**
   - Standard Django MVC/MVT architecture (`donation_project` + `inventory` app).
   - Relational ORM models with referential integrity (`PROTECT` on delete if distributions exist).
   - Clean URLs with reverse routing (`urls.py`), class/function views, and Django Forms.
2. **Interactive Web Dashboard:**
   - Responsive Bootstrap 5 interface with real-time KPI metric tiles.
   - Interactive Chart.js charts: Category stock allocation and inventory health breakdown.
   - High-priority safety alert badges for Out of Stock, Expired goods, Low Stock, and Expiring Soon items.
3. **Outbound Aid Dispatch Ledger:**
   - Dedicated workflow to dispatch relief goods with real-time inventory deduction and safety checks.
   - Safety guard blocking accidental distribution of expired foods or medical supplies (with override flag).
4. **Django Admin Portal:**
   - Fully customized administrative panel (`/admin/`) with search, filters, badges, and inline inspection.
5. **RESTful JSON API:**
   - Complete set of REST endpoints for programmatic integration (`/api/inventory/`, `/api/distributions/`, `/api/alerts/`, `/api/analytics/`, `/api/export/`, `/api/seed/`).
6. **Custom Management Commands:**
   - `python manage.py seed_inventory` — Auto-populates 35+ realistic relief records.
   - `python manage.py inventory_summary` — Prints executive KPI matrix in terminal.
   - `python manage.py export_reports` — Generates Markdown, HTML, CSV, and TXT audit logs.
7. **Comprehensive Test Coverage:**
   - 26 Django tests (`python manage.py test inventory`) + 45 Core unit tests = **71 passing tests**!

---

## 🏛️ System Architecture

```
+-----------------------------------------------------------------------------------+
|                                 USER INTERFACES                                   |
|   +--------------------------+  +--------------------------+  +------------------+|
|   | Django Modern Web Portal |  |    Django Admin Portal   |  | Desktop GUI / CLI||
|   | • Bootstrap 5 & Chart.js |  |    • ModelAdmin Filters  |  | • Tkinter GUI    ||
|   | • Responsive Dashboard   |  |    • Colored Badges      |  | • Interactive CLI||
|   +-------------+------------+  +------------+-------------+  +--------+---------+|
+-----------------|----------------------------|-------------------------|----------+
                  |                            |                         |
                  +----------------------------+-------------------------+
                                               |
                                               v
+-----------------------------------------------------------------------------------+
|                           DJANGO FRAMEWORK CORE                                   |
|  • URL Dispatcher (inventory.urls)  • Form Validation (forms.py)                  |
|  • Views & API Handlers (views.py)  • Business Analytics Services (services.py)   |
|  • Flash Messaging Framework        • Session & CSRF Security Controls            |
+----------------------------------------------+------------------------------------+
                                               |
                                               v
+-----------------------------------------------------------------------------------+
|                                 DATA & ORM LAYER                                  |
|  • DonationItem Model (SKU, Category, Stock, Expiration, Unit Value, Status)      |
|  • DistributionRecord Model (Recipient, Organization, Quantity, Campaign, Officer)|
|  • Foreign Key Protection & Atomic DB Transactions                                |
|  • SQLite / PostgreSQL Database Engine (db.sqlite3)                               |
+-----------------------------------------------------------------------------------+
```

---

## 📁 Django Framework Structure

```
Donation Item Inventory/
│
├── donation_project/            # Django Project Configuration
│   ├── __init__.py
│   ├── settings.py              # Installed apps, templates, static files, database config
│   ├── urls.py                  # Root URL dispatcher
│   ├── asgi.py                  # ASGI server config
│   └── wsgi.py                  # WSGI server config
│
├── inventory/                   # Core Inventory Django Application
│   ├── admin.py                 # Customized Django Admin interfaces & badges
│   ├── apps.py                  # Application configuration
│   ├── forms.py                 # ModelForms for Items & Distributions with stock checks
│   ├── models.py                # DonationItem & DistributionRecord ORM models
│   ├── services.py              # Analytics calculation, multi-format export & seeding
│   ├── tests.py                 # 26 automated Django test cases
│   ├── urls.py                  # Route patterns for UI and REST APIs
│   ├── views.py                 # Controllers for Dashboard, Catalog, Dispatches & APIs
│   ├── migrations/              # Database migration history
│   │   └── 0001_initial.py
│   └── management/commands/     # Custom Django CLI Management Commands
│       ├── seed_inventory.py    # `python manage.py seed_inventory`
│       ├── export_reports.py    # `python manage.py export_reports`
│       └── inventory_summary.py # `python manage.py inventory_summary`
│
├── templates/                   # Django HTML5 Templates
│   ├── base.html                # Responsive base layout with navbar and flash messages
│   └── inventory/
│       ├── dashboard.html       # Executive dashboard with KPI tiles and Chart.js graphs
│       ├── item_list.html       # Searchable catalog with filters, badges, and pagination
│       ├── item_detail.html     # Deep item view with stock bar and distribution history
│       ├── item_form.html       # Item creation and editing form
│       ├── item_confirm_delete.html # Safe deletion confirmation dialog
│       ├── distribution_list.html   # Outbound dispatches ledger
│       ├── distribution_form.html   # Dispatch stock modal/page with stock validator
│       ├── analytics.html       # In-depth financial and partner throughput charts
│       └── reports.html         # One-click report download center
│
├── static/
│   └── css/
│       └── styles.css           # Custom design system CSS
│
├── data/                        # Sample data and legacy JSON/CSV stores
├── reports/                     # Auto-generated compliance exports (MD, HTML, CSV, TXT)
├── tests/                       # Legacy unit tests suite (45 tests)
├── manage.py                    # Django CLI management executable
├── main.py                      # Master launcher supporting all interfaces
├── run_demo.bat                 # Windows batch runner
└── run_demo.ps1                 # Windows PowerShell runner
```

---

## 🗄️ Django Models & Database Schema

### `DonationItem`
- `item_id`: Primary key tracking ID (e.g., `DON-1001`).
- `name`: Resource title (e.g., `Emergency First Aid Kits`).
- `category`: Categorized by standard humanitarian clusters (`Food & Perishables`, `Medical & First Aid`, `Clothing & Bedding`, `Shelter & Emergency`, `Hygiene & Sanitation`, `Educational Supplies`, `Other Supplies`).
- `quantity_received`: Total units received into warehouse.
- `quantity_distributed`: Cumulative units dispatched to recipients.
- `unit`: Unit of measurement (`pieces`, `kits`, `kg`, `boxes`, `liters`).
- `condition`: Item quality (`New`, `Gently Used`, `Refurbished`, `Unopened`).
- `donor_name` & `donor_contact`: Contributing entity details.
- `date_received`: Intake date.
- `expiration_date`: Perishable safety deadline (optional).
- `storage_location`: Warehouse aisle, bin, or depot location.
- `min_threshold`: Minimum safe stock level before triggering warning.
- `unit_value`: Fair market value per unit in USD.
- **Computed Properties:** `quantity_in_stock`, `total_value`, `is_expired`, `is_expiring_soon`, `status`.

### `DistributionRecord`
- `distribution_id`: Unique delivery transaction code (e.g., `DIST-2001`).
- `item`: ForeignKey to `DonationItem` with `on_delete=models.PROTECT`.
- `item_name`: Cached name of dispatched item.
- `quantity`: Number of units provided.
- `recipient_name`: Person receiving the aid package.
- `recipient_organization`: Clinic, community center, refugee camp, or shelter.
- `distribution_date`: Date dispatched.
- `purpose_campaign`: Relief campaign or outreach initiative.
- `dispatched_by`: Authorized logistics officer.

---

## ⚡ Quick Start Guide

### Prerequisites
- Python 3.10+
- Django 5.0+ or 6.0+ (`pip install django`)

### 1. Running Django Web Portal
Launch the development server:
```bash
python manage.py runserver
# or
python main.py --serve
```
Then navigate in your browser to:
- **Web Application Portal:** [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
- **Django Admin Portal:** [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

---

### 2. Database Migrations
Migrations are pre-generated and applied out-of-the-box. To re-run or inspect:
```bash
python manage.py makemigrations inventory
python manage.py migrate
```

---

### 3. Django Management Commands

#### Populate Realistic Demo Dataset (35+ Items & 11 Distributions)
```bash
python manage.py seed_inventory --force
```

#### View Executive KPI Summary in Console
```bash
python manage.py inventory_summary
```
*Output preview:*
```
=================================================================
  DONATION ITEM INVENTORY | EXECUTIVE KPI SUMMARY (DJANGO)
=================================================================
  Total Catalog SKUs          : 35
  Total Units Received (Inflow): 10,400
  Total Units Distributed     : 4,838
  Units Currently in Stock    : 5,562
  Distribution Throughput Rate: 46.5%
  Total Asset Valuation       : $32,419.50
  Stock Health Score          : 77.1%
  Total Dispatches Recorded   : 11
=================================================================
```

#### Export Multi-Format Reports Headless
```bash
python manage.py export_reports
```

---

### 4. Django Admin Portal
Create an administrative superuser account:
```bash
python manage.py createsuperuser
```
Log in at [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/) to inspect the database, filter items by category/condition/expiration, search across all fields, and manage records with color-coded status badges.

---

### 5. Interactive Terminal Interface (CLI)
```bash
python main.py
```

### 6. Desktop GUI (Tkinter)
```bash
python main.py --gui
# or
python gui_app.py
```

---

## 🌐 RESTful JSON API Reference

All REST endpoints return standardized JSON and support programmatic integrations:

| Method | Endpoint | Description | Query Parameters / Body |
| :--- | :--- | :--- | :--- |
| `GET` | `/api/inventory/` | Query items | `?keyword=`, `?category=`, `?status=` |
| `POST` | `/api/inventory/` | Create item | JSON body with item fields |
| `GET` | `/api/inventory/<item_id>/` | Fetch single item | None |
| `PUT` | `/api/inventory/<item_id>/` | Update item | JSON body with fields to update |
| `DELETE` | `/api/inventory/<item_id>/` | Delete item | Checks if distributions exist |
| `GET` | `/api/distributions/` | Ledger of dispatches | `?keyword=` |
| `POST` | `/api/distributions/` | Dispatch aid | JSON with `item_id`, `quantity`, `recipient_name`, etc. |
| `GET` | `/api/alerts/` | Real-time threshold alerts | None (returns out of stock, low stock, expired, expiring soon) |
| `GET` | `/api/analytics/` | KPIs & charts data | None |
| `GET` | `/api/export/` | Generate reports | Triggers file exports to `reports/` |
| `POST` | `/api/seed/` | Seed realistic dataset | None |

---

## 📊 Multi-Format Report Export Center

Accessible via the web portal at `/reports/` or via CLI command `python manage.py export_reports`:

1. **`donation_inventory_report.md`** — Formatted GitHub Markdown report with tables, category breakdowns, and alerts.
2. **`donation_inventory_dashboard.html`** — Self-contained HTML report suitable for offline viewing and email attachments.
3. **`inventory_summary.csv`** — Standard spreadsheet containing every SKU, stock level, unit value, and status.
4. **`distribution_history.csv`** — Complete outbound transaction log.
5. **`inventory_audit_log.txt`** — Fixed-width ASCII ledger audit trail.

---

## 🧪 Testing & Quality Assurance (71 Tests)

Run the automated Django test suite:
```bash
python manage.py test inventory -v 2
```
*Results:* **26 passing tests** covering Models, Properties, Forms, Views, REST APIs, and Management Commands.

Run the Core unit test suite:
```bash
python -m unittest discover tests -v
```
*Results:* **45 passing tests** covering Core validation, persistence, and analytics algorithms.

**Total: 71 automated tests passing with 100% success rate.**

---

## 🚀 One-Click Windows Launchers

- **`run_demo.bat`** — Interactive Command Prompt menu to start Django web server, run tests, seed data, or launch CLI/GUI.
- **`run_demo.ps1`** — PowerShell runner with color-coded interactive choices.

---

## 📄 License
MIT License. Built for humanitarian relief teams, community shelters, and safety non-profits.
