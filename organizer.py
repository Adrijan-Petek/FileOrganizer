import os
import shutil
from pathlib import Path

# Default categories
CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff", ".svg"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov", ".flv"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".pptx", ".odt"],
    "Music": [".mp3", ".wav", ".flac", ".aac"],
    "Archives": [".zip", ".tar", ".gz", ".rar", ".7z"],
    "Code": [".py", ".js", ".html", ".css", ".java", ".cpp", ".json", ".ts"],
    "Others": []
}

def organize_files(path: Path, dry_run=False):
    """
    Organize files in the given path into categorized subfolders.
    Returns a list of (file, destination).
    """
    moved_files = []

    if not path.exists():
        raise FileNotFoundError(f"Path {path} does not exist")

    for file in path.iterdir():
        if file.is_file():
            ext = file.suffix.lower()
            moved = False
            for category, extensions in CATEGORIES.items():
                if ext in extensions:
                    dest_dir = path / category
                    dest_dir.mkdir(exist_ok=True)
                    dest = dest_dir / file.name
                    if not dry_run:
                        shutil.move(str(file), str(dest))
                    moved_files.append((file.name, str(dest_dir)))
                    moved = True
                    break
            if not moved:
                dest_dir = path / "Others"
                dest_dir.mkdir(exist_ok=True)
                dest = dest_dir / file.name
                if not dry_run:
                    shutil.move(str(file), str(dest))
                moved_files.append((file.name, str(dest_dir)))

    return moved_files
