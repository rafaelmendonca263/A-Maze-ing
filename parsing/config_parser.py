class ConfigParser():
    def __init__(self, config_file: str = "config.txt") -> None:
        self.config_file = config_file

    def clean_line(self, line: str) -> str | None:
        line = line.strip()
        if "#" in line:
            if line.startswith("#") or line == "":
                return None
            line = line.split("#", 1)[0].strip()
        return line

    def split_key_value(self, line: str) -> tuple[str, str]:
        if "=" not in line:
            raise ValueError("Invalid configuration "
                             "format. Expected 'KEY=VALUE'.")
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip()
        return key, value

    def load_config(self, config_file: str = "config.txt") -> dict | None:
        try:
            with open(config_file, "r") as file:
                config = {}
                for line in file:
                    cleaned_line = self.clean_line(line)
                    if cleaned_line is not None:
                        try:
                            key, value = self.split_key_value(cleaned_line)
                            if key in config:
                                raise ValueError(f"Duplicate key: {key}")
                            config[key] = value
                        except (KeyError, ValueError) as e:
                            print(f"Configuration error: {e}")
                            return None
                return config
        except FileNotFoundError:
            print("Configuration file not found.")
            return None
        except Exception as e:
            print(f"An error occurred while reading the configuration: {e}")
            return None

    def Validate_config(self, config: dict) -> dict:
        validated_config = {}
        for key, value in config.items():
            if key is None or key == "":
                raise KeyError("Invalid value provided.")

            elif key == "WIDTH" or key == "HEIGHT":
                if not value.isdigit():
                    raise ValueError("Value must be a digit.")
                if int(value) <= 0:
                    raise ValueError("Value must be greater than zero.")
                validated_config[key] = int(value)

            elif key == "ENTRY" or key == "EXIT":
                if not value.replace(",", "").isdigit():
                    raise ValueError("Value must be a coordenates "
                                     "(ex: 5,10).")
                else:
                    x, y = value.split(",")
                    x = x.strip()
                    y = y.strip()
                    if int(x) < 0 or int(y) < 0:
                        raise ValueError("Coordinates must be "
                                         "non-negative.")
                    validated_config[key] = (int(x), int(y))

            elif key == "OUTPUT_FILE":
                if not value.endswith(".txt"):
                    raise FileNotFoundError("Output file must have "
                                            "a .txt extension.")
                validated_config[key] = value
            elif key == "PERFECT":
                if value not in ["True", "False"]:
                    raise ValueError("PERFECT must be either "
                                     "'True' or 'False'.")
                if value == "True":
                    validated_config[key] = True
                else:
                    validated_config[key] = False

        for key in ["WIDTH", "HEIGHT", "ENTRY", "EXIT", "OUTPUT_FILE"]:
            if key not in validated_config:
                raise KeyError(f"Missing required key '{key}' in "
                               "configuration.")
        return validated_config


def parser():
    config_parser = ConfigParser(open("config.txt"))
    config_info = config_parser.load_config()
    if config_info is not None:
        try:
            validated_config = config_parser.Validate_config(config_info)
            return validated_config
        except (KeyError, ValueError, FileNotFoundError) as e:
            print(f"Configuration validation error: {e}")
            exit(1)


if __name__ == "__main__":
    validated_config = parser()
    print(validated_config)
