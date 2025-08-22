import pytest
import requests
from .conftest import print_sample_data

class TestUsersEndpoints:
    """Test users-related API endpoints"""
    
    def test_get_users_list(self, api_config, auth_headers):
        """Test getting list of users"""
        url = f"{api_config['base_url']}/api/v4/users"
        params = {
            "per": 10,  # Limit to 10 results for testing
            "page": 1
        }
        
        response = requests.get(url, headers=auth_headers, params=params)
        
        assert response.status_code == 200, f"Expected 200, got {response.status_code}: {response.text}"
        
        data = response.json()
        assert isinstance(data, (list, dict)), "Response should be a list or dict"
        
        # Print sample data
        print_sample_data(data)
    
    def test_get_users_with_pagination(self, api_config, auth_headers):
        """Test users endpoint with pagination"""
        url = f"{api_config['base_url']}/api/v4/users"
        params = {
            "per": 5,  # Small page size for testing
            "page": 1
        }
        
        response = requests.get(url, headers=auth_headers, params=params)
        
        assert response.status_code == 200, f"Expected 200, got {response.status_code}: {response.text}"
        
        data = response.json()
        if isinstance(data, list):
            assert len(data) <= 5, f"Expected max 5 items, got {len(data)}"
        
        print_sample_data(data)
    
    def test_get_users_with_trainer_filter(self, api_config, auth_headers):
        """Test users endpoint with trainer filter"""
        url = f"{api_config['base_url']}/api/v4/users"
        params = {
            "trainer_id": 1,  # Assuming trainer ID 1 exists
            "per": 5
        }
        
        response = requests.get(url, headers=auth_headers, params=params)
        
        assert response.status_code == 200, f"Expected 200, got {response.status_code}: {response.text}"
        
        data = response.json()
        print_sample_data(data)
    
    def test_get_users_with_date_range(self, api_config, auth_headers):
        """Test users endpoint with date range filter"""
        import time
        # Get users created in the last year
        one_year_ago = int(time.time()) - (365 * 24 * 60 * 60)
        
        url = f"{api_config['base_url']}/api/v4/users"
        params = {
            "started_at": one_year_ago,
            "per": 5
        }
        
        response = requests.get(url, headers=auth_headers, params=params)
        
        assert response.status_code == 200, f"Expected 200, got {response.status_code}: {response.text}"
        
        data = response.json()
        print_sample_data(data)
    
    def test_get_user_by_id(self, api_config, auth_headers):
        """Test getting a specific user by ID"""
        # First get a list to find a user ID
        list_url = f"{api_config['base_url']}/api/v4/users"
        list_params = {"per": 1}
        
        list_response = requests.get(list_url, headers=auth_headers, params=list_params)
        assert list_response.status_code == 200
        
        users = list_response.json()
        if isinstance(users, list) and len(users) > 0:
            user_id = users[0].get("id")
            if user_id:
                # Now get the specific user
                detail_url = f"{api_config['base_url']}/api/v4/users/{user_id}"
                detail_response = requests.get(detail_url, headers=auth_headers)
                
                assert detail_response.status_code == 200, f"Expected 200, got {detail_response.status_code}: {detail_response.text}"
                
                user_data = detail_response.json()
                assert isinstance(user_data, dict), "User detail should be a dict"
                
                # Check for expected fields based on OpenAPI spec
                expected_fields = ["id", "first_name", "last_name", "email"]
                for field in expected_fields:
                    if field in user_data:  # Some fields might be optional
                        assert user_data[field] is not None, f"Field '{field}' should not be None"
                
                print_sample_data(user_data)
            else:
                pytest.skip("No user ID found in list response")
        else:
            pytest.skip("No users found in list response")
    
    def test_get_user_workout_exercises(self, api_config, auth_headers):
        """Test getting workout exercises for a specific user"""
        # First get a list to find a user ID
        list_url = f"{api_config['base_url']}/api/v4/users"
        list_params = {"per": 1}
        
        list_response = requests.get(list_url, headers=auth_headers, params=list_params)
        assert list_response.status_code == 200
        
        users = list_response.json()
        if isinstance(users, list) and len(users) > 0:
            user_id = users[0].get("id")
            if user_id:
                # Now get the user's workout exercises
                workout_exercises_url = f"{api_config['base_url']}/api/v4/users/{user_id}/workout_exercises"
                workout_exercises_response = requests.get(workout_exercises_url, headers=auth_headers)
                
                assert workout_exercises_response.status_code == 200, f"Expected 200, got {workout_exercises_response.status_code}: {workout_exercises_response.text}"
                
                workout_exercises_data = workout_exercises_response.json()
                print_sample_data(workout_exercises_data)
            else:
                pytest.skip("No user ID found in list response")
        else:
            pytest.skip("No users found in list response")
    
    def test_get_users_with_pluck_columns(self, api_config, auth_headers):
        """Test users endpoint with pluck_columns parameter"""
        url = f"{api_config['base_url']}/api/v4/users"
        params = {
            "pluck_columns": "id,first_name,last_name,email",
            "per": 5
        }
        
        response = requests.get(url, headers=auth_headers, params=params)
        
        assert response.status_code == 200, f"Expected 200, got {response.status_code}: {response.text}"
        
        data = response.json()
        print_sample_data(data)
