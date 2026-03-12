from pathlib import Path

def check_approval(vault_path):

    approved_folder = Path(vault_path) / "Approved"

    for file in approved_folder.glob("*.md"):

        print(f"Executing approved action → {file.name}")