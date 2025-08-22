import pytest
import requests
from .conftest import print_sample_data

class TestEquipmentEndpoints:
    """Test equipment-related API endpoints"""
    
    def test_get_equipment_list(self, api_config, auth_headers):
        """Test getting list of equipment"""
        url = f"{api_config['base_url']}/api/v3/equipment"  # Note: v3 endpoint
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
    
    def test_get_equipment_with_pagination(self, api_config, auth_headers):
        """Test equipment endpoint with pagination"""
        url = f"{api_config['base_url']}/api/v3/equipment"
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
    
    def test_get_equipment_by_id(self, api_config, auth_headers):
        """Test getting a specific equipment by ID"""
        # First get a list to find an equipment ID
        list_url = f"{api_config['base_url']}/api/v3/equipment"
        list_params = {"per": 1}
        
        list_response = requests.get(list_url, headers=auth_headers, params=list_params)
        assert list_response.status_code == 200
        
        equipment_list = list_response.json()
        if isinstance(equipment_list, list) and len(equipment_list) > 0:
            equipment_id = equipment_list[0].get("id")
            if equipment_id:
                # Now get the specific equipment
                detail_url = f"{api_config['base_url']}/api/v3/equipment/{equipment_id}"
                detail_response = requests.get(detail_url, headers=auth_headers)
                
                assert detail_response.status_code == 200, f"Expected 200, got {detail_response.status_code}: {detail_response.text}"
                
                equipment_data = detail_response.json()
                assert isinstance(equipment_data, dict), "Equipment detail should be a dict"
                
                # Check for expected fields based on OpenAPI spec
                expected_fields = ["id", "name", "user_id"]
                for field in expected_fields:
                    if field in equipment_data:  # Some fields might be optional
                        assert equipment_data[field] is not None, f"Field '{field}' should not be None"
                
                print_sample_data(equipment_data)
            else:
                pytest.skip("No equipment ID found in list response")
        else:
            pytest.skip("No equipment found in list response")
    
    def test_get_equipment_with_user_filter(self, api_config, auth_headers):
        """Test equipment endpoint with user filter"""
        # First get a user ID
        users_url = f"{api_config['base_url']}/api/v4/users"
        users_params = {"per": 1}
        
        users_response = requests.get(users_url, headers=auth_headers, params=users_params)
        assert users_response.status_code == 200
        
        users = users_response.json()
        if isinstance(users, list) and len(users) > 0:
            user_id = users[0].get("id")
            if user_id:
                # Now get equipment for this specific user
                equipment_url = f"{api_config['base_url']}/api/v3/equipment"
                equipment_params = {"user_id": user_id, "per": 5}
                
                equipment_response = requests.get(equipment_url, headers=auth_headers, params=equipment_params)
                
                assert equipment_response.status_code == 200, f"Expected 200, got {equipment_response.status_code}: {equipment_response.text}"
                
                equipment_data = equipment_response.json()
                print_sample_data(equipment_data)
            else:
                pytest.skip("No user ID found in users response")
        else:
            pytest.skip("No users found in users response")
    
    def test_get_equipment_with_search(self, api_config, auth_headers):
        """Test equipment endpoint with search query"""
        url = f"{api_config['base_url']}/api/v3/equipment"
        params = {
            "q": "dumbbell",  # Search for equipment containing "dumbbell"
            "per": 5
        }
        
        response = requests.get(url, headers=auth_headers, params=params)
        
        assert response.status_code == 200, f"Expected 200, got {response.status_code}: {response.text}"
        
        data = response.json()
        print_sample_data(data)
