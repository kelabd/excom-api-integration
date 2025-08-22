import pytest
import requests
from datetime import datetime, timedelta
from .conftest import print_sample_data

class TestCalendarEndpoints:
    """Test calendar-related API endpoints"""
    
    def test_get_calendar_basic(self, api_config, auth_headers):
        """Test basic calendar endpoint with required parameters"""
        # Calendar requires start and end timestamps
        now = datetime.now()
        start_time = int((now - timedelta(days=7)).timestamp())
        end_time = int((now + timedelta(days=7)).timestamp())
        
        url = f"{api_config['base_url']}/api/v4/calendar"
        params = {
            "start": start_time,
            "end": end_time,
            "affinity": "webview"  # Use affinity instead of object_type
        }
        
        response = requests.get(url, headers=auth_headers, params=params)
        
        assert response.status_code == 200, f"Expected 200, got {response.status_code}: {response.text}"
        
        data = response.json()
        assert isinstance(data, (list, dict)), "Response should be a list or dict"
        
        # Print sample data
        print_sample_data(data)
    
    def test_get_calendar_with_schedule_affinity(self, api_config, auth_headers):
        """Test calendar endpoint with schedule affinity for trainer schedules"""
        now = datetime.now()
        start_time = int((now - timedelta(days=7)).timestamp())
        end_time = int((now + timedelta(days=7)).timestamp())
        
        url = f"{api_config['base_url']}/api/v4/calendar"
        params = {
            "start": start_time,
            "end": end_time,
            "affinity": "schedule"
        }
        
        response = requests.get(url, headers=auth_headers, params=params)
        
        assert response.status_code == 200, f"Expected 200, got {response.status_code}: {response.text}"
        
        data = response.json()
        if isinstance(data, list):
            # Filter for schedule objects like in main.py
            schedules = [item for item in data if item.get("object_type") == "schedule"]
            print(f"\nFound {len(schedules)} schedule objects out of {len(data)} total items")
            print_sample_data(schedules)
    
    def test_get_calendar_with_logger_affinity(self, api_config, auth_headers):
        """Test calendar endpoint with logger affinity for workout events"""
        now = datetime.now()
        start_time = int((now - timedelta(days=7)).timestamp())
        end_time = int((now + timedelta(days=7)).timestamp())
        
        url = f"{api_config['base_url']}/api/v4/calendar"
        params = {
            "start": start_time,
            "end": end_time,
            "affinity": "logger"
        }
        
        response = requests.get(url, headers=auth_headers, params=params)
        
        assert response.status_code == 200, f"Expected 200, got {response.status_code}: {response.text}"
        
        data = response.json()
        print_sample_data(data)
    
    def test_get_calendar_with_summary_affinity(self, api_config, auth_headers):
        """Test calendar endpoint with summary affinity for logged workouts"""
        now = datetime.now()
        start_time = int((now - timedelta(days=7)).timestamp())
        end_time = int((now + timedelta(days=7)).timestamp())
        
        url = f"{api_config['base_url']}/api/v4/calendar"
        params = {
            "start": start_time,
            "end": end_time,
            "affinity": "summary"
        }
        
        response = requests.get(url, headers=auth_headers, params=params)
        
        assert response.status_code == 200, f"Expected 200, got {response.status_code}: {response.text}"
        
        data = response.json()
        print_sample_data(data)
    
    def test_get_calendar_with_object_type_filter(self, api_config, auth_headers):
        """Test calendar endpoint with specific object type filter"""
        now = datetime.now()
        start_time = int((now - timedelta(days=7)).timestamp())
        end_time = int((now + timedelta(days=7)).timestamp())
        
        url = f"{api_config['base_url']}/api/v4/calendar"
        params = {
            "start": start_time,
            "end": end_time,
            "object_type": "schedule,workout"  # Test multiple object types
        }
        
        response = requests.get(url, headers=auth_headers, params=params)
        
        assert response.status_code == 200, f"Expected 200, got {response.status_code}: {response.text}"
        
        data = response.json()
        print_sample_data(data)
