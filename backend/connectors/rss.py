import requests
import json
import xml.etree.ElementTree as ET

def poll_rss(feed_url="http://rss.cnn.com/rss/edition.rss", api_url="http://localhost:8000/events"):
    print(f"Polling RSS: {feed_url}...")
    try:
        response = requests.get(feed_url)
        if response.status_code == 200:
            root = ET.fromstring(response.content)
            # Find the first item as a mock
            for item in root.findall('./channel/item')[:1]:
                title = item.find('title').text if item.find('title') is not None else "No Title"
                link = item.find('link').text if item.find('link') is not None else ""
                description = item.find('description').text if item.find('description') is not None else ""

                event_data = {
                    "source": "RSS",
                    "title": title,
                    "body": description[:200], # Trucate
                    "url": link,
                    "categories": ["news"],
                    "confidence": 0.9
                }
                res = requests.post(api_url, json=event_data)
                if res.status_code == 200:
                    print("Successfully pushed RSS event.")
                else:
                    print(f"Failed to push RSS event: {res.status_code}")
    except Exception as e:
        print(f"Error polling RSS: {e}")

if __name__ == "__main__":
    poll_rss()