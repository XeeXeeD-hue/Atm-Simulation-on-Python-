
from atm_core import ATM


def run_console():
    """Run the ATM PIN stage, withdrawal menu, and final mini-statement."""
    atm = ATM()
    print("=" * 38)
    print("       ATMSIM - ATM SIMULATOR")
    print("=" * 38)

    # PIN stage: a counter-controlled while loop allows up to three attempts.
    while atm.pin_attempts < atm.max_pin_attempts and not atm.is_authenticated:
        pin = input("Enter your 4-digit PIN: ").strip()

        # Nested conditions handle authentication and the attempt limit.
        if pin == atm.stored_pin:
            success, message = atm.verify_pin(pin)
            print(message)
        else:
            success, message = atm.verify_pin(pin)
            print(message)
            if atm.is_blocked:
                print("Card Blocked")
                return


    session_active = True
    while session_active:
        print("\n1. Withdraw cash")
        print("2. View balance")
        print("3. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            try:
                amount = int(input("Enter withdrawal amount (₹): "))
                if amount > 0:
                    if amount % 100 == 0:
                        if amount <= atm.balance:
                            if atm.daily_withdrawn + amount <= atm.daily_limit:
                                success, message = atm.withdraw(amount)
                                print(message)
                            else:
                                print("Daily withdrawal limit exceeded.")
                        else:
                            print("Insufficient balance.")
                    else:
                        print("Amount must be a multiple of ₹100.")
                else:
                    print("Amount must be greater than zero.")
            except ValueError:
                print("Invalid input. Enter a whole-number amount.")

        elif choice == "2":
            print(f"Available balance: ₹{atm.balance:,}")
            print(f"Daily amount remaining: ₹{atm.daily_limit - atm.daily_withdrawn:,}")

        elif choice == "3":
            session_active = False

        else:
            print("Invalid choice. Select 1, 2 or 3.")

    
    print()
    print(atm.session_summary())


if __name__ == "__main__":
    run_console()
