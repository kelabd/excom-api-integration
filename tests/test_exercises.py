import pytest
import requests
from .conftest import print_sample_data

class TestExercisesEndpoints:
    """Test exercises-related API endpoints"""
    
    def test_get_exercises_list(self, api_config, auth_headers):
        """Test getting list of exercises"""
        url = f"{api_config['base_url']}/api/v4/exercises"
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
    
    def test_get_exercises_with_pagination(self, api_config, auth_headers):
        """Test exercises endpoint with pagination"""
        url = f"{api_config['base_url']}/api/v4/exercises"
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
    
    def test_get_exercises_with_search(self, api_config, auth_headers):
        """Test exercises endpoint with search query"""
        url = f"{api_config['base_url']}/api/v4/exercises"
        params = {
            "q": "squat",  # Search for exercises containing "squat"
            "per": 5
        }
        
        response = requests.get(url, headers=auth_headers, params=params)
        
        assert response.status_code == 200, f"Expected 200, got {response.status_code}: {response.text}"
        
        data = response.json()
        print_sample_data(data)
    
    def test_get_exercises_with_include_all(self, api_config, auth_headers):
        """Test exercises endpoint with include_all parameter"""
        url = f"{api_config['base_url']}/api/v4/exercises"
        params = {
            "include_all": True
        }
        
        response = requests.get(url, headers=auth_headers, params=params)
        
        assert response.status_code == 200, f"Expected 200, got {response.status_code}: {response.text}"
        
        data = response.json()
        print_sample_data(data)
    
    def test_get_exercise_by_id(self, api_config, auth_headers):
        """Test getting a specific exercise by ID"""
        # First get a list to find an exercise ID
        list_url = f"{api_config['base_url']}/api/v4/exercises"
        list_params = {"per": 1}
        
        list_response = requests.get(list_url, headers=auth_headers, params=list_params)
        assert list_response.status_code == 200
        
        exercises = list_response.json()
        if isinstance(exercises, list) and len(exercises) > 0:
            exercise_id = exercises[0].get("id")
            if exercise_id:
                # Now get the specific exercise
                detail_url = f"{api_config['base_url']}/api/v4/exercises/{exercise_id}"
                detail_response = requests.get(detail_url, headers=auth_headers)
                
                assert detail_response.status_code == 200, f"Expected 200, got {detail_response.status_code}: {detail_response.text}"
                
                exercise_data = detail_response.json()
                assert isinstance(exercise_data, dict), "Exercise detail should be a dict"
                
                # Check for expected fields based on OpenAPI spec
                expected_fields = ["id", "name", "description", "difficulty_level_id"]
                for field in expected_fields:
                    assert field in exercise_data, f"Expected field '{field}' not found in response"
                
                print_sample_data(exercise_data)
            else:
                pytest.skip("No exercise ID found in list response")
        else:
            pytest.skip("No exercises found in list response")
    
    def test_get_exercises_with_pluck_columns(self, api_config, auth_headers):
        """Test exercises endpoint with pluck_columns parameter"""
        url = f"{api_config['base_url']}/api/v4/exercises"
        params = {
            "pluck_columns": "id,name,difficulty_level_id,force_type",
            "per": 5
        }
        
        response = requests.get(url, headers=auth_headers, params=params)
        
        assert response.status_code == 200, f"Expected 200, got {response.status_code}: {response.text}"
        
        data = response.json()
        print_sample_data(data)
