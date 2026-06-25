import requests
import json

def poll_acled(api_url="http://localhost:8000/events"):
    # This is a mock ACLED poller. Real ACLED requires registration/API key
    print("Polling ACLED...")
    try:
        # Mock ACLED event
        event_data = {
            "source": "ACLED",
            "title": "Armed conflict reported",
            "body": "Reports of clashes in the border region.",
            "url": "https://acleddata.com/example",
            "categories": ["military", "violence"],
            "location": {"lat": 24.0, "lon": 91.0},
            "confidence": 0.95
        }
        response = requests.post(api_url, json=event_data)
        if response.status_code == 200:
            print("Successfully pushed ACLED event.")
        else:
            print(f"Failed to push ACLED event: {response.status_code}")
    except Exception as e:
        print(f"Error polling ACLED: {e}")

if __name__ == "__main__":
    poll_acled()