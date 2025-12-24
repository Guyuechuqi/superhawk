from pathlib import Path
import yaml

from config.path import CONFIG_PATH


def read_yaml(file):
    root_path = Path(__file__).parent.parent
    yaml_path = root_path / 'data' / file

    with open(yaml_path, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)

def write_yaml(file, data):
    root_path = Path(__file__).parent.parent
    yaml_path = root_path / 'data' / file

    with open(yaml_path, 'w', encoding='utf-8') as f:
        yaml.safe_dump(data, f)

def read_config():
    path = CONFIG_PATH / 'config.yaml'
    with open(path, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)