import time
from auto_reply import process_replies

while True:
    print("🔄 Checking for replies...")
    process_replies()
    time.sleep(60)  # check every 60 seconds