import yaml

with open("src/core/config.yml") as config_file:
    config: dict = yaml.safe_load(config_file)
