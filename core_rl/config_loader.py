# core_rl/config_loader.py
import yaml

def load_config(path:str) -> dict :
    with open(file=path, mode="r") as f:
        config = yaml.safe_load(f)
        return config
    