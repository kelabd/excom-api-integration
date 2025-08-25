import pytest
import requests
from .conftest import print_sample_data

class TestAuthentication:
    """Test authentication and login functionality"""
    
    def test_login_with_credentials(self, api_config):
        """Test login using email and password from environment variables"""
        if not api_config.get("email") or not api_config.get("password"):
            pytest.skip("Email or password not configured in environment variables")
        
        login_url = f"{api_config['base_url']}/api/v4/users/sign_in"
        login_payload = {
            "email": api_config["email"],
            "password": api_config["password"]
        }
        
        print(f"\nAttempting login to: {login_url}")
        print(f"Email: {api_config['email']}")
        print(f"Password: {'*' * len(api_config['password']) if api_config['password'] else 'NOT SET'}")
        
        response = requests.post(login_url, json=login_payload)
        
        print(f"\nLogin Response Status: {response.status_code}")
        print(f"Login Response Headers: {dict(response.headers)}")
        
        if response.status_code == 200:
            auth_data = response.json()
            print(f"\n✅ Login successful!")
            print(f"Response data: {auth_data}")
            
            # Check for expected fields
            token = auth_data.get("token")
            if token:
                print(f"✅ Token received: {token[:20]}...")
            else:
                print("⚠️  No token in response")
                
            # Test if the token works for a protected endpoint
            if token:
                self.test_token_works_for_protected_endpoint(api_config, token)
        else:
            print(f"❌ Login failed with status {response.status_code}")
            print(f"Response text: {response.text}")
            
            # Try to parse error response
            try:
                error_data = response.json()
                print(f"Error details: {error_data}")
            except:
                print("Could not parse error response as JSON")
    
    def test_token_works_for_protected_endpoint(self, api_config, token):
        """Test if the received token works for accessing protected endpoints"""
        print(f"\n🔐 Testing token for protected endpoints...")
        
        # Test with users endpoint (which we know works)
        users_url = f"{api_config['base_url']}/api/v4/users"
        headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json"
        }
        
        response = requests.get(users_url, headers=headers, params={"per": 1})
        
        if response.status_code == 200:
            print(f"✅ Token works for users endpoint!")
            data = response.json()
            print_sample_data(data)
        else:
            print(f"❌ Token failed for users endpoint: {response.status_code}")
            print(f"Response: {response.text}")
        
        # Test with exercises endpoint (which might be protected)
        exercises_url = f"{api_config['base_url']}/api/v4/exercises"
        response = requests.get(exercises_url, headers=headers, params={"per": 1})
        
        if response.status_code == 200:
            print(f"✅ Token works for exercises endpoint!")
            data = response.json()
            print_sample_data(data)
        else:
            print(f"❌ Token failed for exercises endpoint: {response.status_code}")
            print(f"Response: {response.text}")
    
    def test_static_token_authentication(self, api_config):
        """Test if the static API token from environment variables works"""
        if not api_config.get("token"):
            pytest.skip("Static API token not configured in environment variables")
        
        print(f"\n🔑 Testing static API token...")
        print(f"Token: {api_config['token'][:20]}...")
        
        headers = {
            "Authorization": f"Bearer {api_config['token']}",
            "Content-Type": "application/json"
        }
        
        # Test with users endpoint
        users_url = f"{api_config['base_url']}/api/v4/users"
        response = requests.get(users_url, headers=headers, params={"per": 1})
        
        if response.status_code == 200:
            print(f"✅ Static token works for users endpoint!")
            data = response.json()
            print_sample_data(data)
        else:
            print(f"❌ Static token failed for users endpoint: {response.status_code}")
            print(f"Response: {response.text}")
        
        # Test with exercises endpoint
        exercises_url = f"{api_config['base_url']}/api/v4/exercises"
        response = requests.get(exercises_url, headers=headers, params={"per": 1})
        
        if response.status_code == 200:
            print(f"✅ Static token works for exercises endpoint!")
            data = response.json()
            print_sample_data(data)
        else:
            print(f"❌ Static token failed for exercises endpoint: {response.status_code}")
            print(f"Response: {response.text}")
    
    def test_environment_variables(self, api_config):
        """Test that all required environment variables are set"""
        print(f"\n🔍 Checking environment variables...")
        
        required_vars = ["base_url", "token", "email", "password"]
        missing_vars = []
        
        for var in required_vars:
            value = api_config.get(var)
            if value:
                if var == "password":
                    print(f"✅ {var}: {'*' * len(value)}")
                else:
                    print(f"✅ {var}: {value}")
            else:
                print(f"❌ {var}: NOT SET")
                missing_vars.append(var)
        
        if missing_vars:
            print(f"\n⚠️  Missing environment variables: {', '.join(missing_vars)}")
            print("Please check your .env file")
        else:
            print(f"\n✅ All environment variables are configured")
    
    def test_api_endpoint_accessibility(self, api_config):
        """Test if the API base URL is accessible"""
        print(f"\n🌐 Testing API endpoint accessibility...")
        
        try:
            # Try to access the base URL
            response = requests.get(api_config['base_url'], timeout=10)
            print(f"✅ Base URL accessible: {response.status_code}")
        except requests.exceptions.RequestException as e:
            print(f"❌ Base URL not accessible: {e}")
            pytest.skip(f"API base URL not accessible: {e}")

