import json
from pathlib import Path

# Always store data next to this file, no matter where you run the program from
DEFAULT_FILE = Path(__file__).parent / 'data' / 'students.json'


class JsonStorage:
    def __init__(self, file_path=DEFAULT_FILE):
        self.file_path = Path(file_path)
        self.file_path.parent.mkdir(parents=True, exist_ok=True)

    def load(self):
        if not self.file_path.exists():
            return []
        try:
            with open(self.file_path, 'r', encoding='utf-8') as file:
                return json.load(file)
        except json.JSONDecodeError:
            print('Warning: data file is damaged, starting with an empty list.')
            return []

    def save(self, records):
        with open(self.file_path, 'w', encoding='utf-8') as file:
            json.dump(records, file, indent=4)


    