"""
Main application launcher for Donation Item Inventory.
Supports Interactive Terminal Interface (CLI), Modern Graphical Interface (GUI),
automated dataset seeding, and headless report exporting.
"""

from __future__ import annotations
import sys
import argparse
from pathlib import Path

from donation_inventory.inventory_manager import InventoryManager
from donation_inventory.cli import TerminalCLI
from donation_inventory.seed_data import seed_realistic_data, write_sample_files
from donation_inventory.exporters import ReportExporter
from donation_inventory.analytics import AnalyticsEngine


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Donation Item Inventory - Safety & Community Resource Tracker",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py              Launch Interactive Terminal Interface (default)
  python main.py --gui        Launch Modern Desktop Graphical Interface (Tkinter)
  python main.py --seed       Populate database with 35+ realistic records & sample files
  python main.py --export     Generate Markdown, HTML, CSV, and TXT audit reports
  python main.py --summary    Display quick Executive KPI summary table in terminal
        """
    )

    parser.add_argument("--gui", action="store_true", help="Launch Graphical User Interface (Tkinter)")
    parser.add_argument("--serve", action="store_true", help="Launch Localhost Web Server (Django Portal)")
    parser.add_argument("--django", action="store_true", help="Launch Django Web Application Portal")
    parser.add_argument("--legacy-serve", action="store_true", help="Launch legacy standard-library HTTP server")
    parser.add_argument("--port", type=int, default=8000, help="Port for web server (default: 8000)")
    parser.add_argument("--seed", action="store_true", help="Seed database with 35+ realistic donation records")
    parser.add_argument("--export", action="store_true", help="Generate multi-format reports and exit")
    parser.add_argument("--summary", action="store_true", help="Print executive summary metrics and exit")
    parser.add_argument("--data-dir", default="data", help="Directory for JSON/CSV database storage (default: data)")

    args = parser.parse_args()

    data_path = Path(args.data_dir).resolve()
    manager = InventoryManager(data_dir=data_path)

    # Ensure sample files exist for demonstration
    write_sample_files(data_path)

    # Seed action
    if args.seed:
        items_cnt, dist_cnt = seed_realistic_data(manager)
        try:
            import os
            os.environ.setdefault("DJANGO_SETTINGS_MODULE", "donation_project.settings")
            import django
            django.setup()
            from inventory.services import seed_database_from_file_or_scratch
            seed_database_from_file_or_scratch(force=True)
            print(f"✅ Successfully seeded Django SQLite database and JSON files with {items_cnt} items and {dist_cnt} distributions.")
        except Exception as e:
            print(f"✅ Successfully seeded JSON storage ({e}) at: {data_path}")
        return

    # Export action
    if args.export:
        exporter = ReportExporter(manager, output_dir="reports")
        paths = exporter.export_all()
        try:
            import os
            os.environ.setdefault("DJANGO_SETTINGS_MODULE", "donation_project.settings")
            import django
            django.setup()
            from inventory.services import InventoryReportExporter
            InventoryReportExporter.export_all(output_dir="reports")
        except Exception:
            pass
        print("✅ Multi-format reports successfully generated:")
        for k, p in paths.items():
            print(f"  • {k.upper():<16} : {p}")
        return

    # Summary action
    if args.summary:
        items = manager.get_all_items()
        dists = manager.get_all_distributions()
        kpis = AnalyticsEngine.generate_kpis(items, dists)
        print("=" * 60)
        print("  DONATION ITEM INVENTORY | EXECUTIVE KPI SUMMARY")
        print("=" * 60)
        print(f"  Total Catalog SKUs          : {kpis['total_skus']}")
        print(f"  Total Units Received (Inflow): {kpis['total_received_units']:,}")
        print(f"  Total Units Distributed     : {kpis['total_distributed_units']:,}")
        print(f"  Units Currently in Stock    : {kpis['total_in_stock_units']:,}")
        print(f"  Distribution Throughput Rate: {kpis['distribution_rate_pct']}%")
        print(f"  Total Asset Valuation       : ${kpis['total_valuation']:,.2f}")
        print(f"  Stock Health Score          : {kpis['stock_health_score']}%")
        print("=" * 60)
        return

    # Django Web Server Mode
    if args.django or (args.serve and not args.legacy_serve):
        import os
        os.environ.setdefault("DJANGO_SETTINGS_MODULE", "donation_project.settings")
        import django
        django.setup()
        from django.core.management import call_command
        print("=" * 72)
        print("  📦 DONATION ITEM INVENTORY - DJANGO APPLICATION SERVER")
        print(f"  Web Portal: http://127.0.0.1:{args.port}/")
        print(f"  Admin Panel: http://127.0.0.1:{args.port}/admin/")
        print("=" * 72)
        call_command("runserver", f"127.0.0.1:{args.port}")
        return

    # Legacy HTTP Server Mode
    if args.legacy_serve:
        from donation_inventory.web_server import run_server
        run_server(host="127.0.0.1", port=args.port, data_dir=str(data_path))
        return

    # GUI Mode
    if args.gui:
        try:
            from donation_inventory.gui import launch_gui
            launch_gui(data_dir=data_path)
        except ImportError as e:
            print(f"[!] Unable to launch Tkinter GUI: {e}. Falling back to Terminal CLI.")
            cli = TerminalCLI(manager)
            cli.run()
        except Exception as e:
            print(f"[!] GUI Error: {e}")
        return

    # Default: Interactive Terminal CLI
    cli = TerminalCLI(manager)
    cli.run()


if __name__ == "__main__":
    main()
