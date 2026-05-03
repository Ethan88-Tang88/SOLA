"""
Library Tree - Binary Search Tree for SOLA
Stores and searches library items efficiently
"""

from typing import List, Optional
from library_item import LibraryItem


class TreeNode:
    """Node in the Binary Search Tree"""
    
    def __init__(self, item: LibraryItem):
        self.item = item
        self.left = None
        self.right = None
    
    def __lt__(self, other):
        return self.item < other.item
    
    def __eq__(self, other):
        return self.item == other.item
    
    def __gt__(self, other):
        return self.item > other.item


class LibraryTree:
    """Binary Search Tree for storing library items"""
    
    def __init__(self):
        self.root = None
        self.size = 0
    
    def insert(self, item: LibraryItem) -> bool:
        """Insert an item into the tree"""
        if self.root is None:
            self.root = TreeNode(item)
            self.size += 1
            return True
        return self._insert_recursive(self.root, item)
    
    def _insert_recursive(self, node: TreeNode, item: LibraryItem) -> bool:
        """Recursively insert item into tree"""
        if item < node.item:
            if node.left is None:
                node.left = TreeNode(item)
                self.size += 1
                return True
            return self._insert_recursive(node.left, item)
        elif item > node.item:
            if node.right is None:
                node.right = TreeNode(item)
                self.size += 1
                return True
            return self._insert_recursive(node.right, item)
        return False  # Duplicate
    
    def search_by_title(self, title: str) -> Optional[LibraryItem]:
        """Search for item by exact title"""
        return self._search_by_title_recursive(self.root, title)
    
    def _search_by_title_recursive(self, node: TreeNode, title: str) -> Optional[LibraryItem]:
        """Recursively search by title"""
        if node is None:
            return None
        
        node_title = node.item.title.lower()
        search_title = title.lower()
        
        if node_title == search_title:
            return node.item
        elif search_title < node_title:
            return self._search_by_title_recursive(node.left, title)
        else:
            return self._search_by_title_recursive(node.right, title)
    
    def search_by_author(self, author: str) -> List[LibraryItem]:
        """Search for all items by a specific author"""
        results = []
        self._search_by_author_recursive(self.root, author.lower(), results)
        return results
    
    def _search_by_author_recursive(self, node: TreeNode, author: str, results: List[LibraryItem]) -> None:
        """Recursively search by author"""
        if node is None:
            return
        
        # Check if author is in current node's authors
        if any(author in a.lower() for a in node.item.authors):
            results.append(node.item)
        
        self._search_by_author_recursive(node.left, author, results)
        self._search_by_author_recursive(node.right, author, results)
    
    def search_by_category(self, category: str) -> List[LibraryItem]:
        """Search for all items in a category"""
        results = []
        self._search_by_category_recursive(self.root, category.lower(), results)
        return results
    
    def _search_by_category_recursive(self, node: TreeNode, category: str, results: List[LibraryItem]) -> None:
        """Recursively search by category"""
        if node is None:
            return
        
        if category in node.item.category.lower():
            results.append(node.item)
        
        self._search_by_category_recursive(node.left, category, results)
        self._search_by_category_recursive(node.right, category, results)
    
    def search_by_language(self, language: str) -> List[LibraryItem]:
        """Search for all items in a language"""
        results = []
        self._search_by_language_recursive(self.root, language.lower(), results)
        return results
    
    def _search_by_language_recursive(self, node: TreeNode, language: str, results: List[LibraryItem]) -> None:
        """Recursively search by language"""
        if node is None:
            return
        
        if language in node.item.language.lower():
            results.append(node.item)
        
        self._search_by_language_recursive(node.left, language, results)
        self._search_by_language_recursive(node.right, language, results)
    
    def search_by_year(self, year: int) -> List[LibraryItem]:
        """Search for all items published in a specific year"""
        results = []
        self._search_by_year_recursive(self.root, year, results)
        return results
    
    def _search_by_year_recursive(self, node: TreeNode, year: int, results: List[LibraryItem]) -> None:
        """Recursively search by year"""
        if node is None:
            return
        
        if node.item.year_published == year:
            results.append(node.item)
        
        self._search_by_year_recursive(node.left, year, results)
        self._search_by_year_recursive(node.right, year, results)
    
    def get_all_items(self) -> List[LibraryItem]:
        """Get all items in sorted order (in-order traversal)"""
        results = []
        self._inorder_traversal(self.root, results)
        return results
    
    def _inorder_traversal(self, node: TreeNode, results: List[LibraryItem]) -> None:
        """In-order traversal to get sorted items"""
        if node is None:
            return
        
        self._inorder_traversal(node.left, results)
        results.append(node.item)
        self._inorder_traversal(node.right, results)
    
    def remove(self, title: str) -> bool:
        """Remove an item by title"""
        initial_size = self.size
        self.root = self._remove_recursive(self.root, title)
        return self.size < initial_size
    
    def _remove_recursive(self, node: TreeNode, title: str) -> Optional[TreeNode]:
        """Recursively remove item from tree"""
        if node is None:
            return None
        
        title_lower = title.lower()
        node_title_lower = node.item.title.lower()
        
        if title_lower < node_title_lower:
            node.left = self._remove_recursive(node.left, title)
        elif title_lower > node_title_lower:
            node.right = self._remove_recursive(node.right, title)
        else:
            # Node to remove found
            self.size -= 1
            
            # Case 1: No children
            if node.left is None and node.right is None:
                return None
            
            # Case 2: One child
            if node.left is None:
                return node.right
            if node.right is None:
                return node.left
            
            # Case 3: Two children
            # Find minimum in right subtree (in-order successor)
            min_node = self._find_min(node.right)
            node.item = min_node.item
            node.right = self._remove_recursive(node.right, min_node.item.title)
        
        return node
    
    def _find_min(self, node: TreeNode) -> TreeNode:
        """Find node with minimum value"""
        while node.left is not None:
            node = node.left
        return node
    
    def __len__(self) -> int:
        return self.size
    
    def __str__(self) -> str:
        items = self.get_all_items()
        result = "Library Items (sorted by title):\n"
        for i, item in enumerate(items, 1):
            result += f"{i}. {item}\n"
        return result
