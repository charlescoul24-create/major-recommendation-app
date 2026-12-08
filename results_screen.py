# results_screen.py
# Role 3: Results Screen - displays top 3 matches and Bonus report-saving controls.

import tkinter as tk
from tkinter import messagebox
from report import build_report, save_report

# Theme palette
BG_COLOR = "#F3F6FA"
NAVY = "#1B365D"
NAVY_ACTIVE = "#122642"
ORANGE = "#E87722"
ORANGE_ACTIVE = "#CF6515"
CARD_BG = "#FFFFFF"
BORDER_COLOR = "#D8E1EB"
TEXT_DARK = "#0F172A"
TEXT_MUTED = "#334155"


# Centers the results window on screen with sufficient space for 3 cards + report controls.
def _center_window(window, width: int, height: int) -> None:
    screen_w = window.winfo_screenwidth()
    screen_h = window.winfo_screenheight()
    pos_x = max(0, (screen_w - width) // 2)
    pos_y = max(0, (screen_h - height) // 2)
    window.geometry(f"{width}x{height}+{pos_x}+{pos_y}")


# Clears the quiz window and displays the top 3 ranked matches plus Save Report & Close controls.
def show_results(window: tk.Toplevel, assessment, answers: list) -> None:
    for widget in window.winfo_children():
        widget.destroy()

    window.title("Your Results")
    window.configure(bg=BG_COLOR)
    window.minsize(680, 640)
    _center_window(window, 740, 680)

    # Top Navy Banner
    header_bar = tk.Frame(window, bg=NAVY, padx=28, pady=16)
    header_bar.pack(fill="x")

    tk.Label(
        header_bar,
        text="Your Results",
        font=("Segoe UI", 18, "bold"),
        bg=NAVY,
        fg="#FFFFFF",
    ).pack(anchor="w")

    tk.Label(
        header_bar,
        text="Your top 3 academic major recommendations based on 25 weighted criteria",
        font=("Segoe UI", 10),
        bg=NAVY,
        fg="#CBD5E1",
    ).pack(anchor="w", pady=(2, 0))

    tk.Frame(window, bg=ORANGE, height=4).pack(fill="x")

    # Container for the 3 recommendation cards
    cards_area = tk.Frame(window, bg=BG_COLOR, padx=28, pady=14)
    cards_area.pack(fill="both", expand=True)

    matches = assessment.top_matches(answers)

    for rank, (total, choice) in enumerate(matches, start=1):
        percent = choice.match_percent(answers)
        is_top = rank == 1

        border_col = ORANGE if is_top else BORDER_COLOR
        border_pad = 2 if is_top else 1
        card_outer = tk.Frame(cards_area, bg=border_col, padx=border_pad, pady=border_pad)
        card_outer.pack(fill="x", pady=6)

        card = tk.Frame(card_outer, bg=CARD_BG, padx=18, pady=12)
        card.pack(fill="x")

        title_row = tk.Frame(card, bg=CARD_BG)
        title_row.pack(fill="x")

        heading_text = (
            str(rank)
            + ". "
            + choice.name
            + ": "
            + str(total)
            + " points ("
            + str(percent)
            + "% match)"
        )
        if is_top:
            heading_text += "  —  Your top match!"

        tk.Label(
            title_row,
            text=heading_text,
            font=("Segoe UI", 11, "bold"),
            bg=CARD_BG,
            fg=NAVY if not is_top else TEXT_DARK,
            wraplength=540,
            justify="left",
        ).pack(side="left", anchor="w")

        if is_top:
            tk.Label(
                title_row,
                text="★ TOP MATCH",
                font=("Segoe UI", 8, "bold"),
                bg="#FFF3E0",
                fg="#C2590A",
                padx=8,
                pady=2,
            ).pack(side="right")

        # Visual percentage match bar
        bar_track = tk.Frame(card, bg="#E2E8F0", height=6)
        bar_track.pack(fill="x", pady=(6, 8))
        fill_ratio = max(0.02, min(1.0, percent / 100.0))
        bar_fill = tk.Frame(bar_track, bg=ORANGE if is_top else NAVY, height=6)
        bar_fill.place(relx=0, rely=0, relwidth=fill_ratio, relheight=1.0)

        tk.Label(
            card,
            text=choice.description,
            font=("Segoe UI", 10),
            bg=CARD_BG,
            fg=TEXT_MUTED,
            wraplength=630,
            justify="left",
        ).pack(anchor="w")

    # Bottom Action Bar: Bonus Save Report + Close button
    footer_border = tk.Frame(window, bg=BORDER_COLOR, padx=1, pady=1)
    footer_border.pack(fill="x", padx=28, pady=(0, 18))

    footer = tk.Frame(footer_border, bg=CARD_BG, padx=18, pady=12)
    footer.pack(fill="x")

    tk.Label(
        footer,
        text="Your Name:",
        font=("Segoe UI", 10, "bold"),
        bg=CARD_BG,
        fg=TEXT_DARK,
    ).pack(side="left", padx=(0, 8))

    name_entry = tk.Entry(
        footer,
        width=22,
        font=("Segoe UI", 10),
        relief="solid",
        bd=1,
    )
    name_entry.pack(side="left", ipady=4, padx=(0, 10))

    # Callback that builds and saves a unique report file without overwriting old reports.
    def on_save_report() -> None:
        user_name = name_entry.get().strip()
        if not user_name:
            messagebox.showerror("Missing Name", "Please enter your name before saving a report.")
            return
        report_text = build_report(user_name, assessment, answers)
        saved_path = save_report(report_text, user_name, "reports")
        messagebox.showinfo("Report Saved", "Saved your report to:\n" + saved_path)

    tk.Button(
        footer,
        text="Save Report",
        font=("Segoe UI", 10, "bold"),
        bg=ORANGE,
        fg="#FFFFFF",
        activebackground=ORANGE_ACTIVE,
        activeforeground="#FFFFFF",
        relief="flat",
        bd=0,
        padx=16,
        pady=7,
        cursor="hand2",
        command=on_save_report,
    ).pack(side="left")

    tk.Button(
        footer,
        text="Close",
        width=12,
        font=("Segoe UI", 10, "bold"),
        bg=NAVY,
        fg="#FFFFFF",
        activebackground=NAVY_ACTIVE,
        activeforeground="#FFFFFF",
        relief="flat",
        bd=0,
        pady=7,
        cursor="hand2",
        command=window.destroy,
    ).pack(side="right")
