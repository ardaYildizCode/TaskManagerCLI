import json
from pathlib import Path
from platformdirs import user_data_dir

class DataStorage:
    def __init__(self):
        APP_NAME = "Task_Tracker_CLI"
        APP_AUTHOR = "ardaYildizCode"

        data_dir = Path(user_data_dir(APP_NAME, APP_AUTHOR))
        data_dir.mkdir(parents=True, exist_ok=True)

        self.FILE_PATH = data_dir / "data.json"

        if not self.FILE_PATH.exists():
            self.pushData({
                "Tasks" : []
            })

    def pullData(self):
        with open(self.FILE_PATH) as f:
            return json.load(f)

    def pushData(self, data):
        with open(self.FILE_PATH, "w") as f:
            json.dump(data, f, indent=4)