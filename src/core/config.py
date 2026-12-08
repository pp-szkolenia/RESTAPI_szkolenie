import yaml

with open("src/core/config.yml", encoding="utf-8") as config_file:
    config: dict = yaml.safe_load(config_file)
