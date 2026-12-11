"""Tkinter graphical interface for ATMSIM."""

import tkinter as tk
from tkinter import messagebox
from atm_core import ATM


class ATMSIMApp:
    """Builds and controls the ATM graphical interface."""

    BG = "#101418"
    PANEL = "#1b232b"
    ACCENT = "#c7d0d9"
    TEXT = "#f3f5f7"
    MUTED = "#9aa7b3"
    GREEN = "#66d19e"
    RED = "#ff7777"

    def __init__(self, root):
        self.root = root
        self.atm = ATM()
        self.root.title("ATMSIM | ATM Simulator")
        self.root.geometry("760x620")
        self.root.minsize(360, 560)
        self.root.configure(bg=self.BG)

        self.pin_var = tk.StringVar()
        self.amount_var = tk.StringVar()
        self.status_var = tk.StringVar(value="Enter your 4-digit PIN to continue.")
        self.balance_var = tk.StringVar(value="Balance: ₹•••••")
        self.build_layout()
        self.show_pin_screen()

    def build_layout(self):
        """Create the shared header and responsive content area."""
        self.root.grid_columnconfigure(0, weight=1)
        self.root.grid_rowconfigure(1, weight=1)

        header = tk.Frame(self.root, bg=self.BG, padx=24, pady=20)
        header.grid(row=0, column=0, sticky="ew")
        header.grid_columnconfigure(0, weight=1)

        tk.Label(header, text="ATMSIM", bg=self.BG, fg=self.TEXT,
                 font=("Arial", 22, "bold")).grid(row=0, column=0, sticky="w")
        tk.Label(header, text="SECURE BANKING SIMULATOR", bg=self.BG,
                 fg=self.MUTED, font=("Arial", 9, "bold")).grid(row=1, column=0, sticky="w")

        self.content = tk.Frame(self.root, bg=self.PANEL, padx=24, pady=24)
        self.content.grid(row=1, column=0, sticky="nsew", padx=20, pady=(0, 20))
        self.content.grid_columnconfigure(0, weight=1)

    def clear_content(self):
        for widget in self.content.winfo_children():
            widget.destroy()

    def add_heading(self, title, subtitle):
        tk.Label(self.content, text=title, bg=self.PANEL, fg=self.TEXT,
                 font=("Arial", 19, "bold")).grid(row=0, column=0, sticky="w")
        tk.Label(self.content, text=subtitle, bg=self.PANEL, fg=self.MUTED,
                 font=("Arial", 10), wraplength=620, justify="left").grid(
                     row=1, column=0, sticky="w", pady=(7, 20))

    def make_button(self, parent, text, command, row, column=0, color="#303d49"):
        button = tk.Button(parent, text=text, command=command, bg=color,
                           fg=self.TEXT, activebackground="#465665",
                           activeforeground=self.TEXT, relief="flat",
                           font=("Arial", 11, "bold"), padx=12, pady=12,
                           cursor="hand2")
        button.grid(row=row, column=column, sticky="ew", padx=5, pady=5)
        return button

    def show_pin_screen(self):
        self.clear_content()
        self.add_heading("Welcome", "Verify your PIN to access ATM services.")
        tk.Label(self.content, text="4-DIGIT PIN", bg=self.PANEL, fg=self.MUTED,
                 font=("Arial", 9, "bold")).grid(row=2, column=0, sticky="w")
        entry = tk.Entry(self.content, textvariable=self.pin_var, show="•",
                         justify="center", font=("Arial", 20), bg="#27323c",
                         fg=self.TEXT, insertbackground=self.TEXT, relief="flat")
        entry.grid(row=3, column=0, sticky="ew", ipady=12, pady=(8, 14))
        entry.focus_set()
        self.make_button(self.content, "VERIFY PIN", self.verify_pin, 4, color="#526575")
        tk.Label(self.content, textvariable=self.status_var, bg=self.PANEL,
                 fg=self.RED, font=("Arial", 10), wraplength=600).grid(
                     row=5, column=0, sticky="w", pady=12)
        tk.Label(self.content, text="Demo PIN: 1234", bg=self.PANEL,
                 fg=self.MUTED, font=("Arial", 9)).grid(row=6, column=0, sticky="w")

    def verify_pin(self):
        success, message = self.atm.verify_pin(self.pin_var.get().strip())
        self.status_var.set(message)
        if success:
            self.show_dashboard()
        elif self.atm.is_blocked:
            self.clear_content()
            self.add_heading("Card blocked", "Three incorrect PIN attempts were made.")
            tk.Label(self.content, text="CARD BLOCKED", bg=self.PANEL, fg=self.RED,
                     font=("Arial", 22, "bold")).grid(row=2, column=0, pady=20)
            self.make_button(self.content, "CLOSE SESSION", self.finish_session, 3)

    def show_dashboard(self):
        self.clear_content()
        self.add_heading("Account dashboard", "Your PIN has been verified. Choose an ATM service.")
        self.balance_var.set(f"Available balance: ₹{self.atm.balance:,}")
        tk.Label(self.content, textvariable=self.balance_var, bg="#27323c",
                 fg=self.GREEN, font=("Arial", 16, "bold"), padx=15, pady=18
                 ).grid(row=2, column=0, sticky="ew", pady=(0, 18))
        self.make_button(self.content, "WITHDRAW CASH", self.show_withdraw_screen, 3, color="#526575")
        self.make_button(self.content, "VIEW SESSION SUMMARY", self.show_summary, 4)
        self.make_button(self.content, "EXIT", self.finish_session, 5, color="#3b3033")

    def show_withdraw_screen(self):
        self.clear_content()
        self.add_heading("Cash withdrawal", "Enter an amount in multiples of ₹100. Daily limit: ₹20,000.")
        tk.Label(self.content, text="WITHDRAWAL AMOUNT (₹)", bg=self.PANEL,
                 fg=self.MUTED, font=("Arial", 9, "bold")).grid(row=2, column=0, sticky="w")
        entry = tk.Entry(self.content, textvariable=self.amount_var, justify="center",
                         font=("Arial", 18), bg="#27323c", fg=self.TEXT,
                         insertbackground=self.TEXT, relief="flat")
        entry.grid(row=3, column=0, sticky="ew", ipady=12, pady=(8, 14))
        self.make_button(self.content, "CONFIRM WITHDRAWAL", self.process_withdrawal, 4, color="#526575")
        self.make_button(self.content, "BACK TO DASHBOARD", self.show_dashboard, 5)

    def process_withdrawal(self):
        raw_amount = self.amount_var.get().strip()
        try:
            amount = int(raw_amount)
        except ValueError:
            messagebox.showerror("Invalid amount", "Please enter a whole-number amount.")
            return

        success, message = self.atm.withdraw(amount)
        if success:
            self.amount_var.set("")
            messagebox.showinfo("Transaction", message)
            self.show_dashboard()
        else:
            messagebox.showwarning("Withdrawal not completed", message)

    def show_summary(self):
        self.clear_content()
        self.add_heading("Session summary", "A record of the transactions made in this session.")
        summary = tk.Text(self.content, height=10, bg="#27323c", fg=self.TEXT,
                          font=("Consolas", 11), relief="flat", padx=12, pady=12,
                          wrap="word")
        summary.grid(row=2, column=0, sticky="nsew")
        summary.insert("1.0", self.atm.session_summary())
        summary.configure(state="disabled")
        self.make_button(self.content, "BACK TO DASHBOARD", self.show_dashboard, 3)

    def finish_session(self):
        messagebox.showinfo("ATMSIM", self.atm.session_summary())
        self.root.destroy()


if __name__ == "__main__":
    window = tk.Tk()
    app = ATMSIMApp(window)
    window.mainloop()
