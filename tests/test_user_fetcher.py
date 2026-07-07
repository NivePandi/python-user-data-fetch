import pytest
from src.user_fetcher import User, UserFetcher

class TestUser:
    """Test User class"""
    
    def test_user_creation(self):
        """Test creating a user"""
        user = User(
            id=1,
            name='John Doe',
            email='john@example.com',
            username='johndoe'
        )
        
        assert user.id == 1
        assert user.name == 'John Doe'
        assert user.email == 'john@example.com'
        assert user.username == 'johndoe'
    
    def test_user_to_dict(self):
        """Test converting user to dictionary"""
        user = User(
            id=1,
            name='John Doe',
            email='john@example.com',
            username='johndoe',
            phone='1234567890'
        )
        
        user_dict = user.to_dict()
        
        assert user_dict['id'] == 1
        assert user_dict['name'] == 'John Doe'
        assert user_dict['email'] == 'john@example.com'
        assert user_dict['username'] == 'johndoe'
        assert user_dict['phone'] == '1234567890'
    
    def test_user_str_representation(self):
        """Test user string representation"""
        user = User(
            id=1,
            name='John Doe',
            email='john@example.com'
        )
        
        str_repr = str(user)
        assert 'John Doe' in str_repr
        assert 'john@example.com' in str_repr
