"""
Borrower class for SOLA
Manages borrower account information and borrowed items
"""

from typing import Optional
from datetime import datetime
from borrowed_items import BorrowedItems
import hashlib


class Borrower:
    """Represents a borrower in the library system"""
    
    _account_counter = 1000  # Starting account number
    
    def __init__(self, first_name: str, last_name: str, username: str, password: str):
        self.first_name = first_name
        self.last_name = last_name
        self.username = username
        self._password_hash = self._hash_password(password)
        self.account_number = str(self._generate_account_number())
        self.borrowed_items = BorrowedItems(self.account_number)
        self.total_fine_paid = 0.0
        self.account_created_date = datetime.now()
    
    @staticmethod
    def _hash_password(password: str) -> str:
        """Hash password for security"""
        return hashlib.sha256(password.encode()).hexdigest()
    
    @classmethod
    def _generate_account_number(cls) -> str:
        """Generate unique account number"""
        account = cls._account_counter
        cls._account_counter += 1
        return str(account)
    
    def verify_password(self, password: str) -> bool:
        """Verify if provided password matches"""
        return self._password_hash == self._hash_password(password)
    
    def change_password(self, old_password: str, new_password: str) -> bool:
        """Change password if old password is correct"""
        if not self.verify_password(old_password):
            return False
        self._password_hash = self._hash_password(new_password)
        return True
    
    def add_fine(self, amount: float) -> None:
        """Add to total fines owed"""
        pass  # Fine is calculated from borrowed items
    
    def pay_fine(self, amount: float) -> bool:
        """Pay a fine"""
        current_fine = self.get_outstanding_fine()
        if amount <= 0:
            return False
        if amount > current_fine:
            return False
        self.total_fine_paid += amount
        return True
    
    def get_outstanding_fine(self) -> float:
        """Get current outstanding fine amount"""
        total_calculated_fine = self.borrowed_items.calculate_total_fine()
        return max(0.0, total_calculated_fine - self.total_fine_paid)
    
    def has_outstanding_fine(self) -> bool:
        """Check if borrower has outstanding fines"""
        return self.get_outstanding_fine() > 0.0
    
    def can_borrow(self) -> bool:
        """Check if borrower can borrow (no outstanding fines and space available)"""
        return not self.has_outstanding_fine() and self.borrowed_items.can_borrow_more()
    
    def get_full_name(self) -> str:
        """Get borrower's full name"""
        return f"{self.first_name} {self.last_name}"
    
    def get_account_info(self) -> str:
        """Get borrower account information"""
        return (f"Borrower Account Information:\n"
                f"  Name: {self.get_full_name()}\n"
                f"  Username: {self.username}\n"
                f"  Account Number: {self.account_number}\n"
                f"  Account Created: {self.account_created_date.strftime('%Y-%m-%d')}\n"
                f"  Items Borrowed: {self.borrowed_items.get_item_count()}/{self.borrowed_items.MAX_ITEMS}\n"
                f"  Outstanding Fine: SGD ${self.get_outstanding_fine():.2f}")
    
    def __str__(self) -> str:
        return f"{self.get_full_name()} (Account: {self.account_number})"
    
    def __eq__(self, other):
        """Equality based on account number"""
        if not isinstance(other, Borrower):
            return False
        return self.account_number == other.account_number
