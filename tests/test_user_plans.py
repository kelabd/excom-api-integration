import pytest
import requests
from .conftest import print_sample_data

class TestUserPlansEndpoints:
    """Test user plans-related API endpoints"""
    
    def test_get_user_plans_list(self, api_config, auth_headers):
        """Test getting list of user plans"""
        url = f"{api_config['base_url']}/api/v4/user_plans"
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
    
    def test_get_user_plans_with_pagination(self, api_config, auth_headers):
        """Test user plans endpoint with pagination"""
        url = f"{api_config['base_url']}/api/v4/user_plans"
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
    
    def test_get_user_plan_by_id(self, api_config, auth_headers):
        """Test getting a specific user plan by ID"""
        # First get a list to find a user plan ID
        list_url = f"{api_config['base_url']}/api/v4/user_plans"
        list_params = {"per": 1}
        
        list_response = requests.get(list_url, headers=auth_headers, params=list_params)
        assert list_response.status_code == 200
        
        user_plans = list_response.json()
        if isinstance(user_plans, list) and len(user_plans) > 0:
            user_plan_id = user_plans[0].get("id")
            if user_plan_id:
                # Now get the specific user plan
                detail_url = f"{api_config['base_url']}/api/v4/user_plans/{user_plan_id}"
                detail_response = requests.get(detail_url, headers=auth_headers)
                
                assert detail_response.status_code == 200, f"Expected 200, got {detail_response.status_code}: {detail_response.text}"
                
                user_plan_data = detail_response.json()
                assert isinstance(user_plan_data, dict), "User plan detail should be a dict"
                
                # Check for expected fields based on OpenAPI spec
                expected_fields = ["id", "user_id", "workout_plan_id"]
                for field in expected_fields:
                    if field in user_plan_data:  # Some fields might be optional
                        assert user_plan_data[field] is not None, f"Field '{field}' should not be None"
                
                print_sample_data(user_plan_data)
            else:
                pytest.skip("No user plan ID found in list response")
        else:
            pytest.skip("No user plans found in list response")
    
    def test_get_user_plan_next_workout(self, api_config, auth_headers):
        """Test getting next workout for a user plan"""
        # First get a list to find a user plan ID
        list_url = f"{api_config['base_url']}/api/v4/user_plans"
        list_params = {"per": 1}
        
        list_response = requests.get(list_url, headers=auth_headers, params=list_params)
        assert list_response.status_code == 200
        
        user_plans = list_response.json()
        if isinstance(user_plans, list) and len(user_plans) > 0:
            user_plan_id = user_plans[0].get("id")
            if user_plan_id:
                # Now get the next workout for this user plan
                next_workout_url = f"{api_config['base_url']}/api/v4/user_plans/{user_plan_id}/next_workout"
                next_workout_response = requests.get(next_workout_url, headers=auth_headers)
                
                assert next_workout_response.status_code == 200, f"Expected 200, got {next_workout_response.status_code}: {next_workout_response.text}"
                
                next_workout_data = next_workout_response.json()
                print_sample_data(next_workout_data)
            else:
                pytest.skip("No user plan ID found in list response")
        else:
            pytest.skip("No user plans found in list response")
    
    def test_get_user_plans_with_user_filter(self, api_config, auth_headers):
        """Test user plans endpoint with user filter"""
        # First get a user ID
        users_url = f"{api_config['base_url']}/api/v4/users"
        users_params = {"per": 1}
        
        users_response = requests.get(users_url, headers=auth_headers, params=users_params)
        assert users_response.status_code == 200
        
        users = users_response.json()
        if isinstance(users, list) and len(users) > 0:
            user_id = users[0].get("id")
            if user_id:
                # Now get user plans for this specific user
                user_plans_url = f"{api_config['base_url']}/api/v4/user_plans"
                user_plans_params = {"user_id": user_id, "per": 5}
                
                user_plans_response = requests.get(user_plans_url, headers=auth_headers, params=user_plans_params)
                
                assert user_plans_response.status_code == 200, f"Expected 200, got {user_plans_response.status_code}: {user_plans_response.text}"
                
                user_plans_data = user_plans_response.json()
                print_sample_data(user_plans_data)
            else:
                pytest.skip("No user ID found in users response")
        else:
            pytest.skip("No users found in users response")
    
    def test_get_user_plans_with_pluck_columns(self, api_config, auth_headers):
        """Test user plans endpoint with pluck_columns parameter"""
        url = f"{api_config['base_url']}/api/v4/user_plans"
        params = {
            "pluck_columns": "id,user_id,workout_plan_id,status",
            "per": 5
        }
        
        response = requests.get(url, headers=auth_headers, params=params)
        
        assert response.status_code == 200, f"Expected 200, got {response.status_code}: {response.text}"
        
        data = response.json()
        print_sample_data(data)
