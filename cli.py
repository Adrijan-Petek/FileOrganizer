#!/usr/bin/env python3
import argparse
from pathlib import Path
from rich.console import Console
from rich.table import Table
from organizer import organize_files

console = Console()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="📂 Universal File Organizer")
    parser.add_argument("--path", type=str, default=".", help="Path to organize (default: current directory)")
    parser.add_argument("--dry-run", action="store_true", help="Preview without moving files")

    args = parser.parse_args()
    path = Path(args.path).resolve()

    try:
        results = organize_files(path, dry_run=args.dry_run)
    except FileNotFoundError as e:
        console.print(f"[red]{e}[/red]")
        exit(1)

    table = Table(title="File Organizer Report")
    table.add_column("File", style="cyan")
    table.add_column("Destination", style="green")

    for file, dest in results:
        table.add_row(file, dest)

    console.print(table)
