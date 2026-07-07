import requests
from typing import List, Optional, Dict
from src.user_fetcher import User, UserFetcher
from config.config import Config
from src.logger import setup_logger

logger = setup_logger(__name__)

class GitHubUserFetcher(UserFetcher):
    """Fetch users from GitHub API"""
    
    def __init__(self, token: Optional[str] = None):
        super().__init__()
        self.token = token or Config.GITHUB_TOKEN
        self.base_url = Config.GITHUB_API_URL
        self.timeout = Config.REQUEST_TIMEOUT
        self.headers = self._get_headers()
    
    def _get_headers(self) -> Dict:
        """Get request headers with authentication"""
        headers = {'Accept': 'application/vnd.github.v3+json'}
        if self.token:
            headers['Authorization'] = f'token {self.token}'
        return headers
    
    def fetch_users(self) -> List[User]:
        """Fetch users from GitHub (limited by API)"""
        self.logger.warning('GitHub API does not support fetching all users. Use fetch_user instead.')
        return []
    
    def fetch_user(self, username: str) -> Optional[User]:
        """Fetch a single GitHub user by username"""
        try:
            self.logger.info(f'Fetching GitHub user: {username}')
            response = requests.get(
                f'{self.base_url}/users/{username}',
                headers=self.headers,
                timeout=self.timeout
            )
            response.raise_for_status()
            
            user_data = response.json()
            user = self._parse_user(user_data)
            
            if user:
                self.logger.info(f'Successfully fetched GitHub user: {username}')
            
            return user
            
        except requests.exceptions.RequestException as e:
            self.logger.error(f'Error fetching GitHub user {username}: {e}')
            return None
    
    def fetch_user_repos(self, username: str) -> List[Dict]:
        """Fetch repositories for a GitHub user"""
        try:
            self.logger.info(f'Fetching repositories for user: {username}')
            response = requests.get(
                f'{self.base_url}/users/{username}/repos',
                headers=self.headers,
                timeout=self.timeout,
                params={'per_page': 100}
            )
            response.raise_for_status()
            
            repos = response.json()
            self.logger.info(f'Fetched {len(repos)} repositories for user {username}')
            return repos
            
        except requests.exceptions.RequestException as e:
            self.logger.error(f'Error fetching repositories for {username}: {e}')
            return []
    
    def fetch_user_followers(self, username: str) -> List[Dict]:
        """Fetch followers for a GitHub user"""
        try:
            self.logger.info(f'Fetching followers for user: {username}')
            response = requests.get(
                f'{self.base_url}/users/{username}/followers',
                headers=self.headers,
                timeout=self.timeout,
                params={'per_page': 100}
            )
            response.raise_for_status()
            
            followers = response.json()
            self.logger.info(f'Fetched {len(followers)} followers for user {username}')
            return followers
            
        except requests.exceptions.RequestException as e:
            self.logger.error(f'Error fetching followers for {username}: {e}')
            return []
    
    @staticmethod
    def _parse_user(user_data: Dict) -> Optional[User]:
        """Parse user from GitHub API response"""
        try:
            return User(
                id=user_data.get('id'),
                name=user_data.get('name', ''),
                email=user_data.get('email', ''),
                username=user_data.get('login'),
                phone=None,
                website=user_data.get('blog'),
                company=user_data.get('company')
            )
        except Exception as e:
            logger.error(f'Error parsing GitHub user: {e}')
            return None
