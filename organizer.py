#!/usr/bin/env python3
"""File Organizer - tidy a messy folder by sorting files into categories.

Files are grouped by extension into subfolders such as Images, Documents,
Audio, Video, Archives and Code. Nothing is overwritten: name clashes get a
numeric suffix. Use --dry-run to preview every move before touching a file.

Usage:
    python organizer.py ~/Downloads
    python organizer.py ~/Downloads --dry-run
    python organizer.py ~/Downloads --by-date
"""

import argparse
import os
import shutil
import sys
from datetime import datetime

CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp", ".ico"},
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".md", ".odt", ".xls", ".xlsx", ".ppt", ".pptx", ".csv"},
    "Audio": {".mp3", ".wav", ".flac", ".aac", ".ogg", ".m4a"},
    "Video": {".mp4", ".mkv", ".avi", ".mov", ".webm", ".flv"},
    "Archives": {".zip", ".tar", ".gz", ".rar", ".7z", ".bz2"},
    "Code": {".py", ".js", ".ts", ".java", ".c", ".cpp", ".go", ".rs", ".html", ".css", ".json"},
}


def category_for(filename):
    ext = os.path.splitext(filename)[1].lower()
    for category, extensions in CATEGORIES.items():
        if ext in extensions:
            return category
    return "Other"


def unique_destination(folder, filename):
    """Return a destination path that does not overwrite an existing file."""
    dest = os.path.join(folder, filename)
    if not os.path.exists(dest):
        return dest
    stem, ext = os.path.splitext(filename)
    counter = 1
    while True:
        candidate = os.path.join(folder, f"{stem} ({counter}){ext}")
        if not os.path.exists(candidate):
            return candidate
        counter += 1


def plan_moves(target, by_date=False):
    """Build the list of (source, destination) moves without touching anything."""
    moves = []
    for name in sorted(os.listdir(target)):
        source = os.path.join(target, name)
        if not os.path.isfile(source) or name.startswith("."):
            continue
        if os.path.abspath(source) == os.path.abspath(__file__):
            continue
        if by_date:
            stamp = datetime.fromtimestamp(os.path.getmtime(source))
            subfolder = stamp.strftime("%Y-%m")
        else:
            subfolder = category_for(name)
        dest_folder = os.path.join(target, subfolder)
        moves.append((source, unique_destination(dest_folder, name)))
    return moves


def organize(target, by_date=False, dry_run=False):
    moves = plan_moves(target, by_date=by_date)
    if not moves:
        print("Nothing to organize.")
        return 0
    for source, dest in moves:
        label = "Would move" if dry_run else "Moved"
        print(f"{label}: {os.path.basename(source)} -> {os.path.relpath(dest, target)}")
        if not dry_run:
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            shutil.move(source, dest)
    print(f"{len(moves)} file(s) {'would be moved' if dry_run else 'organized'}.")
    return len(moves)


def main(argv=None):
    parser = argparse.ArgumentParser(prog="organizer", description="Tidy a folder by sorting files into categories")
    parser.add_argument("target", help="Folder to organize")
    parser.add_argument("--dry-run", action="store_true", help="Preview moves without changing anything")
    parser.add_argument("--by-date", action="store_true", help="Group by year-month instead of file type")
    args = parser.parse_args(argv)

    if not os.path.isdir(args.target):
        print(f"Not a folder: {args.target}", file=sys.stderr)
        return 1
    organize(args.target, by_date=args.by_date, dry_run=args.dry_run)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
