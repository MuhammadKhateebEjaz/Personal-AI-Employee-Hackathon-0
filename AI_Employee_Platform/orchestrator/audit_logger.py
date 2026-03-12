import json
from datetime import datetime
from pathlib import Path

LOG_DIR = Path("./vault/Logs")

def log_action(action, target):

    log_file = LOG_DIR / f"{datetime.today().date()}.json"

    entry = {
        "timestamp": datetime.utcnow().isoformat(),
        "action": action,
        "target": target
    }

    if log_file.exists():
        data = json.loads(log_file.read_text())
    else:
        data = []

    data.append(entry)

    log_file.write_text(json.dumps(data, indent=2))