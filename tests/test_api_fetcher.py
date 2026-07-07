import pytest
from unittest.mock import patch, MagicMock
from src.api_fetcher import APIUserFetcher
from src.user_fetcher import User

class TestAPIUserFetcher:
    """Test APIUserFetcher class"""
    
    @pytest.fixture
    def fetcher(self):
        """Create a fetcher instance"""
        return APIUserFetcher()
    
    @patch('requests.get')
    def test_fetch_users(self, mock_get, fetcher):
        """Test fetching users"""
        mock_response = MagicMock()
        mock_response.json.return_value = [
            {'id': 1, 'name': 'John Doe', 'email': 'john@example.com', 'username': 'johndoe'},
            {'id': 2, 'name': 'Jane Smith', 'email': 'jane@example.com', 'username': 'janesmith'},
        ]
        mock_get.return_value = mock_response
        
        users = fetcher.fetch_users()
        
        assert len(users) == 2
        assert users[0].name == 'John Doe'
        assert users[1].name == 'Jane Smith'
    
    @patch('requests.get')
    def test_fetch_user_by_id(self, mock_get, fetcher):
        """Test fetching a single user by ID"""
        mock_response = MagicMock()
        mock_response.json.return_value = {'id': 1, 'name': 'John Doe', 'email': 'john@example.com'}
        mock_get.return_value = mock_response
        
        user = fetcher.fetch_user('1')
        
        assert user is not None
        assert user.id == 1
        assert user.name == 'John Doe'
    
    @patch('requests.get')
    def test_fetch_user_posts(self, mock_get, fetcher):
        """Test fetching user posts"""
        mock_response = MagicMock()
        mock_response.json.return_value = [
            {'id': 1, 'title': 'Post 1', 'body': 'Content 1'},
            {'id': 2, 'title': 'Post 2', 'body': 'Content 2'},
        ]
        mock_get.return_value = mock_response
        
        posts = fetcher.fetch_user_posts(1)
        
        assert len(posts) == 2
        assert posts[0]['title'] == 'Post 1'
    
    def test_parse_user(self):
        """Test parsing user data"""
        user_data = {
            'id': 1,
            'name': 'John Doe',
            'email': 'john@example.com',
            'username': 'johndoe',
            'phone': '1234567890',
            'website': 'example.com',
            'company': {'name': 'ACME'}
        }
        
        user = APIUserFetcher._parse_user(user_data)
        
        assert user.id == 1
        assert user.name == 'John Doe'
        assert user.email == 'john@example.com'
        assert user.username == 'johndoe'
