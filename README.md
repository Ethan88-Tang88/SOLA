# SOLA - SG Online Library App

A comprehensive library management system designed for Singapore's library services. SOLA allows borrowers to manage their book loans and administrators to maintain the library's inventory.

## Features

### For Borrowers
- Borrow up to 8 items (books, periodicals, audiobooks)
- Return borrowed items
- Search for items by:
  - Title
  - Author
  - Category
  - Language
  - Year Published
- View item details
- Check due dates of borrowed items
- Pay fines for overdue items

### For Administrators
- Search for items with multiple filters
- Display items in paginated format
- View detailed item information
- Add new items to the library
- Remove items from the library
- Maintain borrower database
- Locate borrowers with unpaid fines
- View list of items borrowed by each borrower

## System Architecture

### Core Classes

#### Library Items (`library_item.py`)
- **LibraryItem** - Abstract base class for all library items
- **Book** - Physical books with ISBN
- **Periodical** - Magazines and journals
- **AudioBook** - Audio content in various formats (mp3, m4b, etc.)

#### Data Structures

**LibraryTree** (`library_tree.py`)
- Binary Search Tree for efficient item storage and retrieval
- Supports searches by title, author, category, language, and year
- In-order traversal for sorted item listing

**BorrowerList** (`borrower_list.py`)
- Doubly Linked List for borrower management
- Efficient insertion, deletion, and searching
- Pagination support for large borrower lists

**BorrowedItems** (`borrowed_items.py`)
- Tracks borrowed items per borrower (max 8 items)
- Manages loan duration (14 days default)
- Calculates overdue fines (SGD $1 per day)

#### User Management

**Borrower** (`borrower.py`)
- Account management with secure password hashing
- Tracks borrowed items and fines
- Can borrow if no outstanding fines and space available
- Fine payment processing

**Administrator** (`administrator.py`)
- Admin user management
- Password change functionality
- Login tracking

#### Main Library System (`library.py`)
- Coordinates all library operations
- Manages items, borrowers, and administrators
- Provides search and filtering capabilities
- Generates library statistics

## Usage Example

```python
from library import Library
from library_item import Book, AudioBook
from administrator import Administrator

# Create library
lib = Library("National Library Singapore")

# Add administrator
admin = Administrator("John", "Doe", "admin_john", "secure_password")
lib.add_administrator(admin)

# Add items
book = Book("The Great Gatsby", "Fiction", "English", ["F. Scott Fitzgerald"], 1925, "978-0-7432-7356-5")
lib.add_item(book)

audiobook = AudioBook("1984", "Science Fiction", "English", ["George Orwell"], 1949, "978-0-14-118881-9", "mp3")
lib.add_item(audiobook)

# Create borrower account
borrower = lib.create_borrower_account("Alice", "Johnson", "alice_j", "my_password")

# Borrow an item
lib.borrow_item(borrower, "The Great Gatsby")

# Get library statistics
stats = lib.get_statistics()
print(f"Available items: {stats['available_items']}")
print(f"Borrowed items: {stats['borrowed_items']}")
```

## Loan and Fine Details

- **Loan Duration**: 14 days
- **Fine Rate**: SGD $1.00 per day overdue
- **Max Items**: 8 items per borrower
- **Borrowing Rules**:
  - Borrowers cannot borrow if they have outstanding fines
  - Borrowers cannot exceed 8 items
  - Items must be available

## File Structure

```
SOLA/
├── library_item.py      # Item classes (Book, Periodical, AudioBook)
├── library_tree.py      # Binary Search Tree for items
├── borrower_list.py     # Doubly Linked List for borrowers
├── borrowed_items.py    # Tracking borrowed items
├── borrower.py          # Borrower class
├── administrator.py     # Administrator class
├── library.py           # Main library system
└── README.md           # This file
```

## Security Features

- Passwords are hashed using SHA-256
- Password verification for authentication
- Password change functionality with old password verification
- Secure borrower account management

## Future Enhancements

- GUI interface
- Database integration
- Email notifications for due dates
- Book recommendations system
- Integration with member card system
- Online reservation system

## Author

Developed for the Singapore Online Library App (SOLA)
