"""
Borrowed Items tracking for SOLA
Manages borrowed items for each borrower with due dates and fines
"""

from typing import List, Optional
from datetime import datetime, timedelta
from library_item import LibraryItem


class BorrowedItem:
    """Represents a single borrowed item with borrowing details"""
    
    LOAN_DURATION_DAYS = 14  # Standard loan duration
    FINE_PER_DAY_SGD = 1.0   # Fine in SGD per day
    
    def __init__(self, item: LibraryItem, date_borrowed: datetime = None):
        self.item = item
        self.date_borrowed = date_borrowed or datetime.now()
        self.due_date = self.date_borrowed + timedelta(days=self.LOAN_DURATION_DAYS)
        self.date_returned = None
        self.fine_paid = 0.0
    
    def get_due_date(self) -> datetime:
        """Return the due date of the borrowed item"""
        return self.due_date
    
    def calculate_fine(self) -> float:
        """Calculate fine if item is overdue"""
        if self.date_returned:
            return 0.0  # No fine if already returned
        
        today = datetime.now()
        if today > self.due_date:
            days_overdue = (today - self.due_date).days
            return days_overdue * self.FINE_PER_DAY_SGD
        return 0.0
    
    def return_item(self) -> float:
        """Mark item as returned and return the fine amount"""
        self.date_returned = datetime.now()
        return self.calculate_fine()
    
    def is_overdue(self) -> bool:
        """Check if item is overdue"""
        if self.date_returned:
            return False
        return datetime.now() > self.due_date
    
    def __str__(self) -> str:
        status = "Returned" if self.date_returned else "Borrowed"
        return (f"{self.item.title} - {status}\n"
                f"  Borrowed: {self.date_borrowed.strftime('%Y-%m-%d')}\n"
                f"  Due: {self.due_date.strftime('%Y-%m-%d')}\n"
                f"  Fine: SGD ${self.calculate_fine():.2f}")


class BorrowedItems:
    """Collection of borrowed items for a borrower (max 8 items)"""
    
    MAX_ITEMS = 8
    
    def __init__(self, account_number: str):
        self.account_number = account_number
        self.items: List[BorrowedItem] = []
    
    def add_borrowed_item(self, borrowed_item: BorrowedItem) -> bool:
        """Add a borrowed item to the collection"""
        if len(self.items) >= self.MAX_ITEMS:
            return False
        self.items.append(borrowed_item)
        return True
    
    def remove_borrowed_item(self, item_id: str) -> Optional[BorrowedItem]:
        """Remove and return a borrowed item by item ID"""
        for i, borrowed_item in enumerate(self.items):
            if borrowed_item.item.item_id == item_id:
                return self.items.pop(i)
        return None
    
    def get_all_borrowed_items(self) -> List[BorrowedItem]:
        """Get all currently borrowed items (not returned)"""
        return [item for item in self.items if not item.date_returned]
    
    def get_borrowed_item_by_title(self, title: str) -> Optional[BorrowedItem]:
        """Find a borrowed item by title"""
        for item in self.items:
            if item.item.title.lower() == title.lower() and not item.date_returned:
                return item
        return None
    
    def calculate_total_fine(self) -> float:
        """Calculate total fine for all overdue items"""
        total_fine = 0.0
        for item in self.items:
            total_fine += item.calculate_fine()
        return total_fine
    
    def get_overdue_items(self) -> List[BorrowedItem]:
        """Get all overdue items"""
        return [item for item in self.items if item.is_overdue()]
    
    def get_item_count(self) -> int:
        """Get number of currently borrowed items (not returned)"""
        return len(self.get_all_borrowed_items())
    
    def can_borrow_more(self) -> bool:
        """Check if borrower can borrow more items"""
        return self.get_item_count() < self.MAX_ITEMS
    
    def __str__(self) -> str:
        result = f"Borrowed Items for Account {self.account_number}:\n"
        borrowed = self.get_all_borrowed_items()
        if not borrowed:
            result += "  No items currently borrowed"
        else:
            for item in borrowed:
                result += f"  - {item}\n"
        return result
