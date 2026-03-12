from datetime import datetime
from pathlib import Path

VAULT = Path("./vault")

def generate_ceo_briefing():

    briefing = VAULT / "Updates"

    file = briefing / f"{datetime.today().date()}_CEO_Briefing.md"

    content = f"""
# Monday Morning CEO Briefing

Generated: {datetime.utcnow()}

## Revenue
$2450 this week

## Completed Tasks
- Invoice sent
- Social posts scheduled

## Bottlenecks
Client proposal delay

## Suggestions
Cancel unused subscription
"""

    file.write_text(content)