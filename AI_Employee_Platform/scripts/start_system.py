# import subprocess

# services = [
#     "python watchers/gmail_watcher.py",
#     "python watchers/whatsapp_watcher.py",
#     "python automation/scheduler.py",
#     "python automation/watchdog.py"
# ]

# for service in services:
#     subprocess.Popen(service.split())


import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
# scripts/start_system.py
import time
from watchers.gmail_watcher import GmailWatcher
from watchers.whatsapp_watcher import WhatsAppWatcher
from automation.scheduler import Scheduler
from automation.watchdog import Watchdog

def main():
    print("[SYSTEM] Starting Personal AI Employee Platinum System... 🚀\n")

    # Initialize Watchers
    gmail_watcher = GmailWatcher()
    whatsapp_watcher = WhatsAppWatcher()

    # Initialize Automation
    scheduler = Scheduler()
    watchdog = Watchdog()

    # Start all components
    gmail_watcher.start()
    whatsapp_watcher.start()
    scheduler.run()
    watchdog.monitor()

    print("\n[SYSTEM] All components started successfully!")

    try:
        # Keep the system running
        while True:
            time.sleep(10)
    except KeyboardInterrupt:
        print("\n[SYSTEM] Shutting down gracefully... Bye! 👋")

if __name__ == "__main__":
    main()