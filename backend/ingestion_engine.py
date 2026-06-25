import time
import schedule
from connectors.gdelt import poll_gdelt
from connectors.rss import poll_rss
from connectors.acled import poll_acled

def run_all():
    print("Running all connectors...")
    poll_gdelt()
    poll_rss()
    poll_acled()

if __name__ == "__main__":
    print("Starting ingestion engine...")
    # Run once initially
    run_all()

    # Schedule to run every 15 minutes
    schedule.every(15).minutes.do(run_all)

    # Keep running
    while True:
        schedule.run_pending()
        time.sleep(1)