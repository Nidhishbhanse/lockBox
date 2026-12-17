import customtkinter as ctk
import tkinter as tk
from tkinter import font
from pathlib import Path

from workspace import build_workspace
from hash_generator import generate_hash
from password_strength import analyze_password
from time_estimator import estimate
import brute_force
import dictionary_attack


ctk.set_appearance_mode("dark")


class lockBox(ctk.CTk):
    def __init__(self):
        fonts = Path(__file__).parent / "fonts"

        for file in ["MonaspaceNeon-Regular.otf",
                     "MonaspaceNeon-Bold.otf"]:
            loaded = ctk.FontManager.windows_load_font(
                str(fonts / file), private=True, enumerable=True
            )

            if not loaded:
                raise RuntimeError("Could not load " + file)

        super().__init__()

        self.title("lockBox")
        self.geometry("1000x650")
        self.configure(fg_color="#24283B")

        self.terminal_font = font.Font(
            family="Monaspace Neon", size=17
        )

        terminal_parent = build_workspace(self)

        self.terminal = tk.Text(
            terminal_parent,
            bg="#24283B",
            fg="#C0CAF5",
            font=self.terminal_font,
            borderwidth=0,
            highlightthickness=0,
            padx=20,
            pady=20
        )

        self.terminal.pack(fill="both", expand=True)

        # Terminal colors and typography

        self.terminal.tag_config(
            "heading", font=("Monaspace Neon", 18, "bold")
        )

        self.terminal.tag_config("info", foreground="#BB9AF7")
        self.terminal.tag_config("ok", foreground="#9ECE6A")
        self.terminal.tag_config("number", foreground="#FF9E64")
        self.terminal.tag_config("blue", foreground="#7AA2F7")
        self.terminal.tag_config("purple", foreground="#BB9AF7")
        self.terminal.tag_config("green", foreground="#9ECE6A")
        self.terminal.tag_config("command", foreground="#1ABC9C")
        self.terminal.tag_config("error", foreground="#F7768E")

        # Command history

        self.command_history = []
        self.history_index = 0
        self.history_draft = ""

        # Startup messages

        self.terminal.insert(
            "end", "SECURITY WORKBENCH\n", "heading"
        )

        self.terminal.insert("end", "version ")
        self.terminal.insert("end", "1.0.0\n\n", "number")

        self.terminal.insert("end", "[INFO]", "info")
        self.terminal.insert("end", "  Initializing workspace\n")

        self.terminal.insert("end", "[OK]", "ok")
        self.terminal.insert("end", "    Educational modules loaded\n")

        self.terminal.insert("end", "[OK]", "ok")
        self.terminal.insert("end", "    Local environment ready\n\n")

        self.terminal.insert("end", "Type ")
        self.terminal.insert("end", "'help'", "green")
        self.terminal.insert(
            "end", " to view available commands.\n\n"
        )

        self.show_prompt()

        self.terminal.bind(
            "<Button-1>",
            lambda event: self.after_idle(self.focus_command)
        )

        self.after(200, self.focus_command)

        print("Font:", self.terminal_font.actual("family"))

    # Create interactive command prompt

    def show_prompt(self):
        self.terminal.configure(state="normal")

        self.terminal.mark_set("prompt_start", "end-1c")
        self.terminal.mark_gravity("prompt_start", "left")

        self.write_prompt()

        self.command_entry = tk.Entry(
            self.terminal,
            font=self.terminal_font,
            bg="#24283B",
            fg="#C0CAF5",
            insertbackground="#C0CAF5",
            relief="flat",
            borderwidth=0,
            highlightthickness=0,
            width=34
        )

        self.terminal.window_create(
            "end-1c", window=self.command_entry
        )

        self.command_entry.bind("<Return>", self.run_command)
        self.command_entry.bind("<Up>", self.previous_command)
        self.command_entry.bind("<Down>", self.next_command)
        self.command_entry.bind("<Tab>", self.autocomplete)

        self.terminal.configure(state="disabled")
        self.terminal.see("end")

        self.after_idle(self.focus_command)

    # Command prompt styling

    def write_prompt(self):
        self.terminal.insert("end", ".", ())
        self.terminal.insert("end", "lockBox", "blue")
        self.terminal.insert("end", "_>", "purple")
        self.terminal.insert("end", " ", ())

    # Keyboard focus

    def focus_command(self, event=None):
        if self.command_entry.winfo_exists():
            if self.command_entry.winfo_viewable():
                self.command_entry.focus_set()
                self.command_entry.icursor("end")

    # Retrieve previous command

    def previous_command(self, event=None):
        if self.command_history:
            if self.history_index == len(self.command_history):
                self.history_draft = self.command_entry.get()

            if self.history_index > 0:
                self.history_index -= 1

            self.command_entry.delete(0, "end")

            self.command_entry.insert(
                0, self.command_history[self.history_index]
            )

        return "break"

    # Retrieve next command

    def next_command(self, event=None):
        if self.history_index < len(self.command_history):
            self.history_index += 1

            self.command_entry.delete(0, "end")

            if self.history_index < len(self.command_history):
                self.command_entry.insert(
                    0, self.command_history[self.history_index]
                )
            else:
                self.command_entry.insert(0, self.history_draft)

        return "break"

    # Command autocomplete

    def autocomplete(self, event=None):
        commands = [
            "help", "hash", "strength", "estimate",
            "brute", "dictionary", "analytics",
            "clear", "version", "exit"
        ]

        typed = self.command_entry.get()

        if not typed or any(c.isspace() for c in typed):
            return "break"

        matches = [
            command for command in commands
            if command.startswith(typed.lower())
        ]

        if len(matches) == 1:
            self.command_entry.delete(0, "end")
            self.command_entry.insert(0, matches[0] + " ")

        return "break"

    # Process entered commands

    def run_command(self, event=None):
        typed = self.command_entry.get()

        if typed.strip():
            if not self.command_history or self.command_history[-1] != typed:
                self.command_history.append(typed)

        self.history_index = len(self.command_history)
        self.history_draft = ""

        parts = typed.strip().split(maxsplit=1)

        command = parts[0].lower() if parts else ""
        argument = parts[1] if len(parts) > 1 else ""

        if command == "exit":
            self.destroy()
            return "break"

        self.terminal.configure(state="normal")

        self.terminal.delete("prompt_start", "end-1c")

        if command == "clear":
            self.terminal.delete("1.0", "end")

        else:
            self.write_prompt()
            self.terminal.insert("end", typed + "\n", ())

            try:
                self.execute(command, argument)

            except (ValueError, ImportError) as error:
                self.terminal.insert("end", "[ERROR] ", "error")
                self.terminal.insert(
                    "end", str(error) + "\n\n", ()
                )

        self.show_prompt()

        return "break"

    # Display command output

    def output(self, message):
        self.terminal.insert("end", message + "\n\n", ())

    # Execute application commands

    def execute(self, command, argument):

        # Help command

        if command == "help":
            self.terminal.insert(
                "end", "\nAvailable commands:\n\n", ()
            )

            commands = [
                ("help", "Show available commands"),
                ("hash <algorithm> <text>", "Generate a cryptographic hash"),
                ("strength <sample>", "Analyze password strength"),
                ("estimate <charset> <length>", "Estimate search space"),
                ("brute", "Run PIN simulation"),
                ("dictionary", "Run dictionary simulation"),
                ("analytics", "Show search-space chart"),
                ("clear", "Clear terminal"),
                ("version", "Display application version"),
                ("exit", "Close lockBox")
            ]

            for name, description in commands:
                self.terminal.insert(
                    "end", f"  {name:<30}", "command"
                )

                self.terminal.insert(
                    "end", description + "\n", ()
                )

            self.terminal.insert("end", "\n", ())

        # Version command

        elif command == "version":
            self.terminal.insert("end", "lockBox version ", ())
            self.terminal.insert("end", "1.0.0\n\n", "number")

        # Hash generator

        elif command == "hash":
            parts = argument.split(maxsplit=1)

            if len(parts) != 2:
                self.terminal.insert("end", "\n[INFO]", "info")
                self.terminal.insert("end", " Hash generator\n\n", ())

                self.terminal.insert("end", "Usage: ", ())

                self.terminal.insert(
                    "end", "hash <algorithm> <text>\n\n", "command"
                )

                self.terminal.insert(
                    "end", "Supported algorithms:\n", ()
                )

                algorithms = [
                    ("md5", "128-bit hash"),
                    ("sha1", "160-bit hash"),
                    ("sha256", "256-bit hash")
                ]

                for name, description in algorithms:
                    self.terminal.insert(
                        "end", f"  {name:<12}", "command"
                    )

                    self.terminal.insert(
                        "end", description + "\n", ()
                    )

                self.terminal.insert("end", "\nExample: ", ())

                self.terminal.insert(
                    "end", "hash sha256 hello\n\n", "blue"
                )

                return

            algorithm, sample = parts

            digest = generate_hash(sample, algorithm.lower())

            self.output(
                f"{algorithm.upper()} digest:\n{digest}\n"
                "Educational hash only; not suitable for password storage."
            )

        # Password strength analyzer

        elif command == "strength":
            if not argument:
                self.terminal.insert("end", "\n[INFO]", "info")

                self.terminal.insert(
                    "end", " Password strength analyzer\n\n", ()
                )

                self.terminal.insert("end", "Usage: ", ())

                self.terminal.insert(
                    "end", "strength <sample>\n\n", "command"
                )

                self.terminal.insert(
                    "end", "Analysis includes:\n", ()
                )

                self.terminal.insert("end", "  Password length\n", ())
                self.terminal.insert("end", "  Character diversity\n", ())
                self.terminal.insert("end", "  Predictable patterns\n", ())

                self.terminal.insert("end", "\nExample: ", ())

                self.terminal.insert(
                    "end", "strength password123\n\n", "blue"
                )

                return

            rating, length, groups, predictable = analyze_password(argument)

            self.output(
                f"Assessment: {rating}\n"
                f"Length: {length}\n"
                f"Character groups: {groups}/4\n"
                f"Simple predictable pattern: {predictable}\n"
                "Use long, unique, randomly generated passwords. "
                "This is a basic heuristic."
            )

        # Password time estimator

        elif command == "estimate":
            parts = argument.split()

            if len(parts) != 2:
                self.terminal.insert("end", "\n[INFO]", "info")

                self.terminal.insert(
                    "end", " Password time estimator\n\n", ()
                )

                self.terminal.insert("end", "Usage: ", ())

                self.terminal.insert(
                    "end", "estimate <charset> <length>\n\n", "command"
                )

                self.terminal.insert(
                    "end", "Available character sets:\n", ()
                )

                charsets = [
                    ("digits", "Numbers only"),
                    ("lower", "Lowercase letters"),
                    ("letters", "Uppercase and lowercase"),
                    ("alnum", "Letters and numbers"),
                    ("symbols", "Letters, numbers and symbols")
                ]

                for name, description in charsets:
                    self.terminal.insert(
                        "end", f"  {name:<12}", "command"
                    )

                    self.terminal.insert(
                        "end", description + "\n", ()
                    )

                self.terminal.insert(
                    "end", "\nSupported length: 1-32\n", ()
                )

                self.terminal.insert("end", "\nExample: ", ())

                self.terminal.insert(
                    "end", "estimate digits 4\n\n", "blue"
                )

                return

            try:
                length = int(parts[1])

            except ValueError:
                raise ValueError(
                    "Password length must be a whole number."
                )

            count, seconds = estimate(parts[0].lower(), length)

            self.output(
                f"Possible combinations: {count:,}\n"
                f"Illustrative maximum search time: {seconds:,.2f} seconds\n"
                "Assumes 1,000 hypothetical guesses/second, "
                "uniform fixed-length input."
            )

        # Brute-force simulation

        elif command == "brute":
            if argument:
                raise ValueError(
                    "This simulation uses a fixed fictional PIN only."
                )

            pin, attempts, total = brute_force.simulate()

            self.output(
                f"Modeled sample PIN: {pin}\n"
                f"Modeled attempts: {attempts:,}\n"
                f"Search space: {total:,}\n"
                "No real credentials or hashes are tested."
            )

        # Dictionary simulation

        elif command == "dictionary":
            if argument:
                raise ValueError(
                    "This simulation uses a fixed fictional dataset only."
                )

            sample, attempts, total = dictionary_attack.simulate()

            self.output(
                f"Fictional sample: {sample}\n"
                f"Modeled attempts: {attempts}/{total}\n"
                "Predictable passwords can be easier to guess."
            )

        # Performance analytics

        elif command == "analytics":
            if self.open_analytics():
                self.output("Analytics opened.")
            else:
                self.output("Analytics unavailable. Check the Analytics tab.")

        # Invalid command handling

        elif command:
            self.terminal.insert("end", "[ERROR] ", "error")

            self.output("Unknown command. Type 'help'.")
