import requests
import os
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("EXERCISE_API_TOKEN")
BASE_URL = os.getenv("BASE_URL")

headers = {
    "Authorization": f"Bearer {TOKEN}",
    "Content-Type": "application/json"
}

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