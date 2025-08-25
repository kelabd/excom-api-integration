#!/usr/bin/env python3
"""
Script to list all users from the Exercise API
"""

import requests
import os
import json
import argparse
from datetime import datetime
from dotenv import load_dotenv

def load_config():
    """Load configuration from environment variables"""
    load_dotenv()
    
    config = {
        "base_url": os.getenv("BASE_URL"),
        "token": os.getenv("EXERCISE_API_TOKEN"),
        "email": os.getenv("EMAIL"),
        "password": os.getenv("PASSWORD")
    }
    
    # Validate required config
    missing = [key for key, value in config.items() if not value]
    if missing:
        raise ValueError(f"Missing required environment variables: {', '.join(missing)}")
    
    return config

def get_auth_headers(config):
    """Get authentication headers"""
    return {
        "Authorization": f"Bearer {config['token']}",
        "Content-Type": "application/json"
    }

def get_session_token(config):
    """Get a fresh session token by logging in"""
    login_url = f"{config['base_url']}/api/v4/users/sign_in"
    login_payload = {
        "email": config["email"],
        "password": config["password"]
    }
    
    response = requests.post(login_url, json=login_payload)
    if response.status_code == 200:
        auth_data = response.json()
        return auth_data.get("token")
    else:
        raise Exception(f"Login failed: {response.status_code} - {response.text}")

def get_users(config, per_page=50, page=1, trainer_id=None, started_at=None, pluck_columns=None):
    """Get users from the API with pagination and filtering"""
    url = f"{config['base_url']}/api/v4/users"
    
    params = {
        "per": per_page,
        "page": page
    }
    
    if trainer_id:
        params["trainer_id"] = trainer_id
    if started_at:
        params["started_at"] = started_at
    if pluck_columns:
        params["pluck_columns"] = pluck_columns
    
    headers = get_auth_headers(config)
    response = requests.get(url, headers=headers, params=params)
    
    if response.status_code == 200:
        return response.json()
    else:
        raise Exception(f"API request failed: {response.status_code} - {response.text}")

def format_user_data(user, show_all_fields=False):
    """Format user data for display"""
    if show_all_fields:
        return json.dumps(user, indent=2)
    
    # Show key fields in a readable format
    key_fields = ["id", "first_name", "last_name", "email", "trainer_id", "created_at", "updated_at"]
    formatted = {}
    
    for field in key_fields:
        if field in user:
            value = user[field]
            if field in ["created_at", "updated_at"] and value:
                # Convert timestamp to readable date
                try:
                    dt = datetime.fromtimestamp(int(value))
                    value = dt.strftime("%Y-%m-%d %H:%M:%S")
                except (ValueError, TypeError):
                    pass
            formatted[field] = value
    
    return formatted

def display_users(users, show_all_fields=False, output_format="table"):
    """Display users in the specified format"""
    if not users:
        print("No users found.")
        return
    
    if output_format == "json":
        print(json.dumps(users, indent=2))
        return
    
    if output_format == "table":
        # Simple table format
        print(f"\nFound {len(users)} users:")
        print("=" * 80)
        
        for i, user in enumerate(users, 1):
            formatted = format_user_data(user, show_all_fields)
            if isinstance(formatted, dict):
                print(f"\nUser #{i}:")
                for key, value in formatted.items():
                    print(f"  {key}: {value}")
            else:
                print(f"\nUser #{i}: {formatted}")
            print("-" * 40)

def main():
    parser = argparse.ArgumentParser(description="List all users from the Exercise API")
    parser.add_argument("--per-page", type=int, default=50, help="Number of users per page (default: 50)")
    parser.add_argument("--page", type=int, default=1, help="Page number (default: 1)")
    parser.add_argument("--trainer-id", type=int, help="Filter by trainer ID")
    parser.add_argument("--started-at", type=int, help="Filter by start timestamp")
    parser.add_argument("--pluck-columns", help="Comma-separated list of columns to return")
    parser.add_argument("--show-all-fields", action="store_true", help="Show all user fields")
    parser.add_argument("--format", choices=["table", "json"], default="table", help="Output format (default: table)")
    parser.add_argument("--all-pages", action="store_true", help="Fetch all pages automatically")
    
    args = parser.parse_args()
    
    try:
        # Load configuration
        config = load_config()
        print(f"Connecting to: {config['base_url']}")
        
        if args.all_pages:
            # Fetch all pages
            all_users = []
            page = 1
            total_fetched = 0
            
            while True:
                print(f"Fetching page {page}...")
                users = get_users(config, args.per_page, page, args.trainer_id, args.started_at, args.pluck_columns)
                
                if not users or (isinstance(users, list) and len(users) == 0):
                    break
                
                if isinstance(users, list):
                    all_users.extend(users)
                    total_fetched += len(users)
                    if len(users) < args.per_page:
                        break
                else:
                    # Single user response
                    all_users.append(users)
                    break
                
                page += 1
            
            print(f"\nFetched {total_fetched} users across {page-1} pages")
            display_users(all_users, args.show_all_fields, args.format)
            
        else:
            # Fetch single page
            users = get_users(config, args.per_page, args.page, args.trainer_id, args.started_at, args.pluck_columns)
            display_users(users, args.show_all_fields, args.format)
            
    except Exception as e:
        print(f"Error: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())
