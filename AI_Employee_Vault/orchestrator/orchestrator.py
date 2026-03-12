import os
from pathlib import Path

VAULT = Path(os.getenv("VAULT_PATH", "./vault"))

NEEDS_ACTION = VAULT / "Needs_Action"
PLANS = VAULT / "Plans"
APPROVED = VAULT / "Approved"
DONE = VAULT / "Done"

def process_tasks():

    for file in NEEDS_ACTION.glob("*.md"):

        plan_file = PLANS / f"PLAN_{file.stem}.md"

        if not plan_file.exists():

            content = f"""
# Auto Generated Plan

Task Source: {file.name}

## Steps
- Analyze task
- Generate solution plan
- If action is sensitive → create approval request

Status: pending_approval
"""

            plan_file.write_text(content)

if __name__ == "__main__":
    process_tasks()