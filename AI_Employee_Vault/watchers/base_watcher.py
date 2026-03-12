import time
import logging
from pathlib import Path
from abc import ABC, abstractmethod

class BaseWatcher(ABC):

    def __init__(self, vault_path, check_interval=60):
        self.vault_path = Path(vault_path)
        self.needs_action = self.vault_path / "Needs_Action"
        self.check_interval = check_interval
        self.logger = logging.getLogger(self.__class__.__name__)

    @abstractmethod
    def check_for_updates(self):
        pass

    @abstractmethod
    def create_action_file(self, item):
        pass

    def run(self):
        self.logger.info(f"Starting {self.__class__.__name__}")

        while True:
            try:
                items = self.check_for_updates()

                for item in items:
                    self.create_action_file(item)

            except Exception as e:
                self.logger.error(str(e))

            time.sleep(self.check_interval)