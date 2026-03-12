from pathlib import Path
from orchestrator.task_router import route_task
from orchestrator.audit_logger import log_action

VAULT = Path("./vault")

def process_needs_action():

    needs_action = VAULT / "Needs_Action"

    for file in needs_action.rglob("*.md"):

        route_task(file)

        log_action(
            action="task_processed",
            target=str(file)
        )

if __name__ == "__main__":
    process_needs_action()