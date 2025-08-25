#!/usr/bin/env python3
"""
Example usage of the list_users functionality
"""

import requests
import os
from dotenv import load_dotenv

def example_list_users():
    """Example of how to list users programmatically"""
    
    # Load environment variables
    load_dotenv()
    
    base_url = os.getenv("BASE_URL")
    token = os.getenv("EXERCISE_API_TOKEN")
    
    if not base_url or not token:
        print("Please set BASE_URL and EXERCISE_API_TOKEN environment variables")
        return
    
    # Set up headers
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    
    # Example 1: Get first 10 users
    print("=== Example 1: First 10 users ===")
    url = f"{base_url}/api/v4/users"
    params = {"per": 10, "page": 1}
    
    try:
        response = requests.get(url, headers=headers, params=params)
        if response.status_code == 200:
            users = response.json()
            print(f"Found {len(users)} users")
            
            for i, user in enumerate(users[:3], 1):  # Show first 3
                print(f"\nUser {i}:")
                print(f"  ID: {user.get('id')}")
                print(f"  Name: {user.get('first_name', '')} {user.get('last_name', '')}")
                print(f"  Email: {user.get('email', 'N/A')}")
        else:
            print(f"Error: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"Error: {e}")
    
    # Example 2: Get users with specific columns only
    print("\n=== Example 2: Users with specific columns ===")
    params = {
        "per": 5,
        "pluck_columns": "id,first_name,last_name,email"
    }
    
    try:
        response = requests.get(url, headers=headers, params=params)
        if response.status_code == 200:
            users = response.json()
            print(f"Found {len(users)} users with selected columns")
            
            for user in users:
                print(f"  {user.get('id')}: {user.get('first_name', '')} {user.get('last_name', '')} ({user.get('email', 'N/A')})")
        else:
            print(f"Error: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"Error: {e}")
    
    # Example 3: Get total count (if API supports it)
    print("\n=== Example 3: Pagination info ===")
    params = {"per": 1, "page": 1}
    
    try:
        response = requests.get(url, headers=headers, params=params)
        if response.status_code == 200:
            users = response.json()
            if users:
                print(f"First user ID: {users[0].get('id')}")
                print("Note: To get total count, you may need to check response headers or make additional calls")
        else:
            print(f"Error: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    example_list_users()
