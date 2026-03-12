from pathlib import Path
from datetime import datetime

VAULT = Path("./vault")

def generate_plan(task_file):

    plans = VAULT / "Plans"

    plan_name = f"PLAN_{task_file.stem}.md"

    content = f"""
---
created: {datetime.utcnow()}
status: pending
---

# Task Plan

Source: {task_file.name}

## Steps

- Analyze request
- Generate response
- Check approval rules
- Execute action if approved
"""

    (plans / plan_name).write_text(content)