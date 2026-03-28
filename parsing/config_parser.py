
class ConfigParser:
    def __init__(self, config_file: str) -> None:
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
            raise ValueError("Invalid configuration format. "
                             "Expected 'KEY=VALUE'.")
        key, value = line.split("=", 1)
        return key.strip(), value.strip()

    def load_config(self) -> dict | None:
        try:
            with open(self.config_file, "r") as file:
                config = {}
                for line in file:
                    cleaned_line = self.clean_line(line)
                    if cleaned_line is None:
                        continue

                    key, value = self.split_key_value(cleaned_line)

                    if key in config:
                        raise ValueError(f"Duplicate key: {key}")

                    config[key] = value

                return config

        except FileNotFoundError:
            print("Configuration file not found.")
            return None
        except Exception as e:
            print(f"Error reading config: {e}")
            return None

    def validate_config(self, config: dict) -> dict:
        validated = {}

        for key, value in config.items():
            if key in ["WIDTH", "HEIGHT"]:
                if not value.isdigit() or int(value) <= 0:
                    raise ValueError(f"{key} must be a positive integer")
                validated[key] = int(value)

            elif key in ["ENTRY", "EXIT"]:
                if not value.replace(",", "").isdigit():
                    raise ValueError(f"{key} must be in format x,y")

                x, y = value.split(",")
                x = int(x.strip())
                y = int(y.strip())

                if x < 0 or y < 0:
                    raise ValueError(f"{key} must be non-negative")

                validated[key] = (x, y)

            elif key == "OUTPUT_FILE":
                if not value.endswith(".txt"):
                    raise ValueError("OUTPUT_FILE must end with .txt")
                validated[key] = value

            elif key == "PERFECT":
                if value not in ["True", "False"]:
                    raise ValueError("PERFECT must be True or False")
                validated[key] = (value == "True")

        required = ["WIDTH", "HEIGHT", "ENTRY", "EXIT", "OUTPUT_FILE"]

        for key in required:
            if key not in validated:
                raise KeyError(f"Missing required key: {key}")

        return validated

    def parse(self) -> dict:
        config = self.load_config()

        if config is None:
            exit(1)

        try:
            return self.validate_config(config)
        except (KeyError, ValueError) as e:
            print(f"Configuration validation error: {e}")
            exit(1)


if __name__ == "__main__":
    import sys

    if len(sys.argv) != 2:
        print("Usage: python3 config_parser.py <config_file>")
        exit(1)

    parser = ConfigParser(sys.argv[1])
    config = parser.parse()
    print(config)
