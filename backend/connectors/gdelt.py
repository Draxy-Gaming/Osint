import requests
import json
import os
import time

def poll_gdelt(api_url="http://localhost:8000/events"):
    # This is a mock or simplified GDELT poller
    # In reality, you would download GDELT CSV/JSON master files and parse them
    print("Polling GDELT...")
    try:
        # Simulating finding an event
        event_data = {
            "source": "GDELT",
            "title": "Protest detected in Dhaka",
            "body": "A large gathering was reported near the parliament building.",
            "url": "https://gdeltproject.org/example",
            "categories": ["politics", "violence"],
            "entities": ["Dhaka", "Parliament"],
            "location": {"lat": 23.7638, "lon": 90.3785},
            "confidence": 0.8
        }
        response = requests.post(api_url, json=event_data)
        if response.status_code == 200:
            print("Successfully pushed GDELT event.")
        else:
            print(f"Failed to push GDELT event: {response.status_code}")
    except Exception as e:
        print(f"Error polling GDELT: {e}")

if __name__ == "__main__":
    poll_gdelt()