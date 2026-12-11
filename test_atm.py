"""Unit tests for the ATMSIM business rules."""

import unittest
from atm_core import ATM


class TestATM(unittest.TestCase):
    def test_three_wrong_pins_block_card(self):
        atm = ATM()
        atm.verify_pin("0000")
        atm.verify_pin("1111")
        success, message = atm.verify_pin("2222")
        self.assertFalse(success)
        self.assertTrue(atm.is_blocked)
        self.assertIn("Blocked", message)

    def test_correct_pin_authenticates(self):
        atm = ATM()
        success, _ = atm.verify_pin("1234")
        self.assertTrue(success)
        self.assertTrue(atm.is_authenticated)

    def test_withdrawal_reduces_balance(self):
        atm = ATM()
        atm.verify_pin("1234")
        success, _ = atm.withdraw(500)
        self.assertTrue(success)
        self.assertEqual(atm.balance, 49500)

    def test_amount_must_be_multiple_of_100(self):
        atm = ATM()
        atm.verify_pin("1234")
        success, _ = atm.withdraw(550)
        self.assertFalse(success)
        self.assertEqual(atm.balance, 50000)

    def test_case_study_550_withdrawal_is_rejected(self):
        atm = ATM()
        atm.verify_pin("1234")
        success, message = atm.withdraw(550)
        self.assertFalse(success)
        self.assertIn("multiple of ₹100", message)
        self.assertEqual(atm.balance, 50000)

    def test_cannot_withdraw_more_than_balance(self):
        atm = ATM(balance=1000)
        atm.verify_pin("1234")
        success, _ = atm.withdraw(1100)
        self.assertFalse(success)
        self.assertEqual(atm.balance, 1000)

    def test_daily_limit(self):
        atm = ATM()
        atm.verify_pin("1234")
        self.assertTrue(atm.withdraw(10000)[0])
        self.assertTrue(atm.withdraw(10000)[0])
        self.assertFalse(atm.withdraw(100)[0])
        self.assertEqual(atm.daily_withdrawn, 20000)


if __name__ == "__main__":
    unittest.main()
