import data_storage; storage = data_storage.DataStorage()
import argparse
from time import time

class TaskManager:
    def __init__(self) -> None:
        self.data = storage.pullData()
        self.data.setdefault("Tasks", {})

    def add_task(self, task: str):
        if task in self.data["Tasks"]:
            raise KeyError(f"Task '{task}' already exists.")
        self.data["Tasks"][task] = "Not Done"

    def update_task(self, task: str, status: str):
        if task not in self.data["Tasks"]:
            raise KeyError(f"Task '{task}' not found.")
        self.data["Tasks"][task] = status

    def delete_task(self, task: str):
        if task not in self.data["Tasks"]:
            raise KeyError(f"Task '{task}' not found.")
        del self.data["Tasks"][task]

    def list_tasks(self, filter: str | None = None):
        if filter is None:
            print(self.data["Tasks"])
        else:
            return {t: s for t, s in self.data["Tasks"].items() if s == filter}

def main():
    manager = TaskManager()
    manager.add_task("Finish the project")
    manager.update_task("Finish the project", "Done")
    manager.list_tasks()
    
    
if __name__ == "__main__":
    main()