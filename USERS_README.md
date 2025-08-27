# Users Listing Script

This script provides a comprehensive way to list all users from the Exercise API with various filtering and formatting options.

## Files

- `list_users.py` - Main script for listing users (now with CSV export capability)
- `export_users_csv.py` - **NEW**: Standalone script specifically for CSV export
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

### CSV Export (New Feature!)

Export all users to CSV with the fields your colleague requested:

```bash
# Export with default fields (first_name, last_name, email, birthdate)
python export_users_csv.py --env mil

# Export with custom filename
python export_users_csv.py --env mil --output users_export.csv

# Export with custom fields
python export_users_csv.py --env mil --fields "id,first_name,last_name,email,gender"

# Show sample data before export
python export_users_csv.py --env mil --show-sample

# Limit pages for testing
python export_users_csv.py --env mil --max-pages 2
```

### Using the Enhanced list_users.py

The original script now also supports CSV export:

```bash
# Export to CSV while also displaying users
python list_users.py --env mil --csv users.csv --all-pages

# Export with custom fields
python list_users.py --env mil --csv users.csv --csv-fields "first_name,last_name,email,birthdate" --all-pages
```

### Command Line Options

#### For list_users.py:
- `--per-page N` - Number of users per page (default: 50)
- `--page N` - Page number to fetch (default: 1)
- `--trainer-id ID` - Filter users by trainer ID
- `--started-at TIMESTAMP` - Filter users created after this timestamp
- `--pluck-columns "col1,col2"` - Return only specific columns
- `--show-all-fields` - Show all user fields instead of just key fields
- `--format {table|json}` - Output format (default: table)
- `--all-pages` - Automatically fetch all pages
- `--csv FILENAME` - **NEW**: Export to CSV file
- `--csv-fields "field1,field2"` - **NEW**: Fields to include in CSV (default: first_name,last_name,email,birthdate)
- `--max-pages N` - **NEW**: Maximum pages to fetch (useful for testing)

#### For export_users_csv.py:
- `--env PREFIX` - Environment prefix (e.g., 'mil' for MIL_* variables)
- `--output FILENAME` - Output CSV filename (default: auto-generated)
- `--fields "field1,field2"` - Fields to export (default: first_name,last_name,email,birthdate)
- `--per-page N` - Users per page (default: 100)
- `--max-pages N` - Maximum pages to fetch (useful for testing)
- `--show-sample` - Show sample of first 3 users before export

### Examples

**Export all users to CSV (recommended for your colleague's request):**
```bash
python export_users_csv.py --env mil
```

**Export with custom filename:**
```bash
python export_users_csv.py --env mil --output mil_users.csv
```

**Export only specific fields:**
```bash
python export_users_csv.py --env mil --fields "first_name,last_name,email"
```

**Show sample data before export:**
```bash
python export_users_csv.py --env mil --show-sample
```

**Test with limited pages:**
```bash
python export_users_csv.py --env mil --max-pages 1
```

## CSV Export Features

### Default Fields
The CSV export automatically includes the fields your colleague requested:
- `first_name` - User's first name
- `last_name` - User's last name  
- `email` - User's email address
- `birthdate` - User's birth date (formatted as YYYY-MM-DD)

### Birthdate Handling
The script automatically handles different birthdate formats:
- **Timestamps**: Converts Unix timestamps to YYYY-MM-DD format
- **ISO strings**: Parses ISO date strings and formats them
- **Null values**: Shows as empty string in CSV

### File Naming
- **Auto-generated**: `users_export_YYYYMMDD_HHMMSS.csv`
- **Custom**: Specify with `--output` or `--csv` flag
- **Extension**: Automatically adds `.csv` if missing

## Programmatic Usage

You can also use the CSV export functionality programmatically:

```python
from export_users_csv import load_config, get_all_users, export_users_to_csv

# Load configuration
config = load_config('mil')

# Get all users
users = get_all_users(config)

# Export to CSV
filename = export_users_to_csv(users, 'my_users.csv')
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

### CSV Format (New!)
Exports users to CSV file with specified fields, perfect for:
- Data analysis in Excel/Google Sheets
- Importing into other systems
- Sharing with colleagues
- Backup and archival purposes

## Error Handling

The script includes comprehensive error handling for:
- Missing environment variables
- Authentication failures
- API request failures
- Invalid parameters
- CSV file writing errors

## Pagination

The API supports pagination with the `per` and `page` parameters. Both scripts automatically fetch all available pages when exporting to CSV.

## Filtering Options

- **Trainer ID**: Filter users by specific trainer
- **Start Date**: Filter users created after a specific timestamp
- **Column Selection**: Return only specific user fields using `pluck_columns`
- **Page Limits**: Control maximum pages for testing purposes

## Dependencies

The script requires the same dependencies as the main project:
- `requests` - For HTTP requests
- `python-dotenv` - For environment variable loading
- Standard Python libraries (os, json, argparse, datetime, csv)

## Troubleshooting

1. **Authentication Error**: Check your API token and credentials
2. **Missing Environment Variables**: Ensure all required variables are set in `.env`
3. **API Errors**: Check the API endpoint and your permissions
4. **Pagination Issues**: Some APIs may have limits on page size or total pages
5. **CSV Export Errors**: Check file permissions and disk space
6. **Birthdate Format Issues**: The script handles most formats automatically

## API Endpoint

The script uses the `/api/v4/users` endpoint with the following supported parameters:
- `per` - Results per page
- `page` - Page number
- `trainer_id` - Filter by trainer
- `started_at` - Filter by creation date
- `pluck_columns` - Select specific columns

## Quick Start for Your Colleague's Request

To get exactly what your colleague needs (first_name, last_name, email, birthdate):

```bash
# Activate your virtual environment
.\.venv\Scripts\Activate.ps1

# Export all users to CSV
python export_users_csv.py --env mil

# Or with custom filename
python export_users_csv.py --env mil --output mil_users_export.csv
```

This will create a CSV file with all users and the requested fields, ready to share with your colleague!
