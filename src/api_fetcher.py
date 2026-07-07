import requests
from typing import List, Optional, Dict
from src.user_fetcher import User, UserFetcher
from config.config import Config
from src.logger import setup_logger

logger = setup_logger(__name__)

class APIUserFetcher(UserFetcher):
    """Fetch users from JSONPlaceholder API"""
    
    def __init__(self, base_url: str = Config.JSONPLACEHOLDER_API_URL):
        super().__init__()
        self.base_url = base_url
        self.timeout = Config.REQUEST_TIMEOUT
    
    def fetch_users(self) -> List[User]:
        """Fetch all users from API"""
        try:
            self.logger.info(f'Fetching users from {self.base_url}')
            response = requests.get(
                f'{self.base_url}/users',
                timeout=self.timeout
            )
            response.raise_for_status()
            
            users_data = response.json()
            self.users = self._parse_users(users_data)
            
            self.logger.info(f'Successfully fetched {len(self.users)} users')
            return self.users
            
        except requests.exceptions.RequestException as e:
            self.logger.error(f'Error fetching users: {e}')
            return []
    
    def fetch_user(self, identifier: str) -> Optional[User]:
        """Fetch a single user by ID or username"""
        try:
            # Try as ID first
            if identifier.isdigit():
                self.logger.info(f'Fetching user by ID: {identifier}')
                response = requests.get(
                    f'{self.base_url}/users/{identifier}',
                    timeout=self.timeout
                )
                response.raise_for_status()
                user_data = response.json()
                return self._parse_user(user_data)
            
            # Try as username
            self.logger.info(f'Fetching user by username: {identifier}')
            response = requests.get(
                f'{self.base_url}/users',
                params={'username': identifier},
                timeout=self.timeout
            )
            response.raise_for_status()
            users_data = response.json()
            
            if users_data:
                return self._parse_user(users_data[0])
            
            self.logger.warning(f'User not found: {identifier}')
            return None
            
        except requests.exceptions.RequestException as e:
            self.logger.error(f'Error fetching user {identifier}: {e}')
            return None
    
    def fetch_user_posts(self, user_id: int) -> List[Dict]:
        """Fetch posts for a specific user"""
        try:
            self.logger.info(f'Fetching posts for user {user_id}')
            response = requests.get(
                f'{self.base_url}/posts',
                params={'userId': user_id},
                timeout=self.timeout
            )
            response.raise_for_status()
            posts = response.json()
            self.logger.info(f'Fetched {len(posts)} posts for user {user_id}')
            return posts
            
        except requests.exceptions.RequestException as e:
            self.logger.error(f'Error fetching posts for user {user_id}: {e}')
            return []
    
    @staticmethod
    def _parse_users(users_data: List[Dict]) -> List[User]:
        """Parse users from API response"""
        users = []
        for user_data in users_data:
            user = APIUserFetcher._parse_user(user_data)
            if user:
                users.append(user)
        return users
    
    @staticmethod
    def _parse_user(user_data: Dict) -> Optional[User]:
        """Parse single user from API response"""
        try:
            return User(
                id=user_data.get('id'),
                name=user_data.get('name'),
                email=user_data.get('email'),
                username=user_data.get('username'),
                phone=user_data.get('phone'),
                website=user_data.get('website'),
                company=user_data.get('company', {}).get('name') if isinstance(user_data.get('company'), dict) else user_data.get('company')
            )
        except Exception as e:
            logger.error(f'Error parsing user: {e}')
            return None
