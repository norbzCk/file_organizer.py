# file_organizer.py
from pathlib import Path
import shutil

DEFAULT_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".odt", ".rtf"],
    "Spreadsheets": [".xls", ".xlsx", ".csv", ".ods"],
    "Presentations": [".ppt", ".pptx", ".odp"],
    "Archives": [".zip", ".tar", ".gz", ".rar", ".7z"],
    "Audio": [".mp3", ".wav", ".ogg", ".flac", ".m4a"],
    "Video": [".mp4", ".mkv", ".mov", ".avi", ".webm"],
    "Code": [".py", ".js", ".java", ".c", ".cpp", ".html", ".css", ".json", ".ts"],
    "Others": []  
}

def ensure_dir(path: Path):
    if not path.exists():
        path.mkdir(parents=True, exist_ok=True)

def categorize_by_extension(path: Path, categories: dict = DEFAULT_CATEGORIES, dry_run: bool = False):
    """
    Organize files in `path` into category subfolders by file extension.
    If dry_run True -> just return planned moves without executing.
    Returns list of tuples: (source, destination)
    """
    path = Path(path)
    moves = []
    if not path.is_dir():
        raise NotADirectoryError(f"{path} is not a directory")

    for item in path.iterdir():
        if item.is_dir():
            # skip created category folders (optional: skip hidden)
            if item.name in categories.keys():
                continue
            else:
                continue
        ext = item.suffix.lower()
        placed = False
        for cat, exts in categories.items():
            if ext in exts:
                dest_dir = path / cat
                ensure_dir(dest_dir)
                dest = dest_dir / item.name
                moves.append((item, dest))
                placed = True
                break
        if not placed:
            dest_dir = path / "Others"
            ensure_dir(dest_dir)
            dest = dest_dir / item.name
            moves.append((item, dest))

    if dry_run:
        return moves

    # execute moves
    for src, dst in moves:
        try:
            # if destination exists, add a suffix
            if dst.exists():
                stem = dst.stem
                suffix = dst.suffix
                counter = 1
                while True:
                    new_name = f"{stem} ({counter}){suffix}"
                    new_dst = dst.with_name(new_name)
                    if not new_dst.exists():
                        dst = new_dst
                        break
                    counter += 1
            shutil.move(str(src), str(dst))
        except Exception as e:
            print(f"Failed to move {src} -> {dst}: {e}")
    return moves

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Organize files in a directory by extension.")
    parser.add_argument("path", help="Folder path to organize")
    parser.add_argument("--dry", action="store_true", help="Show what would be moved but don't move")
    args = parser.parse_args()
    planned = categorize_by_extension(Path(args.path), dry_run=args.dry)
    if args.dry:
        print("Dry run — planned moves:")
        for s, d in planned:
            print(f"{s.name} -> {d}")
    else:
        print("Done organizing ,Your files are now organized respectively.")
