import tkinter as tk
from analytics import build_chart

BACKGROUND = "#24283B"
PANEL = "#1F2335"
TEXT = "#C0CAF5"
MUTED = "#7983A6"
ACCENT = "#1ABC9C"

FONT = ("Monaspace Neon", 15)


def build_workspace(app):

    tab_bar = tk.Frame(app, bg=PANEL)
    tab_bar.pack(fill="x")

    content = tk.Frame(app, bg=BACKGROUND)
    content.pack(fill="both", expand=True)

    terminal = tk.Frame(content, bg=BACKGROUND)
    guide = tk.Frame(content, bg=BACKGROUND)
    analytics = tk.Frame(content, bg=BACKGROUND)

    pages = {
        "Terminal": terminal,
        "Guide": guide,
        "Analytics": analytics
    }

    tabs = {}
    chart = None

    def open_tab(name):
        nonlocal chart

        for page in pages.values():
            page.pack_forget()

        for title, button in tabs.items():
            button.configure(
                bg=BACKGROUND if title == name else PANEL,
                fg=ACCENT if title == name else MUTED
            )

        pages[name].pack(fill="both", expand=True)

        if name == "Terminal":
            if hasattr(app, "command_entry"):
                app.after_idle(app.focus_command)

        elif name == "Analytics" and chart is None:
            for widget in analytics.winfo_children():
                widget.destroy()

            try:
                chart = build_chart(analytics)

            except ImportError:
                tk.Label(
                    analytics,
                    text="Matplotlib is required for analytics.",
                    bg=BACKGROUND,
                    fg="#F7768E",
                    font=FONT
                ).pack(pady=20)

                return False

        return True

    # Navigation tabs

    for name in pages:
        tabs[name] = tk.Button(
            tab_bar,
            text=name,
            command=lambda name=name: open_tab(name),
            font=FONT,
            bg=PANEL,
            fg=MUTED,
            activebackground=BACKGROUND,
            activeforeground=ACCENT,
            relief="flat",
            borderwidth=0,
            highlightthickness=0,
            cursor="hand2",
            padx=20,
            pady=10
        )

        tabs[name].pack(side="left")

    # Separate command guide

    guide_text = tk.Text(
        guide,
        bg=BACKGROUND,
        fg=TEXT,
        font=app.terminal_font,
        borderwidth=0,
        highlightthickness=0,
        padx=20,
        pady=20,
        wrap="word"
    )

    guide_text.pack(fill="both", expand=True)

    guide_text.tag_config(
        "heading",
        font=("Monaspace Neon", 18, "bold")
    )

    guide_text.tag_config(
        "command", foreground=ACCENT
    )

    guide_text.insert("end", "COMMAND GUIDE\n\n", "heading")

    commands = [
        ("help", "Show available commands."),
        ("hash <algorithm> <text>",
         "Generate MD5, SHA-1 or SHA-256 hashes."),
        ("strength <sample>",
         "Analyze a fictional password."),
        ("estimate <charset> <length>",
         "Calculate theoretical search space."),
        ("brute", "Run educational PIN simulation."),
        ("dictionary", "Run dictionary simulation."),
        ("analytics", "Open the Analytics tab."),
        ("version", "Display application version."),
        ("clear", "Clear terminal output."),
        ("exit", "Close lockBox.")
    ]

    for name, description in commands:
        guide_text.insert("end", name + "\n", "command")
        guide_text.insert("end", description + "\n\n", ())

    guide_text.insert(
        "end", "Use fictional sample passwords only.", ()
    )

    guide_text.configure(state="disabled")

    app.open_analytics = lambda: open_tab("Analytics")

    open_tab("Terminal")

    return terminal
