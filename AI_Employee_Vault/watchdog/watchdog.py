import subprocess
import time

PROCESSES = {
    "orchestrator": "python orchestrator/orchestrator.py"
}

def start_process(cmd):
    return subprocess.Popen(cmd.split())

def monitor():

    pids = {}

    for name, cmd in PROCESSES.items():
        pids[name] = start_process(cmd)

    while True:
        for name, proc in pids.items():
            if proc.poll() is not None:
                print(f"{name} restarted")
                pids[name] = start_process(PROCESSES[name])

        time.sleep(60)

if __name__ == "__main__":
    monitor()