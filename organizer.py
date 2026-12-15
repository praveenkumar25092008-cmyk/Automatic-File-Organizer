#!/usr/bin/env python3
"""Safely organize files into category folders.

Preview is the default. Pass --apply to actually move files.
Only files directly inside the selected folder are processed; subfolders
(and project structures such as .git folders) are never traversed.
"""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path

CATEGORIES = {
    "Documents": {
        ".pdf", ".doc", ".docx", ".txt", ".rtf", ".odt",
        ".ppt", ".pptx", ".xls", ".xlsx", ".csv",
    },
    "Images": {
        ".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp",
        ".svg", ".tif", ".tiff", ".ico",
    },
    "Videos": {
        ".mp4", ".mkv", ".mov", ".avi", ".wmv", ".flv",
        ".webm", ".mpeg", ".mpg", ".m4v",
    },
    "Archives": {
        ".zip", ".rar", ".7z", ".tar", ".gz", ".bz2", ".xz", ".iso",
    },
    "Code": {
        ".py", ".js", ".ts", ".jsx", ".tsx", ".html", ".htm",
        ".css", ".scss", ".java", ".c", ".cpp", ".h", ".hpp",
        ".cs", ".php", ".rb", ".go", ".rs", ".swift", ".kt",
        ".json", ".xml", ".yml", ".yaml", ".sql", ".sh", ".bat",
        ".ps1", ".ipynb",
    },
}


def category_for(file_path: Path) -> str:
    """Choose a category based on the file extension."""
    extension = file_path.suffix.lower()
    for category, extensions in CATEGORIES.items():
        if extension in extensions:
            return category
    return "Others"


def unique_destination(destination: Path) -> Path:
    """Create a non-conflicting destination name without overwriting files."""
    if not destination.exists():
        return destination

    counter = 1
    while True:
        candidate = destination.with_name(
            f"{destination.stem}_{counter}{destination.suffix}"
        )
        if not candidate.exists():
            return candidate
        counter += 1


def organize(directory: Path, apply_changes: bool) -> tuple[int, int, int]:
    """Preview or organize regular files directly inside directory."""
    if not directory.exists():
        raise FileNotFoundError(f"Folder does not exist: {directory}")
    if not directory.is_dir():
        raise NotADirectoryError(f"Not a folder: {directory}")

    planned = 0
    moved = 0
    skipped = 0

    print(f"Target folder: {directory}")
    print("Mode: APPLY" if apply_changes else "Mode: DRY RUN (no files moved)")
    print("-" * 65)

    for item in sorted(directory.iterdir(), key=lambda path: path.name.lower()):
        # Do not enter folders or follow symbolic links.
        if item.is_symlink() or not item.is_file():
            skipped += 1
            continue

        # Protect this script if the chosen target is its own folder.
        if item.resolve() == Path(__file__).resolve():
            skipped += 1
            continue

        category = category_for(item)
        destination = unique_destination(directory / category / item.name)
        print(f"{item.name}  ->  {category}/{destination.name}")
        planned += 1

        if apply_changes:
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(item), str(destination))
            moved += 1

    print("-" * 65)
    print(f"Files matched: {planned}")
    print(f"Files moved:   {moved if apply_changes else 0}")
    print(f"Items skipped: {skipped}")
    if not apply_changes:
        print("Preview only. Add --apply to move the files.")
    return planned, moved, skipped


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Organize files into category folders (preview by default)."
    )
    parser.add_argument(
        "--directory",
        type=Path,
        default=Path.home() / "Downloads",
        help="folder to organize (default: your Downloads folder)",
    )
    parser.add_argument(
        "--apply",
        action="store_true",
        help="actually move files; otherwise only show a preview",
    )
    args = parser.parse_args()

    try:
        organize(args.directory.expanduser().resolve(), args.apply)
    except (OSError, shutil.Error) as error:
        print(f"Error: {error}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
