
from pathlib import Path
from orchestrator.planner_engine import generate_plan

def route_task(task_file):

    task_type = task_file.parent.name

    if task_type == "email":
        generate_plan(task_file)

    elif task_type == "whatsapp":
        generate_plan(task_file)

    elif task_type == "finance":
        generate_plan(task_file)