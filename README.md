# Exercise.com API Integration

This project provides integration with the Exercise.com API v4, including comprehensive testing of GET endpoints across various API categories.

## Project Structure

```
excom-api-integration/
├── main.py                 # Original API testing script
├── docs/
│   └── openapi.yaml       # OpenAPI specification
├── tests/                  # Test suite
│   ├── __init__.py
│   ├── conftest.py        # Pytest configuration and fixtures
│   ├── test_calendar.py   # Calendar endpoint tests
│   ├── test_exercises.py  # Exercises endpoint tests
│   ├── test_users.py      # Users endpoint tests
│   ├── test_user_plans.py # User plans endpoint tests
│   └── test_workouts.py   # Workouts endpoint tests
├── requirements.txt        # Python dependencies
├── pytest.ini            # Pytest configuration
└── README.md             # This file
```

## Setup

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure environment variables:**
   Create a `.env` file in the project root with:
   ```env
   BASE_URL=https://your-exercise-com-instance.com
   EXERCISE_API_TOKEN=your_static_api_token
   EXERCISE_API_EMAIL=your_email@example.com
   EXERCISE_API_PASSWORD=your_password
   ```

## Running Tests

### Run all tests:
```bash
pytest
```

### Run specific test categories:
```bash
# Calendar tests only
pytest tests/test_calendar.py

# Exercises tests only
pytest tests/test_exercises.py

# Users tests only
pytest tests/test_users.py
```

### Run with verbose output:
```bash
pytest -v
```

### Run with HTML report:
```bash
pytest --html=test_report.html
```

### Run specific test methods:
```bash
pytest tests/test_exercises.py::TestExercisesEndpoints::test_get_exercises_list
```

## Test Categories

The test suite covers the following API categories:

### 1. Calendar (`/api/v4/calendar`)
- Basic calendar retrieval with required parameters
- Schedule affinity for trainer schedules
- Logger affinity for workout events
- Summary affinity for logged workouts
- Object type filtering

### 2. Exercises (`/api/v4/exercises`)
- List exercises with pagination
- Search exercises by query
- Get exercise by ID
- Include all exercises
- Column selection with pluck_columns

### 3. Users (`/api/v4/users`)
- List users with pagination
- Filter by trainer
- Date range filtering
- Get user by ID
- Get user workout exercises
- Column selection

### 4. User Plans (`/api/v4/user_plans`)
- List user plans with pagination
- Get user plan by ID
- Get next workout for a plan
- Filter by user
- Column selection

### 5. Workouts (`/api/v4/workouts`)
- List workouts with pagination
- Get workout by ID
- Search workouts
- Column selection
- Filter by user

## Test Features

- **Authentication**: Uses both static API tokens and session-based authentication
- **Data Sampling**: Each test prints up to 5 sample response objects for inspection
- **Error Handling**: Comprehensive error checking and status code validation
- **Flexible Testing**: Tests can be run individually or as a suite
- **HTML Reports**: Generate detailed HTML test reports
- **Environment Configuration**: Centralized configuration via environment variables

## Authentication Methods

The test suite supports two authentication methods:

1. **Static Token**: Uses `EXERCISE_API_TOKEN` from environment variables
2. **Session Token**: Logs in via `/api/v4/users/sign_in` and uses the returned token

## Adding New Tests

To add tests for additional API categories:

1. Create a new test file in the `tests/` directory
2. Follow the naming convention: `test_<category>.py`
3. Use the existing fixtures from `conftest.py`
4. Include the `print_sample_data()` function for data inspection
5. Add appropriate assertions for response validation

## Troubleshooting

### Common Issues:

1. **Authentication Errors**: Check your `.env` file and ensure credentials are correct
2. **Rate Limiting**: Tests may hit API rate limits; consider adding delays between tests
3. **Missing Data**: Some tests may skip if no data exists in your Exercise.com instance
4. **Network Issues**: Ensure your Exercise.com instance is accessible

### Debug Mode:
```bash
pytest -s  # Show print statements
pytest -x  # Stop on first failure
pytest --pdb  # Drop into debugger on failures
```

## Contributing

When adding new tests:
- Follow the existing test structure and naming conventions
- Include comprehensive assertions
- Use the `print_sample_data()` helper for data inspection
- Add appropriate docstrings and comments
- Consider edge cases and error conditions
