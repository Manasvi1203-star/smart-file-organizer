from collections import Counter
from pathlib import Path
import shutil


# Each extension is matched in lowercase, so .JPG and .jpg work alike.
EXTENSION_CATEGORIES = {
    # Images
    ".png": "Images",
    ".jpg": "Images",
    ".jpeg": "Images",
    ".gif": "Images",
    ".bmp": "Images",
    ".webp": "Images",
    ".svg": "Images",
    ".tif": "Images",
    ".tiff": "Images",
    ".ico": "Images",

    # Documents
    ".pdf": "Documents",
    ".doc": "Documents",
    ".docx": "Documents",
    ".txt": "Documents",
    ".rtf": "Documents",
    ".odt": "Documents",
    ".xls": "Documents",
    ".xlsx": "Documents",
    ".ppt": "Documents",
    ".pptx": "Documents",
    ".csv": "Documents",

    # Videos
    ".mp4": "Videos",
    ".mov": "Videos",
    ".avi": "Videos",
    ".mkv": "Videos",
    ".wmv": "Videos",
    ".webm": "Videos",
    ".m4v": "Videos",

    # Audio
    ".mp3": "Audio",
    ".wav": "Audio",
    ".aac": "Audio",
    ".flac": "Audio",
    ".ogg": "Audio",
    ".m4a": "Audio",
    ".wma": "Audio",

    # Archives
    ".zip": "Archives",
    ".rar": "Archives",
    ".7z": "Archives",
    ".tar": "Archives",
    ".gz": "Archives",
    ".bz2": "Archives",
    ".xz": "Archives",

    # Code files
    ".py": "Code Files",
    ".js": "Code Files",
    ".ts": "Code Files",
    ".html": "Code Files",
    ".css": "Code Files",
    ".java": "Code Files",
    ".c": "Code Files",
    ".cpp": "Code Files",
    ".h": "Code Files",
    ".cs": "Code Files",
    ".php": "Code Files",
    ".rb": "Code Files",
    ".go": "Code Files",
    ".rs": "Code Files",
    ".json": "Code Files",
    ".xml": "Code Files",
    ".yaml": "Code Files",
    ".yml": "Code Files",
    ".sql": "Code Files",
    ".sh": "Code Files",
    ".bat": "Code Files",
    ".ps1": "Code Files",
}


def _get_folder(folder_path):
    """Convert the chosen path to a Path object and make sure it is a folder."""
    folder = Path(folder_path).expanduser()

    if not folder.exists():
        raise FileNotFoundError(f"The folder does not exist: {folder}")

    if not folder.is_dir():
        raise NotADirectoryError(f"This path is not a folder: {folder}")

    return folder


def _get_category(file_path):
    """Return the category for a file based on its extension."""
    extension = file_path.suffix.lower()
    return EXTENSION_CATEGORIES.get(extension, "Others")


def _available_destination(destination_folder, filename):
    """
    Find a destination filename that does not already exist.

    For example, report.pdf becomes report (1).pdf if report.pdf exists.
    """
    original_path = Path(filename)
    candidate = destination_folder / original_path.name
    counter = 1

    while candidate.exists():
        new_name = (
            f"{original_path.stem} ({counter}){original_path.suffix}"
        )
        candidate = destination_folder / new_name
        counter += 1

    return candidate


def preview_organization(folder_path):
    """
    List the files in the selected folder and their planned categories.

    This only looks at files directly inside the selected folder. It does not
    move files or scan inside subfolders.
    """
    folder = _get_folder(folder_path)
    preview = []

    for item in sorted(folder.iterdir(), key=lambda path: path.name.lower()):
        if item.is_file():
            category = _get_category(item)
            destination_folder = folder / category
            destination = _available_destination(
                destination_folder, item.name
            )

            preview.append({
                "name": item.name,
                "category": category,
                "destination_name": destination.name,
            })

    return preview


def organize_files(folder_path):
    """
    Move files from the selected folder into category folders.

    Returns the number moved, a category summary, and any errors. Existing
    files are kept safe by giving incoming duplicates a numbered filename.
    """
    folder = _get_folder(folder_path)
    summary = Counter()
    errors = []
    moved_files = []

    # Make a list first so creating category folders won't affect this scan.
    files_to_organize = [
        item
        for item in folder.iterdir()
        if item.is_file()
    ]

    for source in files_to_organize:
        category = _get_category(source)
        destination_folder = folder / category

        try:
            destination_folder.mkdir(exist_ok=True)
            destination = _available_destination(
                destination_folder, source.name
            )

            shutil.move(str(source), str(destination))
            summary[category] += 1
            moved_files.append({
                "name": source.name,
                "category": category,
                "destination_name": destination.name,
            })

        except OSError as error:
            errors.append(f"{source.name}: {error}")

    return {
        "total": sum(summary.values()),
        "summary": dict(summary),
        "errors": errors,
        "moved_files": moved_files,
    }