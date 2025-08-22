import requests
import os
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("EXERCISE_API_TOKEN")
BASE_URL = os.getenv("BASE_URL")
EMAIL = os.getenv("EXERCISE_API_EMAIL")
PASSWORD = os.getenv("EXERCISE_API_PASSWORD")

headers = {
    "Authorization": f"Bearer {TOKEN}",
    "Content-Type": "application/json"
}

login_payload = {
    "email": EMAIL,
    "password": PASSWORD
}

login_url = f"{BASE_URL}/api/v4/users/sign_in"
login_response = requests.post(login_url, json=login_payload)

if login_response.status_code == 200:
    auth_data = login_response.json()
    token = auth_data.get("token")  # Adjust key if token is nested
    print(f"[OK] Logged in. Token: {token}")
else:
    print(f"[NO] Login failed: {login_response.status_code} - {login_response.text}")


endpoint = f"{BASE_URL}/api/v4/calendar"
response = requests.get(endpoint, headers=headers)

if response.status_code == 200:
    calendar_items = response.json()

    # Filter for 'schedule' objects
    schedules = [item for item in calendar_items if item.get("object_type") == "schedule"]

    print(f"Found {len(schedules)} schedule objects. Showing up to 5:\n")

    for i, sched in enumerate(schedules[:5]):
        print(f"Schedule #{i+1}")
        print(f"  ID: {sched.get('object_id')}")
        print(f"  Text: {sched.get('text')}")
        print(f"  Start: {sched.get('start_time')}")
        print(f"  End: {sched.get('end_time')}")
        print(f"  Data keys: {list(sched.get('data', {}).keys())}")
        print("-" * 40)
else:
    print(f"Error {response.status_code}: {response.text}")
    
###

# Define the exercise payload
exercise_payload = {
    "exercise": {
        "archived_at": 0,
        "default_notes": "Focus on form and tempo",
        "difficulty_level_id": "beginner",
        "trainer_id": 12345,
        "name": "Bodyweight Squat",
        "primary_muscle_group_id": 1,
        "tag_list": "legs, strength",
        "video_url": "https://example.com/squat.mp4",
        "video_id": 67890,
        "weight": False,
        "reps": True,
        "time": False,
        "distance": False,
        "approved": True,
        "thumbnail_id": 111,
        "force_type": "push",
        "mechanics_type": "compound",
        "description": "A foundational lower-body exercise targeting quads and glutes.",
        "steps_header_text": "Steps to perform:",
        "sub_trainer_id": 0,
        "distance_measurement": "",
        "each_side": False,
        "tempo": 3,
        "assets": ""
    }
}

# POST request to create the exercise
create_url = f"{BASE_URL}/api/v4/exercises/"
create_response = requests.post(create_url, headers=headers, json=exercise_payload)

if create_response.status_code == 200:
    exercise_data = create_response.json()
    exercise_id = exercise_data.get("id")
    print(f"[OK] Exercise created with ID: {exercise_id}")
else:
    print(f"[NO] Failed to create exercise: {create_response.status_code} - {create_response.text}")