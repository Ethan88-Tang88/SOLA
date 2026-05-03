"""
Main Library System for SOLA (SG Online Library App)
Coordinates all library operations
"""

from typing import List, Optional, Tuple
from datetime import datetime
from library_item import Book, Periodical, AudioBook, LibraryItem
from library_tree import LibraryTree
from borrower_list import BorrowerList
from borrower import Borrower
from administrator import Administrator
from borrowed_items import BorrowedItem


class Library:
    """Main library system managing items, borrowers, and administrators"""
    
    def __init__(self, name: str):
        self.name = name
        self.library_tree = LibraryTree()
        self.borrower_list = BorrowerList()
        self.administrators: List[Administrator] = []
        self.item_id_counter = 1
        self.created_date = datetime.now()
    
    # ==================== Item Management ====================
    
    def add_item(self, item: LibraryItem) -> bool:
        """Add a new item to the library"""
        item.item_id = str(self.item_id_counter)
        self.item_id_counter += 1
        return self.library_tree.insert(item)
    
    def remove_item(self, title: str) -> bool:
        """Remove an item from the library by title"""
        return self.library_tree.remove(title)
    
    def search_by_title(self, title: str) -> Optional[LibraryItem]:
        """Search for an item by exact title"""
        return self.library_tree.search_by_title(title)
    
    def search_by_author(self, author: str) -> List[LibraryItem]:
        """Search for all items by an author"""
        return self.library_tree.search_by_author(author)
    
    def search_by_category(self, category: str) -> List[LibraryItem]:
        """Search for items by category"""
        return self.library_tree.search_by_category(category)
    
    def search_by_language(self, language: str) -> List[LibraryItem]:
        """Search for items by language"""
        return self.library_tree.search_by_language(language)
    
    def search_by_year(self, year: int) -> List[LibraryItem]:
        """Search for items by year published"""
        return self.library_tree.search_by_year(year)
    
    def get_all_items(self, page: int = 1, page_size: int = 10) -> Tuple[List[LibraryItem], int]:
        """Get all items in paginated format"""
        all_items = self.library_tree.get_all_items()
        total_pages = (len(all_items) + page_size - 1) // page_size
        
        if page > total_pages and total_pages > 0:
            page = total_pages
        
        start_idx = (page - 1) * page_size
        end_idx = start_idx + page_size
        
        return all_items[start_idx:end_idx], total_pages
    
    def get_item_details(self, title: str) -> Optional[str]:
        """Get detailed information about an item"""
        item = self.search_by_title(title)
        return item.get_details() if item else None
    
    # ==================== Borrower Management ====================
    
    def create_borrower_account(self, first_name: str, last_name: str, 
                               username: str, password: str) -> Optional[Borrower]:
        """Create a new borrower account"""
        if self.borrower_list.find_by_username(username):
            return None  # Username already exists
        
        borrower = Borrower(first_name, last_name, username, password)
        if self.borrower_list.add_borrower(borrower):
            return borrower
        return None
    
    def get_borrower(self, account_number: str) -> Optional[Borrower]:
        """Get borrower by account number"""
        return self.borrower_list.find_by_account_number(account_number)
    
    def borrow_item(self, borrower: Borrower, title: str) -> bool:
        """Borrow an item for a borrower"""
        # Check if borrower can borrow
        if not borrower.can_borrow():
            return False
        
        # Find the item
        item = self.search_by_title(title)
        if not item or not item.is_available:
            return False
        
        # Mark item as unavailable
        item.is_available = False
        
        # Add borrowed item
        borrowed_item = BorrowedItem(item)
        return borrower.borrowed_items.add_borrowed_item(borrowed_item)
    
    def return_item(self, borrower: Borrower, title: str) -> Tuple[bool, float]:
        """Return an item for a borrower
        Returns: (success, fine_amount)
        """
        borrowed_item = borrower.borrowed_items.get_borrowed_item_by_title(title)
        if not borrowed_item:
            return False, 0.0
        
        # Calculate and return fine
        fine = borrowed_item.return_item()
        
        # Mark item as available
        borrowed_item.item.is_available = True
        
        return True, fine
    
    def get_borrower_borrowed_items(self, account_number: str) -> List[str]:
        """Get list of items borrowed by a borrower"""
        borrower = self.get_borrower(account_number)
        if not borrower:
            return []
        
        items = borrower.borrowed_items.get_all_borrowed_items()
        return [f"{item.item.title} (Due: {item.due_date.strftime('%Y-%m-%d')})" for item in items]
    
    def get_all_borrowers(self) -> List[Borrower]:
        """Get all borrowers"""
        return self.borrower_list.get_all_borrowers()
    
    def get_borrowers_with_fines(self) -> List[Borrower]:
        """Get all borrowers with unpaid fines"""
        return self.borrower_list.get_borrowers_with_outstanding_fines()
    
    def get_borrowers_paginated(self, page: int = 1, page_size: int = 10) -> Tuple[List[Borrower], int]:
        """Get borrowers in paginated format"""
        return self.borrower_list.get_borrowers_paginated(page, page_size)
    
    def remove_borrower(self, account_number: str) -> bool:
        """Remove a borrower account"""
        return self.borrower_list.remove_borrower(account_number)
    
    # ==================== Fine Management ====================
    
    def pay_fine(self, borrower: Borrower, amount: float) -> bool:
        """Process fine payment for a borrower"""
        return borrower.pay_fine(amount)
    
    def get_outstanding_fine(self, borrower: Borrower) -> float:
        """Get outstanding fine for a borrower"""
        return borrower.get_outstanding_fine()
    
    # ==================== Administrator Management ====================
    
    def add_administrator(self, admin: Administrator) -> bool:
        """Add a new administrator"""
        # Check if admin already exists
        if any(a.username == admin.username for a in self.administrators):
            return False
        
        self.administrators.append(admin)
        return True
    
    def get_administrator(self, username: str) -> Optional[Administrator]:
        """Get administrator by username"""
        for admin in self.administrators:
            if admin.username == username:
                return admin
        return None
    
    def remove_administrator(self, username: str) -> bool:
        """Remove an administrator"""
        for i, admin in enumerate(self.administrators):
            if admin.username == username:
                self.administrators.pop(i)
                return True
        return False
    
    # ==================== Library Statistics ====================
    
    def get_library_info(self) -> str:
        """Get general library information"""
        return (f"Library: {self.name}\n"
                f"  Created: {self.created_date.strftime('%Y-%m-%d')}\n"
                f"  Total Items: {len(self.library_tree)}\n"
                f"  Total Borrowers: {len(self.borrower_list)}\n"
                f"  Total Administrators: {len(self.administrators)}")
    
    def get_statistics(self) -> dict:
        """Get library statistics"""
        all_items = self.library_tree.get_all_items()
        available_items = sum(1 for item in all_items if item.is_available)
        borrowed_items = len(all_items) - available_items
        borrowers_with_fines = len(self.get_borrowers_with_fines())
        
        return {
            'total_items': len(all_items),
            'available_items': available_items,
            'borrowed_items': borrowed_items,
            'total_borrowers': len(self.borrower_list),
            'borrowers_with_fines': borrowers_with_fines,
            'total_administrators': len(self.administrators)
        }
    
    def __str__(self) -> str:
        return self.get_library_info()
