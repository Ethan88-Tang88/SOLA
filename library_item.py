"""
Library Item Classes for SOLA (SG Online Library App)
Includes: Book, Periodical, AudioBook base class and subclasses
"""

from abc import ABC, abstractmethod
from typing import List
from datetime import datetime


class LibraryItem(ABC):
    """Abstract base class for all library items"""
    
    def __init__(self, title: str, category: str, language: str, 
                 authors: List[str], year_published: int):
        self.title = title
        self.category = category
        self.language = language
        self.authors = authors
        self.year_published = year_published
        self.item_id = None  # Will be assigned by library system
        self.is_available = True
        self.date_added = datetime.now()
    
    @abstractmethod
    def get_details(self) -> str:
        """Return detailed information about the item"""
        pass
    
    def __str__(self) -> str:
        return f"{self.title} by {', '.join(self.authors)} ({self.year_published})"
    
    def __lt__(self, other):
        """Less than comparison based on title for BST"""
        return self.title.lower() < other.title.lower()
    
    def __eq__(self, other):
        """Equality comparison based on title"""
        return self.title.lower() == other.title.lower()
    
    def __gt__(self, other):
        """Greater than comparison based on title for BST"""
        return self.title.lower() > other.title.lower()


class Book(LibraryItem):
    """Book class inheriting from LibraryItem"""
    
    def __init__(self, title: str, category: str, language: str, 
                 authors: List[str], year_published: int, isbn: str):
        super().__init__(title, category, language, authors, year_published)
        self.isbn = isbn
        self.item_type = "Book"
    
    def get_details(self) -> str:
        return (f"Book Details:\n"
                f"  Title: {self.title}\n"
                f"  Authors: {', '.join(self.authors)}\n"
                f"  ISBN: {self.isbn}\n"
                f"  Category: {self.category}\n"
                f"  Language: {self.language}\n"
                f"  Year Published: {self.year_published}\n"
                f"  Available: {self.is_available}")


class Periodical(LibraryItem):
    """Periodical class inheriting from LibraryItem"""
    
    def __init__(self, title: str, category: str, language: str, 
                 authors: List[str], year_published: int):
        super().__init__(title, category, language, authors, year_published)
        self.item_type = "Periodical"
    
    def get_details(self) -> str:
        return (f"Periodical Details:\n"
                f"  Title: {self.title}\n"
                f"  Authors: {', '.join(self.authors)}\n"
                f"  Category: {self.category}\n"
                f"  Language: {self.language}\n"
                f"  Year Published: {self.year_published}\n"
                f"  Available: {self.is_available}")


class AudioBook(LibraryItem):
    """AudioBook class inheriting from LibraryItem"""
    
    def __init__(self, title: str, category: str, language: str, 
                 authors: List[str], year_published: int, isbn: str, 
                 audio_format: str):
        super().__init__(title, category, language, authors, year_published)
        self.isbn = isbn
        self.audio_format = audio_format  # e.g., "mp3", "au", "m4b"
        self.item_type = "AudioBook"
    
    def get_details(self) -> str:
        return (f"AudioBook Details:\n"
                f"  Title: {self.title}\n"
                f"  Authors: {', '.join(self.authors)}\n"
                f"  ISBN: {self.isbn}\n"
                f"  Audio Format: {self.audio_format}\n"
                f"  Category: {self.category}\n"
                f"  Language: {self.language}\n"
                f"  Year Published: {self.year_published}\n"
                f"  Available: {self.is_available}")
