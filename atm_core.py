"""Core ATM rules for ATMSIM.

This module contains the ATM logic independently of the user interface.
"""

from dataclasses import dataclass, field


@dataclass
class ATM:
    """Stores the ATM session state and validates transactions."""

    stored_pin: str = "1234"
    balance: int = 50000
    daily_limit: int = 20000
    max_pin_attempts: int = 3
    pin_attempts: int = 0
    daily_withdrawn: int = 0
    is_authenticated: bool = False
    is_blocked: bool = False
    transactions: list = field(default_factory=list)

    def verify_pin(self, entered_pin: str) -> tuple[bool, str]:
        """Check a PIN and block the session after three incorrect attempts."""
        if self.is_blocked:
            return False, "Card blocked. No more PIN attempts are allowed."

        if self.is_authenticated:
            return True, "PIN already verified."

        if entered_pin == self.stored_pin:
            self.is_authenticated = True
            return True, "PIN verified successfully."

        self.pin_attempts += 1
        remaining = self.max_pin_attempts - self.pin_attempts

        if remaining <= 0:
            self.is_blocked = True
            return False, "Card Blocked. Maximum PIN attempts exceeded."

        return False, f"Incorrect PIN. {remaining} attempt(s) remaining."

    def withdraw(self, amount: int) -> tuple[bool, str]:
        """Validate and process a withdrawal."""
        if self.is_blocked:
            return False, "This session is blocked."
        if not self.is_authenticated:
            return False, "Please verify your PIN first."
        if amount <= 0:
            return False, "Enter an amount greater than zero."
        if amount % 100 != 0:
            return False, "Amount must be a multiple of ₹100."
        if amount > self.balance:
            return False, "Insufficient balance."
        if self.daily_withdrawn + amount > self.daily_limit:
            remaining = self.daily_limit - self.daily_withdrawn
            return False, f"Daily limit exceeded. You can withdraw ₹{remaining:,} more today."

        self.balance -= amount
        self.daily_withdrawn += amount
        self.transactions.append(amount)
        return True, f"Please collect ₹{amount:,}. Transaction successful."

    def session_summary(self) -> str:
        """Return a short summary for the end of the session."""
        lines = [
            "ATMSIM SESSION SUMMARY",
            "-" * 28,
            f"Successful withdrawals: {len(self.transactions)}",
            f"Total withdrawn today: ₹{self.daily_withdrawn:,}",
            f"Remaining daily limit: ₹{self.daily_limit - self.daily_withdrawn:,}",
            f"Available balance: ₹{self.balance:,}",
        ]
        if self.transactions:
            lines.append("Transactions: " + ", ".join(f"₹{value:,}" for value in self.transactions))
        else:
            lines.append("Transactions: None")
        return "\n".join(lines)
