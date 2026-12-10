# FileFlow – Smart File Organizer

FileFlow is a beginner-friendly desktop app that sorts files into category folders based on their extensions. Choose a folder, preview the plan, and organize its files with a few clicks.

## Features

- Browse for a folder using a desktop file picker.
- Preview each file’s category and planned destination before organizing.
- Sort files into Images, Documents, Videos, Audio, Archives, Code Files, and Others.
- Create category folders automatically when organizing.
- Keep existing files safe by adding a number to duplicate filenames, such as `notes (1).txt`.
- Show the organized file count, category summary, and any errors.

## Screenshot

![FileFlow application window](screenshots/fileflow-main.png)

## Technologies

- Python
- Tkinter and ttk for the graphical interface
- `pathlib` and `shutil` for file handling
- Git and GitHub for version control and hosting

FileFlow uses Python’s standard library; no third-party packages are required.

## Project structure

```text
smart-file-organizer/
├── backend.py
├── frontend.py
├── .gitignore
├── README.md
└── screenshots/
    └── fileflow-main.png