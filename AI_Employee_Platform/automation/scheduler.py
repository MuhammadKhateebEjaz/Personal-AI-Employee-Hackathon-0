# import schedule
# import time
# from orchestrator.ceo_briefing_generator import generate_ceo_briefing

# schedule.every().monday.at("07:00").do(generate_ceo_briefing)

# while True:
#     schedule.run_pending()
#     time.sleep(60)


# automation/scheduler.py

class Scheduler:
    def __init__(self):
        print("[INFO] Scheduler initialized")

    def run(self):
        print("[INFO] Scheduler running tasks...")