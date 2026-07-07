from abc import ABC, abstractmethod
from typing import List, Dict, Optional
from dataclasses import dataclass
from src.logger import setup_logger

logger = setup_logger(__name__)

@dataclass
class User:
    """User data class"""
    id: int
    name: str
    email: str
    username: Optional[str] = None
    phone: Optional[str] = None
    website: Optional[str] = None
    company: Optional[str] = None
    
    def to_dict(self) -> Dict:
        """Convert user to dictionary"""
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'username': self.username,
            'phone': self.phone,
            'website': self.website,
            'company': self.company,
        }
    
    def __str__(self) -> str:
        return f"User(id={self.id}, name={self.name}, email={self.email})"


class UserFetcher(ABC):
    """Abstract base class for user fetching"""
    
    def __init__(self):
        self.logger = logger
        self.users: List[User] = []
    
    @abstractmethod
    def fetch_users(self) -> List[User]:
        """Fetch users from source"""
        pass
    
    @abstractmethod
    def fetch_user(self, identifier: str) -> Optional[User]:
        """Fetch a single user by identifier"""
        pass
    
    def get_users(self) -> List[User]:
        """Get cached users"""
        return self.users
    
    def clear_cache(self):
        """Clear user cache"""
        self.users = []
        self.logger.info('User cache cleared')
