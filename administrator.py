"""
Administrator class for SOLA
Manages admin users for the library system
"""

import hashlib
from datetime import datetime


class Administrator:
    """Represents an administrator user in the library system"""
    
    def __init__(self, first_name: str, last_name: str, username: str, password: str):
        self.first_name = first_name
        self.last_name = last_name
        self.username = username
        self._password_hash = self._hash_password(password)
        self.account_created_date = datetime.now()
        self.last_login = None
    
    @staticmethod
    def _hash_password(password: str) -> str:
        """Hash password for security"""
        return hashlib.sha256(password.encode()).hexdigest()
    
    def verify_password(self, password: str) -> bool:
        """Verify if provided password matches"""
        return self._password_hash == self._hash_password(password)
    
    def change_password(self, old_password: str, new_password: str) -> bool:
        """Change password if old password is correct"""
        if not self.verify_password(old_password):
            return False
        self._password_hash = self._hash_password(new_password)
        return True
    
    def login(self) -> None:
        """Record login time"""
        self.last_login = datetime.now()
    
    def get_full_name(self) -> str:
        """Get administrator's full name"""
        return f"{self.first_name} {self.last_name}"
    
    def get_admin_info(self) -> str:
        """Get administrator information"""
        last_login_str = self.last_login.strftime('%Y-%m-%d %H:%M:%S') if self.last_login else "Never"
        return (f"Administrator Information:\n"
                f"  Name: {self.get_full_name()}\n"
                f"  Username: {self.username}\n"
                f"  Account Created: {self.account_created_date.strftime('%Y-%m-%d')}\n"
                f"  Last Login: {last_login_str}")
    
    def __str__(self) -> str:
        return f"Admin: {self.get_full_name()} ({self.username})"
    
    def __eq__(self, other):
        """Equality based on username"""
        if not isinstance(other, Administrator):
            return False
        return self.username == other.username
