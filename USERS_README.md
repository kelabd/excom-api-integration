# Users Listing Script

This script provides a comprehensive way to list all users from the Exercise API with various filtering and formatting options.

## Files

- `list_users.py` - Main script for listing users
- `example_usage.py` - Example of how to use the functionality programmatically
- `USERS_README.md` - This documentation file

## Prerequisites

Make sure you have the required environment variables set in your `.env` file:

```bash
BASE_URL=https://your-api-domain.com
EXERCISE_API_TOKEN=your_api_token_here
EMAIL=your_email@example.com
PASSWORD=your_password_here
```

## Usage

### Basic Usage

List the first 50 users:
```bash
python list_users.py
```

### Command Line Options

- `--per-page N` - Number of users per page (default: 50)
- `--page N` - Page number to fetch (default: 1)
- `--trainer-id ID` - Filter users by trainer ID
- `--started-at TIMESTAMP` - Filter users created after this timestamp
- `--pluck-columns "col1,col2"` - Return only specific columns
- `--show-all-fields` - Show all user fields instead of just key fields
- `--format {table|json}` - Output format (default: table)
- `--all-pages` - Automatically fetch all pages

### Examples

**List all users across all pages:**
```bash
python list_users.py --all-pages
```

**Get first 10 users with specific columns:**
```bash
python list_users.py --per-page 10 --pluck-columns "id,first_name,last_name,email"
```

**Filter by trainer and show all fields:**
```bash
python list_users.py --trainer-id 123 --show-all-fields
```

**Output as JSON for processing:**
```bash
python list_users.py --format json --per-page 100
```

**Get users created in the last year:**
```bash
python list_users.py --started-at $(date -d "1 year ago" +%s)
```

## Programmatic Usage

You can also use the functionality programmatically by importing the functions:

```python
from list_users import load_config, get_users, display_users

# Load configuration
config = load_config()

# Get users
users = get_users(config, per_page=25, page=1)

# Display them
display_users(users, show_all_fields=True, output_format="json")
```

## Output Formats

### Table Format (Default)
Shows users in a readable table format with key fields:
- ID
- First Name
- Last Name
- Email
- Trainer ID
- Created At
- Updated At

### JSON Format
Returns raw JSON data for programmatic processing.

## Error Handling

The script includes comprehensive error handling for:
- Missing environment variables
- Authentication failures
- API request failures
- Invalid parameters

## Pagination

The API supports pagination with the `per` and `page` parameters. Use `--all-pages` to automatically fetch all available pages.

## Filtering Options

- **Trainer ID**: Filter users by specific trainer
- **Start Date**: Filter users created after a specific timestamp
- **Column Selection**: Return only specific user fields using `pluck_columns`

## Dependencies

The script requires the same dependencies as the main project:
- `requests` - For HTTP requests
- `python-dotenv` - For environment variable loading
- Standard Python libraries (os, json, argparse, datetime)

## Troubleshooting

1. **Authentication Error**: Check your API token and credentials
2. **Missing Environment Variables**: Ensure all required variables are set in `.env`
3. **API Errors**: Check the API endpoint and your permissions
4. **Pagination Issues**: Some APIs may have limits on page size or total pages

## API Endpoint

The script uses the `/api/v4/users` endpoint with the following supported parameters:
- `per` - Results per page
- `page` - Page number
- `trainer_id` - Filter by trainer
- `started_at` - Filter by creation date
- `pluck_columns` - Select specific columns
