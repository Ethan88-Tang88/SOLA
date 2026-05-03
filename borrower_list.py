"""
Borrower List - Doubly Linked List for SOLA
Stores and manages borrowers
"""

from typing import List, Optional
from borrower import Borrower


class BorrowerNode:
    """Node in the doubly linked list"""
    
    def __init__(self, borrower: Borrower):
        self.borrower = borrower
        self.prev = None
        self.next = None


class BorrowerList:
    """Doubly linked list for storing borrowers"""
    
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0
    
    def add_borrower(self, borrower: Borrower) -> bool:
        """Add a new borrower to the list"""
        # Check if borrower already exists
        if self.find_by_username(borrower.username):
            return False
        
        new_node = BorrowerNode(borrower)
        
        if self.head is None:
            self.head = self.tail = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node
        
        self.size += 1
        return True
    
    def remove_borrower(self, account_number: str) -> bool:
        """Remove a borrower by account number"""
        node = self._find_node_by_account(account_number)
        if node is None:
            return False
        
        if node.prev:
            node.prev.next = node.next
        else:
            self.head = node.next
        
        if node.next:
            node.next.prev = node.prev
        else:
            self.tail = node.prev
        
        self.size -= 1
        return True
    
    def find_by_account_number(self, account_number: str) -> Optional[Borrower]:
        """Find borrower by account number"""
        node = self._find_node_by_account(account_number)
        return node.borrower if node else None
    
    def find_by_username(self, username: str) -> Optional[Borrower]:
        """Find borrower by username"""
        current = self.head
        while current:
            if current.borrower.username == username:
                return current.borrower
            current = current.next
        return None
    
    def find_by_name(self, first_name: str, last_name: str) -> List[Borrower]:
        """Find borrowers by name"""
        results = []
        current = self.head
        while current:
            if (current.borrower.first_name.lower() == first_name.lower() and
                current.borrower.last_name.lower() == last_name.lower()):
                results.append(current.borrower)
            current = current.next
        return results
    
    def _find_node_by_account(self, account_number: str) -> Optional[BorrowerNode]:
        """Find node by account number"""
        current = self.head
        while current:
            if current.borrower.account_number == account_number:
                return current
            current = current.next
        return None
    
    def get_all_borrowers(self) -> List[Borrower]:
        """Get all borrowers in the list"""
        results = []
        current = self.head
        while current:
            results.append(current.borrower)
            current = current.next
        return results
    
    def get_borrowers_with_outstanding_fines(self) -> List[Borrower]:
        """Get all borrowers with unpaid fines"""
        results = []
        current = self.head
        while current:
            if current.borrower.has_outstanding_fine():
                results.append(current.borrower)
            current = current.next
        return results
    
    def get_borrowers_paginated(self, page: int = 1, page_size: int = 10) -> tuple:
        """Get borrowers in paginated format"""
        if page < 1 or page_size < 1:
            return [], 0
        
        all_borrowers = self.get_all_borrowers()
        total_pages = (len(all_borrowers) + page_size - 1) // page_size
        
        if page > total_pages and total_pages > 0:
            page = total_pages
        
        start_idx = (page - 1) * page_size
        end_idx = start_idx + page_size
        
        paginated = all_borrowers[start_idx:end_idx]
        return paginated, total_pages
    
    def update_borrower(self, updated_borrower: Borrower) -> bool:
        """Update borrower information"""
        node = self._find_node_by_account(updated_borrower.account_number)
        if node is None:
            return False
        
        node.borrower = updated_borrower
        return True
    
    def __len__(self) -> int:
        return self.size
    
    def __str__(self) -> str:
        result = f"Borrower List (Total: {self.size}):\n"
        current = self.head
        count = 1
        while current:
            result += f"{count}. {current.borrower}\n"
            current = current.next
            count += 1
        return result if self.size > 0 else "Borrower List is empty"
