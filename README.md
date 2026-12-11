# ATMSIM – ATM PIN Verification and Withdrawal Simulator

**Course:** Programming Fundamentals with Python  
**Case Study No.:** 72  
**Topics:** `while` loop, nested conditions, input validation, attempt limits

## 1. Project overview

ATMSIM is a Python ATM training simulator. It verifies a user's PIN, blocks the session after three incorrect attempts, and allows repeated withdrawals while enforcing the account balance and a daily withdrawal limit.

This project includes:
- A Tkinter graphical interface (`app.py`).
- A command-line console version (`console.py`) matching the wording of the case study.
- Shared ATM rules (`atm_core.py`).
- Automated tests (`test_atm.py`).

## 2. Requirements implemented

| Requirement | Implementation |
|---|---|
| Three PIN attempts | Maximum of three incorrect attempts |
| Card blocked | Session stops after the third wrong PIN |
| Correct PIN | Demo PIN is `1234` |
| Opening balance | ₹50,000 |
| Withdrawal denomination | Positive multiples of ₹100 |
| Balance validation | Cannot withdraw more than available balance |
| Daily withdrawal limit | ₹20,000 per session/day |
| Repeated withdrawals | Continue until the user exits |
| Session mini-statement | Count, amounts, total withdrawn and remaining balance |

The PIN and opening balance are stored as variables in the program. The demo values are intentionally visible for evaluation and must not be used as real banking credentials.

## 3. Requirement-by-requirement checklist

| Case-study requirement / task | Where it is fulfilled |
|---|---|
| Stored PIN and opening balance defined as variables | `ATM` fields in `atm_core.py` |
| Three PIN attempts | `verify_pin()` and PIN `while` loop in `console.py` |
| Print Card Blocked and stop after three wrong PINs | PIN stage in `console.py`; blocked screen in `app.py` |
| Withdrawal is a multiple of ₹100 | `withdraw()` in `atm_core.py` |
| Withdrawal cannot exceed current balance | `withdraw()` in `atm_core.py` |
| Total daily withdrawal cannot exceed ₹20,000 | `daily_withdrawn` check in `withdraw()` |
| Repeated withdrawals until Exit | Condition-controlled `while` loop in `console.py` |
| Mini-statement printed at session end | `session_summary()` and exit flow in `console.py` |
| Task 1: PIN-stage and withdrawal-stage flowcharts | Flowcharts in this README |
| Task 2: `while` loops and nested `if` statements | Explicitly shown in `console.py` |
| Task 3: specified test scenarios | Test table below and automated tests |
| Task 4: comments, docstrings and clear responsibilities | Docstrings/comments and separate modules |

## 4. How to run

Python 3.10 or later is recommended. Tkinter is included with most standard Python installations.

### Graphical interface
```bash
python app.py
```

### Console version
```bash
python console.py
```

### Run automated tests
```bash
python -m unittest -v
```

No third-party packages are required.

## 5. Suggested test cases

| Test | Input/action | Expected result |
|---|---|---|
| Three wrong PINs | 0000, 1111, 2222 | Card blocked; session stops |
| Correct PIN | 1234 | Dashboard/menu is displayed |
| Correct PIN then three withdrawals | 5000, 4000, 1000 | All succeed; total ₹10,000 |
| Above balance | Try ₹60,000 | Rejected; balance unchanged |
| Invalid denomination | Try ₹550 | Rejected; must be a multiple of ₹100 |
| Daily limit | Withdraw ₹20,000, then ₹100 | Second request rejected |
| Exit | Choose Exit | Mini-statement is displayed |

For the task's ₹550 test, the expected result is rejection because ₹550 is not a multiple of ₹100. The program must not deduct money.

## 6. Flowcharts

### PIN verification stage
```mermaid
flowchart TD
    A([Start]) --> B[Set PIN attempts to 0]
    B --> C[/Enter PIN/]
    C --> D{PIN correct?}
    D -- Yes --> E[Allow ATM access]
    D -- No --> F[Increase attempt counter]
    F --> G{Attempts reached 3?}
    G -- No --> C
    G -- Yes --> H[Display Card Blocked]
    H --> I([Stop])
    E --> J([Go to withdrawal stage])
```

### Withdrawal stage
```mermaid
flowchart TD
    A([ATM menu]) --> B[/Enter choice/]
    B --> C{Choice}
    C -- Withdraw --> D[/Enter amount/]
    D --> E{Positive and multiple of 100?}
    E -- No --> F[Display validation message]
    E -- Yes --> G{Within balance and daily limit?}
    G -- No --> H[Reject withdrawal]
    G -- Yes --> I[Deduct amount and update total]
    F --> A
    H --> A
    I --> A
    C -- Balance --> J[Display balance]
    J --> A
    C -- Exit --> K[Print mini-statement]
    K --> L([Stop])
    C -- Invalid --> M[Display invalid choice]
    M --> A
```

## 7. Analytical questions

### Q1. Explain the difference between using a counter-controlled loop and a condition-controlled loop for the PIN stage.

A counter-controlled loop runs a fixed number of times. In this program, the PIN stage allows a maximum of three attempts, so a counter tracks incorrect entries. A condition-controlled loop continues while a condition remains true. The withdrawal stage uses this approach because the user can make repeated withdrawals until choosing Exit.

### Q2. What are the main limitations of your solution, and how would you improve it for real-world use?

This is an educational simulator, not a real banking system. It uses a demo PIN stored in the source code, keeps account data in memory, and does not connect to a bank server or database. A real system would require secure PIN storage and verification, encrypted communication, user authentication, persistent transaction records, audit logs, server-side transaction checks, and proper handling of network or hardware failures.

### Q3. Which test cases were the most important for finding errors, and why?

The three-wrong-PIN test is important because it checks the security rule and ensures the session stops after the attempt limit. The withdrawal-above-balance and daily-limit tests are important because they prevent invalid deductions. The ₹550 test checks denomination validation. Testing repeated valid withdrawals and exiting also verifies that the loop updates the balance and prints an accurate mini-statement.

## 8. Code organisation

- `atm_core.py` – ATM state, PIN validation, withdrawal rules and mini-statement.
- `app.py` – Tkinter screens and user interactions.
- `console.py` – Text-based interface using loops and input statements.
- `test_atm.py` – Automated tests for important edge cases.

Each file has a focused responsibility. The core rules are shared by both interfaces, avoiding duplicated transaction logic.

## 9. Important notes for demonstration

- Demo PIN: `1234`
- Opening balance: `₹50,000`
- Daily withdrawal limit: `₹20,000`
- Withdrawal denomination: multiples of `₹100`
- A ₹550 withdrawal is deliberately rejected.
- The daily limit is tracked for the current simulator session; it resets when the program is restarted. A real system would store the date and daily total persistently.
