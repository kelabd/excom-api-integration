import pytest
import requests
from .conftest import print_sample_data

class TestTagsEndpoints:
    """Test tags-related API endpoints"""
    
    def test_get_tags_list(self, api_config, auth_headers):
        """Test getting list of tags"""
        url = f"{api_config['base_url']}/api/v4/tags"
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
    
    def test_get_tags_with_pagination(self, api_config, auth_headers):
        """Test tags endpoint with pagination"""
        url = f"{api_config['base_url']}/api/v4/tags"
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
    
    def test_get_tag_by_id(self, api_config, auth_headers):
        """Test getting a specific tag by ID"""
        # First get a list to find a tag ID
        list_url = f"{api_config['base_url']}/api/v4/tags"
        list_params = {"per": 1}
        
        list_response = requests.get(list_url, headers=auth_headers, params=list_params)
        assert list_response.status_code == 200
        
        tags = list_response.json()
        if isinstance(tags, list) and len(tags) > 0:
            tag_id = tags[0].get("id")
            if tag_id:
                # Now get the specific tag
                detail_url = f"{api_config['base_url']}/api/v4/tags/{tag_id}"
                detail_response = requests.get(detail_url, headers=auth_headers)
                
                assert detail_response.status_code == 200, f"Expected 200, got {detail_response.status_code}: {detail_response.text}"
                
                tag_data = detail_response.json()
                assert isinstance(tag_data, dict), "Tag detail should be a dict"
                
                # Check for expected fields based on OpenAPI spec
                expected_fields = ["id", "name"]
                for field in expected_fields:
                    if field in tag_data:  # Some fields might be optional
                        assert tag_data[field] is not None, f"Field '{field}' should not be None"
                
                print_sample_data(tag_data)
            else:
                pytest.skip("No tag ID found in list response")
        else:
            pytest.skip("No tags found in list response")
    
    def test_get_tags_with_search(self, api_config, auth_headers):
        """Test tags endpoint with search query"""
        url = f"{api_config['base_url']}/api/v4/tags"
        params = {
            "q": "strength",  # Search for tags containing "strength"
            "per": 5
        }
        
        response = requests.get(url, headers=auth_headers, params=params)
        
        assert response.status_code == 200, f"Expected 200, got {response.status_code}: {response.text}"
        
        data = response.json()
        print_sample_data(data)
    
    def test_get_tags_with_pluck_columns(self, api_config, auth_headers):
        """Test tags endpoint with pluck_columns parameter"""
        url = f"{api_config['base_url']}/api/v4/tags"
        params = {
            "pluck_columns": "id,name,description",
            "per": 5
        }
        
        response = requests.get(url, headers=auth_headers, params=params)
        
        assert response.status_code == 200, f"Expected 200, got {response.status_code}: {response.text}"
        
        data = response.json()
        print_sample_data(data)
