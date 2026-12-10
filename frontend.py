import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from backend import organize_files, preview_organization


class FileFlowApp:
    """The main window and actions for the FileFlow application."""

    CATEGORIES = [
        "Images",
        "Documents",
        "Videos",
        "Audio",
        "Archives",
        "Code Files",
        "Others",
    ]

    def __init__(self, root):
        self.root = root
        self.root.title("FileFlow — Smart File Organizer")
        self.root.geometry("920x620")
        self.root.minsize(760, 540)
        self.root.configure(bg="#F3F6FB")

        self.selected_folder = ""
        self.preview_items = []

        self._configure_styles()
        self._build_interface()

    def _configure_styles(self):
        """Set consistent colors, fonts, and spacing for themed widgets."""
        style = ttk.Style()

        if "clam" in style.theme_names():
            style.theme_use("clam")

        style.configure(
            "TFrame",
            background="#F3F6FB",
        )
        style.configure(
            "Card.TFrame",
            background="#FFFFFF",
        )
        style.configure(
            "TLabel",
            background="#F3F6FB",
            foreground="#172033",
            font=("Segoe UI", 10),
        )
        style.configure(
            "Card.TLabel",
            background="#FFFFFF",
            foreground="#172033",
            font=("Segoe UI", 10),
        )
        style.configure(
            "Title.TLabel",
            background="#F3F6FB",
            foreground="#14213D",
            font=("Segoe UI", 25, "bold"),
        )
        style.configure(
            "Subtitle.TLabel",
            background="#F3F6FB",
            foreground="#667085",
            font=("Segoe UI", 11),
        )
        style.configure(
            "Section.TLabel",
            background="#FFFFFF",
            foreground="#172033",
            font=("Segoe UI", 12, "bold"),
        )
        style.configure(
            "Muted.TLabel",
            background="#FFFFFF",
            foreground="#667085",
            font=("Segoe UI", 9),
        )
        style.configure(
            "Accent.TButton",
            background="#2563EB",
            foreground="#FFFFFF",
            font=("Segoe UI", 10, "bold"),
            padding=(16, 10),
            borderwidth=0,
        )
        style.map(
            "Accent.TButton",
            background=[("active", "#1D4ED8"), ("disabled", "#AAB8D0")],
            foreground=[("disabled", "#F5F7FA")],
        )
        style.configure(
            "Secondary.TButton",
            background="#E8EEF8",
            foreground="#1E3A5F",
            font=("Segoe UI", 10, "bold"),
            padding=(14, 9),
            borderwidth=0,
        )
        style.map(
            "Secondary.TButton",
            background=[("active", "#D7E2F3")],
        )
        style.configure(
            "Treeview",
            background="#FFFFFF",
            fieldbackground="#FFFFFF",
            foreground="#25324A",
            rowheight=27,
            font=("Segoe UI", 10),
            borderwidth=0,
        )
        style.configure(
            "Treeview.Heading",
            background="#F0F4FA",
            foreground="#475467",
            font=("Segoe UI", 9, "bold"),
            padding=(8, 9),
            borderwidth=0,
        )
        style.map(
            "Treeview",
            background=[("selected", "#DCEBFF")],
            foreground=[("selected", "#14213D")],
        )

    def _build_interface(self):
        """Create the window's title, folder picker, preview, and summary."""
        page = ttk.Frame(self.root, padding=(20, 12))
        page.pack(fill="both", expand=True)

        header = ttk.Frame(page)
        header.pack(fill="x", pady=(0, 12))

        ttk.Label(
            header,
            text="FileFlow",
            style="Title.TLabel",
        ).pack(anchor="w")

        ttk.Label(
            header,
            text="A simple way to sort files into clear, organized folders.",
            style="Subtitle.TLabel",
        ).pack(anchor="w", pady=(4, 0))

        folder_card = ttk.Frame(page, style="Card.TFrame", padding=12)
        folder_card.pack(fill="x", pady=(0, 8))

        ttk.Label(
            folder_card,
            text="Choose a folder",
            style="Section.TLabel",
        ).pack(anchor="w")

        folder_row = ttk.Frame(folder_card, style="Card.TFrame")
        folder_row.pack(fill="x", pady=(8, 0))

        self.folder_text = tk.StringVar(value="No folder selected")

        self.folder_label = ttk.Label(
            folder_row,
            textvariable=self.folder_text,
            style="Muted.TLabel",
        )
        self.folder_label.pack(side="left", fill="x", expand=True, padx=(0, 12))

        ttk.Button(
            folder_row,
            text="Browse",
            style="Secondary.TButton",
            command=self._browse_folder,
        ).pack(side="right")

        preview_card = ttk.Frame(page, style="Card.TFrame", padding=12)
        preview_card.pack(fill="both", expand=True, pady=(0, 8))

        preview_heading = ttk.Frame(preview_card, style="Card.TFrame")
        preview_heading.pack(fill="x", pady=(0, 7))

        ttk.Label(
            preview_heading,
            text="File preview",
            style="Section.TLabel",
        ).pack(side="left")

        ttk.Label(
            preview_heading,
            text="Review the plan before organizing",
            style="Muted.TLabel",
        ).pack(side="right")

        table_frame = ttk.Frame(preview_card, style="Card.TFrame")
        table_frame.pack(fill="both", expand=True)

        columns = ("file", "category", "destination")
        self.file_table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            height=4,
        )
        self.file_table.heading("file", text="FILE")
        self.file_table.heading("category", text="CATEGORY")
        self.file_table.heading("destination", text="PLANNED DESTINATION")

        self.file_table.column("file", width=280, anchor="w")
        self.file_table.column("category", width=150, anchor="w")
        self.file_table.column("destination", width=250, anchor="w")

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.file_table.yview,
        )
        self.file_table.configure(yscrollcommand=scrollbar.set)

        self.file_table.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.status_text = tk.StringVar(
            value="Choose a folder, then preview its files."
        )
        ttk.Label(
            preview_card,
            textvariable=self.status_text,
            style="Muted.TLabel",
        ).pack(anchor="w", pady=(10, 0))

        summary_card = ttk.Frame(page, style="Card.TFrame", padding=12)
        summary_card.pack(fill="x")

        ttk.Label(
            summary_card,
            text="Organization summary",
            style="Section.TLabel",
        ).pack(anchor="w")

        self.total_text = tk.StringVar(value="Files to organize: 0")
        ttk.Label(
            summary_card,
            textvariable=self.total_text,
            style="Card.TLabel",
            font=("Segoe UI", 11, "bold"),
        ).pack(anchor="w", pady=(9, 4))

        self.category_text = tk.StringVar(
            value="Images: 0   Documents: 0   Videos: 0   Audio: 0\n"
                  "Archives: 0   Code Files: 0   Others: 0"
        )
        ttk.Label(
            summary_card,
            textvariable=self.category_text,
            style="Muted.TLabel",
            justify="left",
        ).pack(anchor="w")

        actions = ttk.Frame(page)
        actions.pack(fill="x", pady=(8, 0))

        self.preview_button = ttk.Button(
            actions,
            text="Preview files",
            style="Secondary.TButton",
            command=self._preview_files,
            state="disabled",
        )
        self.preview_button.pack(side="left")

        self.organize_button = ttk.Button(
            actions,
            text="Organize files",
            style="Accent.TButton",
            command=self._organize_files,
            state="disabled",
        )
        self.organize_button.pack(side="right")

    def _browse_folder(self):
        """Let the user choose a folder and reset any earlier preview."""
        folder = filedialog.askdirectory(title="Choose a folder to organize")

        if not folder:
            return

        self.selected_folder = folder
        self.folder_text.set(folder)
        self.preview_items = []
        self._clear_table()
        self._update_summary({})
        self.status_text.set("Folder selected. Click Preview files to continue.")
        self.preview_button.configure(state="normal")
        self.organize_button.configure(state="disabled")

    def _preview_files(self):
        """Show the file categories and safe destination names."""
        if not self.selected_folder:
            return

        try:
            self.preview_items = preview_organization(self.selected_folder)
        except (OSError, ValueError) as error:
            messagebox.showerror("Could not preview folder", str(error))
            return

        self._clear_table()

        counts = {category: 0 for category in self.CATEGORIES}
        for item in self.preview_items:
            counts[item["category"]] += 1
            self.file_table.insert(
                "",
                "end",
                values=(
                    item["name"],
                    item["category"],
                    f'{item["category"]}/{item["destination_name"]}',
                ),
            )

        self._update_summary(counts)
        total = len(self.preview_items)

        if total == 0:
            self.status_text.set(
                "This folder has no files directly inside it. Nothing will be moved."
            )
            self.organize_button.configure(state="disabled")
        else:
            self.status_text.set(
                f"Preview ready: {total} file(s). Check the list before organizing."
            )
            self.organize_button.configure(state="normal")

    def _organize_files(self):
        """Move the files and show the result summary."""
        if not self.selected_folder:
            return

        try:
            result = organize_files(self.selected_folder)
        except (OSError, ValueError) as error:
            messagebox.showerror("Could not organize folder", str(error))
            return

        counts = {category: 0 for category in self.CATEGORIES}
        for category, count in result["summary"].items():
            counts[category] = count

        self._clear_table()
        for item in result["moved_files"]:
            self.file_table.insert(
                "",
                "end",
                values=(
                    item["name"],
                    item["category"],
                    f'{item["category"]}/{item["destination_name"]}',
                ),
            )

        self._update_summary(counts)
        self.preview_items = []
        self.organize_button.configure(state="disabled")

        total = result["total"]
        if result["errors"]:
            self.status_text.set(
                f"Moved {total} file(s); {len(result['errors'])} file(s) had errors."
            )
            messagebox.showwarning(
                "Organization finished with errors",
                f"Moved {total} file(s).\n\n"
                + "\n".join(result["errors"]),
            )
        elif total == 0:
            self.status_text.set("No files were moved.")
            messagebox.showinfo(
                "Nothing to organize",
                "There were no files directly inside the selected folder.",
            )
        else:
            self.status_text.set(f"Done! Organized {total} file(s).")
            messagebox.showinfo(
                "Organization complete",
                f"Successfully organized {total} file(s).",
            )

    def _clear_table(self):
        """Remove all rows from the preview table."""
        for row in self.file_table.get_children():
            self.file_table.delete(row)

    def _update_summary(self, counts):
        """Update the total and category counts shown below the preview."""
        total = sum(counts.values())
        self.total_text.set(f"Files to organize: {total}")

        first_line = (
            f"Images: {counts.get('Images', 0)}   "
            f"Documents: {counts.get('Documents', 0)}   "
            f"Videos: {counts.get('Videos', 0)}   "
            f"Audio: {counts.get('Audio', 0)}"
        )
        second_line = (
            f"Archives: {counts.get('Archives', 0)}   "
            f"Code Files: {counts.get('Code Files', 0)}   "
            f"Others: {counts.get('Others', 0)}"
        )
        self.category_text.set(f"{first_line}\n{second_line}")


if __name__ == "__main__":
    window = tk.Tk()
    app = FileFlowApp(window)
    window.mainloop()
