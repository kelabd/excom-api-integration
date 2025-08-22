import pytest
import requests
from .conftest import print_sample_data

class TestWorkoutsEndpoints:
    """Test workouts-related API endpoints"""
    
    def test_get_workouts_list(self, api_config, auth_headers):
        """Test getting list of workouts"""
        url = f"{api_config['base_url']}/api/v4/workouts"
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
    
    def test_get_workouts_with_pagination(self, api_config, auth_headers):
        """Test workouts endpoint with pagination"""
        url = f"{api_config['base_url']}/api/v4/workouts"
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
    
    def test_get_workout_by_id(self, api_config, auth_headers):
        """Test getting a specific workout by ID"""
        # First get a list to find a workout ID
        list_url = f"{api_config['base_url']}/api/v4/workouts"
        list_params = {"per": 1}
        
        list_response = requests.get(list_url, headers=auth_headers, params=list_params)
        assert list_response.status_code == 200
        
        workouts = list_response.json()
        if isinstance(workouts, list) and len(workouts) > 0:
            workout_id = workouts[0].get("id")
            if workout_id:
                # Now get the specific workout
                detail_url = f"{api_config['base_url']}/api/v4/workouts/{workout_id}"
                detail_response = requests.get(detail_url, headers=auth_headers)
                
                assert detail_response.status_code == 200, f"Expected 200, got {detail_response.status_code}: {detail_response.text}"
                
                workout_data = detail_response.json()
                assert isinstance(workout_data, dict), "Workout detail should be a dict"
                
                # Check for expected fields based on OpenAPI spec
                expected_fields = ["id", "name", "description"]
                for field in expected_fields:
                    if field in workout_data:  # Some fields might be optional
                        assert workout_data[field] is not None, f"Field '{field}' should not be None"
                
                print_sample_data(workout_data)
            else:
                pytest.skip("No workout ID found in list response")
        else:
            pytest.skip("No workouts found in list response")
    
    def test_get_workouts_with_search(self, api_config, auth_headers):
        """Test workouts endpoint with search query"""
        url = f"{api_config['base_url']}/api/v4/workouts"
        params = {
            "q": "strength",  # Search for workouts containing "strength"
            "per": 5
        }
        
        response = requests.get(url, headers=auth_headers, params=params)
        
        assert response.status_code == 200, f"Expected 200, got {response.status_code}: {response.text}"
        
        data = response.json()
        print_sample_data(data)
    
    def test_get_workouts_with_pluck_columns(self, api_config, auth_headers):
        """Test workouts endpoint with pluck_columns parameter"""
        url = f"{api_config['base_url']}/api/v4/workouts"
        params = {
            "pluck_columns": "id,name,description,duration",
            "per": 5
        }
        
        response = requests.get(url, headers=auth_headers, params=params)
        
        assert response.status_code == 200, f"Expected 200, got {response.status_code}: {response.text}"
        
        data = response.json()
        print_sample_data(data)
    
    def test_get_workouts_with_user_filter(self, api_config, auth_headers):
        """Test workouts endpoint with user filter"""
        # First get a user ID
        users_url = f"{api_config['base_url']}/api/v4/users"
        users_params = {"per": 1}
        
        users_response = requests.get(users_url, headers=auth_headers, params=users_params)
        assert users_response.status_code == 200
        
        users = users_response.json()
        if isinstance(users, list) and len(users) > 0:
            user_id = users[0].get("id")
            if user_id:
                # Now get workouts for this specific user
                workouts_url = f"{api_config['base_url']}/api/v4/workouts"
                workouts_params = {"user_id": user_id, "per": 5}
                
                workouts_response = requests.get(workouts_url, headers=auth_headers, params=workouts_params)
                
                assert workouts_response.status_code == 200, f"Expected 200, got {workouts_response.status_code}: {workouts_response.text}"
                
                workouts_data = workouts_response.json()
                print_sample_data(workouts_data)
            else:
                pytest.skip("No user ID found in users response")
        else:
            pytest.skip("No users found in users response")
