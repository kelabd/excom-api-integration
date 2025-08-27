#!/usr/bin/env python3
"""
Script to list all users from the Exercise API
"""

import requests
import os
import json
import argparse
import csv
from datetime import datetime
from dotenv import load_dotenv

def load_config(env_prefix=None):
    """Load configuration from environment variables with optional prefix"""
    load_dotenv()
    
    if env_prefix:
        # Use prefixed environment variables
        config = {
            "base_url": os.getenv(f"{env_prefix.upper()}_BASE_URL"),
            "token": os.getenv(f"{env_prefix.upper()}_EXERCISE_API_TOKEN"),
            "email": os.getenv(f"{env_prefix.upper()}_EMAIL"),
            "password": os.getenv(f"{env_prefix.upper()}_PASSWORD")
        }
    else:
        # Use default environment variables
        config = {
            "base_url": os.getenv("BASE_URL"),
            "token": os.getenv("EXERCISE_API_TOKEN"),
            "email": os.getenv("EMAIL"),
            "password": os.getenv("PASSWORD")
        }
    
    # Validate required config
    missing = [key for key, value in config.items() if not value]
    if missing:
        if env_prefix:
            raise ValueError(f"Missing required environment variables for '{env_prefix}': {', '.join(missing)}")
        else:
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
        data = response.json()
        # Extract users from the response structure
        if isinstance(data, dict) and "user" in data:
            return data["user"]  # Return just the users array
        else:
            return data  # Fallback for other response formats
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

def export_users_to_csv(users, filename=None, fields=None):
    """Export users to CSV file with specified fields"""
    if not users:
        print("No users to export.")
        return
    
    # Default fields if none specified
    if fields is None:
        fields = ["first_name", "last_name", "email", "birthdate"]
    
    # Generate filename if not provided
    if filename is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"users_export_{timestamp}.csv"
    
    # Ensure filename has .csv extension
    if not filename.endswith('.csv'):
        filename += '.csv'
    
    try:
        with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=fields)
            
            # Write header
            writer.writeheader()
            
            # Write user data
            for user in users:
                row = {}
                for field in fields:
                    value = user.get(field)
                    
                    # Handle birthdate formatting
                    if field == "birthdate" and value:
                        try:
                            # Convert timestamp to readable date if it's a timestamp
                            if isinstance(value, (int, float)):
                                dt = datetime.fromtimestamp(int(value))
                                value = dt.strftime("%Y-%m-%d")
                            elif isinstance(value, str):
                                # Try to parse and format if it's a string
                                try:
                                    dt = datetime.fromisoformat(value.replace('Z', '+00:00'))
                                    value = dt.strftime("%Y-%m-%d")
                                except:
                                    pass  # Keep original value if parsing fails
                        except (ValueError, TypeError):
                            pass  # Keep original value if conversion fails
                    
                    row[field] = value if value is not None else ""
                
                writer.writerow(row)
        
        print(f"Successfully exported {len(users)} users to {filename}")
        return filename
        
    except Exception as e:
        print(f"Error exporting to CSV: {e}")
        return None

def get_all_users(config, per_page=100, max_pages=None):
    """Get all users across all pages with progress indication"""
    all_users = []
    page = 1
    total_fetched = 0
    
    print("Fetching all users...")
    
    while True:
        if max_pages and page > max_pages:
            print(f"Reached maximum page limit ({max_pages})")
            break
            
        print(f"Fetching page {page}...")
        try:
            users = get_users(config, per_page, page)
            
            if not users or (isinstance(users, list) and len(users) == 0):
                print("No more users found.")
                break
            
            if isinstance(users, list):
                all_users.extend(users)
                total_fetched += len(users)
                print(f"  Got {len(users)} users (total: {total_fetched})")
                
                if len(users) < per_page:
                    print("  Last page reached.")
                    break
            else:
                # Single user response
                all_users.append(users)
                total_fetched += 1
                print(f"  Got 1 user (total: {total_fetched})")
                break
            
            page += 1
            
        except Exception as e:
            print(f"Error fetching page {page}: {e}")
            break
    
    print(f"\nTotal users fetched: {total_fetched}")
    return all_users

def main():
    parser = argparse.ArgumentParser(description="List all users from the Exercise API")
    parser.add_argument("--env", help="Environment prefix (e.g., 'mil' for MIL_* variables, default uses BASE_URL, etc.)")
    parser.add_argument("--per-page", type=int, default=50, help="Number of users per page (default: 50)")
    parser.add_argument("--page", type=int, default=1, help="Page number (default: 1)")
    parser.add_argument("--trainer-id", type=int, help="Filter by trainer ID")
    parser.add_argument("--started-at", type=int, help="Filter by start timestamp")
    parser.add_argument("--pluck-columns", help="Comma-separated list of columns to return")
    parser.add_argument("--show-all-fields", action="store_true", help="Show all user fields")
    parser.add_argument("--format", choices=["table", "json"], default="table", help="Output format (default: table)")
    parser.add_argument("--all-pages", action="store_true", help="Fetch all pages automatically")
    parser.add_argument("--csv", help="Export to CSV file with specified filename")
    parser.add_argument("--csv-fields", default="first_name,last_name,email,birthdate", help="Comma-separated list of fields for CSV export (default: first_name,last_name,email,birthdate)")
    parser.add_argument("--max-pages", type=int, help="Maximum number of pages to fetch (useful for testing)")
    
    args = parser.parse_args()
    
    try:
        # Load configuration
        config = load_config(args.env)
        
        # Show which environment is being used
        if args.env:
            print(f"Using {args.env.upper()} environment")
        else:
            print("Using default environment")
        print(f"Connecting to: {config['base_url']}")
        
        if args.csv or args.all_pages:
            # Fetch all pages for CSV export or when --all-pages is specified
            all_users = get_all_users(config, args.per_page, args.max_pages)
            
            if args.csv:
                # Export to CSV
                csv_fields = [field.strip() for field in args.csv_fields.split(',')]
                print(f"\nExporting users to CSV with fields: {', '.join(csv_fields)}")
                export_users_to_csv(all_users, args.csv, csv_fields)
            
            if args.all_pages:
                # Display users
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
