import pytest
import os
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

@pytest.fixture(scope="session")
def api_config():
    """API configuration from environment variables"""
    return {
        "base_url": os.getenv("BASE_URL"),
        "token": os.getenv("EXERCISE_API_TOKEN"),
        "email": os.getenv("EXERCISE_API_EMAIL"),
        "password": os.getenv("EXERCISE_API_PASSWORD")
    }

@pytest.fixture(scope="session")
def auth_headers(api_config):
    """Authentication headers for API requests"""
    return {
        "Authorization": f"Bearer {api_config['token']}",
        "Content-Type": "application/json"
    }

@pytest.fixture(scope="session")
def session_token(api_config):
    """Get a fresh session token by logging in"""
    login_url = f"{api_config['base_url']}/api/v4/users/sign_in"
    login_payload = {
        "email": api_config["email"],
        "password": api_config["password"]
    }
    
    response = requests.post(login_url, json=login_payload)
    if response.status_code == 200:
        auth_data = response.json()
        return auth_data.get("token")
    else:
        pytest.skip(f"Login failed: {response.status_code} - {response.text}")

@pytest.fixture(scope="session")
def session_headers(api_config, session_token):
    """Headers using session token instead of static token"""
    return {
        "Authorization": f"Bearer {session_token}",
        "Content-Type": "application/json"
    }

def print_sample_data(data, max_items=5):
    """Helper function to print sample response data"""
    if isinstance(data, list):
        items = data[:max_items]
        print(f"\nFound {len(data)} items. Showing {len(items)} samples:")
        for i, item in enumerate(items, 1):
            print(f"\n--- Sample {i} ---")
            if isinstance(item, dict):
                for key, value in list(item.items())[:10]:  # Show first 10 keys
                    print(f"  {key}: {value}")
                if len(item) > 10:
                    print(f"  ... and {len(item) - 10} more fields")
            else:
                print(f"  {item}")
    elif isinstance(data, dict):
        print(f"\nResponse data (dict with {len(data)} keys):")
        for key, value in list(data.items())[:10]:
            print(f"  {key}: {value}")
        if len(data) > 10:
            print(f"  ... and {len(data) - 10} more keys")
    else:
        print(f"\nResponse data: {data}")
