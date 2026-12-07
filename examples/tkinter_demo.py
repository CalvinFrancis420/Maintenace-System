# SPDX-License-Identifier: Apache-2.0
"""A small Tkinter component gallery populated only with synthetic examples.

Run with: python -m examples.tkinter_demo
"""

from __future__ import annotations

import tkinter as tk
from tkinter import messagebox, ttk

from examples.form_validation import required_text, validate_date_range


class DemoApp(tk.Tk):
    """Compose a few reusable widgets into a runnable desktop demonstration."""

    def __init__(self) -> None:
        super().__init__()
        self.title("Tkinter Portfolio Examples")
        self.geometry("900x560")
        self.minsize(720, 440)
        self.configure(bg="#f3f6fa")

        style = ttk.Style(self)
        style.configure("Title.TLabel", font=("Segoe UI", 18, "bold"))
        style.configure("Muted.TLabel", foreground="#526174")

        shell = ttk.Frame(self, padding=22)
        shell.pack(fill="both", expand=True)
        ttk.Label(shell, text="Desktop UI patterns", style="Title.TLabel").pack(anchor="w")
        ttk.Label(
            shell,
            text="Independent Tkinter examples · synthetic data · no product database",
            style="Muted.TLabel",
        ).pack(anchor="w", pady=(4, 18))

        self.pages = ttk.Notebook(shell)
        self.pages.pack(fill="both", expand=True)
        self._build_form_page()
        self._build_table_page()

    def _build_form_page(self) -> None:
        page = ttk.Frame(self.pages, padding=20)
        self.pages.add(page, text="Validated form")
        ttk.Label(page, text="Create a sample work item", style="Title.TLabel").grid(
            row=0, column=0, columnspan=2, sticky="w", pady=(0, 18)
        )

        ttk.Label(page, text="Title").grid(row=1, column=0, sticky="w", pady=6)
        self.title_entry = ttk.Entry(page, width=42)
        self.title_entry.grid(row=1, column=1, sticky="ew", pady=6)
        self.title_entry.insert(0, "Inspect sample pump")

        ttk.Label(page, text="Start date (YYYY-MM-DD)").grid(row=2, column=0, sticky="w", pady=6)
        self.start_entry = ttk.Entry(page, width=42)
        self.start_entry.grid(row=2, column=1, sticky="ew", pady=6)
        self.start_entry.insert(0, "2026-12-08")

        ttk.Label(page, text="End date (YYYY-MM-DD)").grid(row=3, column=0, sticky="w", pady=6)
        self.end_entry = ttk.Entry(page, width=42)
        self.end_entry.grid(row=3, column=1, sticky="ew", pady=6)
        self.end_entry.insert(0, "2026-12-08")

        ttk.Button(page, text="Validate form", command=self._validate_form).grid(
            row=4, column=1, sticky="e", pady=(14, 0)
        )
        page.columnconfigure(1, weight=1)

    def _validate_form(self) -> None:
        try:
            title = required_text(self.title_entry.get(), "Title")
            start, end = validate_date_range(self.start_entry.get(), self.end_entry.get())
        except ValueError as exc:
            messagebox.showwarning("Check the form", str(exc), parent=self)
            return
        messagebox.showinfo(
            "Example accepted", f"{title}\n{start.isoformat()} through {end.isoformat()}", parent=self
        )

    def _build_table_page(self) -> None:
        page = ttk.Frame(self.pages, padding=20)
        self.pages.add(page, text="Table view")
        ttk.Label(page, text="Sample equipment list", style="Title.TLabel").pack(anchor="w")
        columns = ("asset", "location", "state")
        table = ttk.Treeview(page, columns=columns, show="headings", height=10)
        for key, heading, width in (
            ("asset", "Asset", 250),
            ("location", "Location", 250),
            ("state", "Status", 150),
        ):
            table.heading(key, text=heading)
            table.column(key, width=width, anchor="w")
        table.pack(fill="both", expand=True, pady=(16, 0))
        for row in (
            ("Pump A-01", "Sample site north", "Scheduled"),
            ("Panel B-14", "Sample site east", "In progress"),
            ("Inverter C-03", "Sample site west", "Complete"),
        ):
            table.insert("", "end", values=row)


def main() -> None:
    DemoApp().mainloop()


if __name__ == "__main__":
    main()

