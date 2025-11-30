import yaml
import json
from pathlib import Path
from typing import Any, Dict

class ConfigParser:
    def __init__(self, config_path: str):
        self.config_path = Path(config_path)
        if not self.config_path.exists():
            raise FileNotFoundError(f"Config file {config_path} not found")

        # Determine file type and load
        if self.config_path.suffix.lower() in ['.yaml', '.yml']:
            self.config = self._load_yaml()
        elif self.config_path.suffix.lower() == '.json':
            self.config = self._load_json()
        else:
            raise ValueError("Config file must be .yaml, .yml, or .json")

    def _load_yaml(self) -> Dict[str, Any]:
        with open(self.config_path, 'r') as f:
            return yaml.safe_load(f)

    def _load_json(self) -> Dict[str, Any]:
        with open(self.config_path, 'r') as f:
            return json.load(f)

    def get_database_config(self) -> Dict[str, Any]:
        return self.config.get('database', {})

    def get_file_configs(self) -> list:
        return self.config.get('files', [])

    def get_chunk_size(self) -> int:
        return self.config.get('etl', {}).get('chunk_size', 100000)
