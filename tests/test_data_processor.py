import pytest
from src.user_fetcher import User
from src.data_processor import DataProcessor

class TestDataProcessor:
    """Test DataProcessor class"""
    
    @pytest.fixture
    def sample_users(self):
        """Create sample users for testing"""
        return [
            User(id=1, name='John Doe', email='john@example.com', username='johndoe', company='ACME'),
            User(id=2, name='Jane Smith', email='jane@example.com', username='janesmith', company='TechCorp'),
            User(id=3, name='Bob Johnson', email='bob@example.com', username='bjohnson', company='ACME'),
        ]
    
    def test_validate_users_valid(self, sample_users):
        """Test validating valid users"""
        processor = DataProcessor()
        valid_users, errors = processor.validate_users(sample_users)
        
        assert len(valid_users) == 3
        assert len(errors) == 0
    
    def test_validate_users_invalid_name(self):
        """Test validating users with invalid names"""
        users = [
            User(id=1, name='', email='john@example.com'),  # Invalid name
        ]
        
        processor = DataProcessor()
        valid_users, errors = processor.validate_users(users)
        
        assert len(valid_users) == 0
        assert len(errors) == 1
    
    def test_validate_users_invalid_email(self):
        """Test validating users with invalid emails"""
        users = [
            User(id=1, name='John', email=''),  # Invalid email
        ]
        
        processor = DataProcessor()
        valid_users, errors = processor.validate_users(users)
        
        assert len(valid_users) == 0
        assert len(errors) == 1
    
    def test_filter_users_by_company(self, sample_users):
        """Test filtering users by company"""
        processor = DataProcessor()
        filtered = processor.filter_users(sample_users, company='ACME')
        
        assert len(filtered) == 2
        assert all(user.company == 'ACME' for user in filtered)
    
    def test_filter_users_by_name(self, sample_users):
        """Test filtering users by name"""
        processor = DataProcessor()
        filtered = processor.filter_users(sample_users, name='John')
        
        assert len(filtered) == 2
    
    def test_sort_users_by_name(self, sample_users):
        """Test sorting users by name"""
        processor = DataProcessor()
        sorted_users = processor.sort_users(sample_users, key='name')
        
        assert sorted_users[0].name == 'Bob Johnson'
        assert sorted_users[1].name == 'Jane Smith'
        assert sorted_users[2].name == 'John Doe'
    
    def test_sort_users_by_id_reverse(self, sample_users):
        """Test sorting users by ID in reverse"""
        processor = DataProcessor()
        sorted_users = processor.sort_users(sample_users, key='id', reverse=True)
        
        assert sorted_users[0].id == 3
        assert sorted_users[1].id == 2
        assert sorted_users[2].id == 1
