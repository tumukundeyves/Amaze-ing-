import sys


REQUIRED_KEYS = {"WIDTH", "HEIGHT", "ENTRY", "EXIT", "OUTPUT_FILE", "PERFECT"}


def parse_config(filepath: str) -> dict:
    config: dict = {}

    try:
        with open(filepath, "r") as f:
            for line_number, line in enumerate(f, start=1):
                line = line.strip()
                # Skip empty lines and comments
                if not line or line.startswith("#"):
                    continue
                if "=" not in line:
                    print(
                        f"Warning: line {line_number} is malformed"
                        f" and was skipped: '{line}'"
                    )
                    continue
                key, _, value = line.partition("=")
                config[key.strip()] = value.strip()
    except FileNotFoundError:
        print(f"Error: configuration file '{filepath}' not found.")
        sys.exit(1)

    # Check all mandatory keys are present
    missing = REQUIRED_KEYS - config.keys()
    if missing:
        print(
            f"Error: missing mandatory key(s) in config:"
            f" {', '.join(sorted(missing))}"
        )
        sys.exit(1)

    return _cast_config(config)


def _parse_coords(value: str, key: str) -> tuple[int, int]:
    parts = value.split(",")
    if len(parts) != 2:
        print(f"Error: '{key}' must be in 'x,y' format, got '{value}'")
        sys.exit(1)
    try:
        return (int(parts[0].strip()), int(parts[1].strip()))
    except ValueError:
        print(
            f"Error: '{key}' coordinates must be integers, got '{value}'"
        )
        sys.exit(1)


def _cast_config(raw: dict) -> dict:
    config: dict = {}

    try:
        config["WIDTH"] = int(raw["WIDTH"])
        config["HEIGHT"] = int(raw["HEIGHT"])
    except ValueError:
        print("Error: WIDTH and HEIGHT must be integers.")
        sys.exit(1)

    if config["WIDTH"] <= 0 or config["HEIGHT"] <= 0:
        print("Width and height should be greater than 0.")
        sys.exit(1)

    config["ENTRY"] = _parse_coords(raw["ENTRY"], "ENTRY")
    config["EXIT"] = _parse_coords(raw["EXIT"], "EXIT")

    entry_x, entry_y = config["ENTRY"]
    exit_x, exit_y = config["EXIT"]
    if (entry_x >= config["WIDTH"] or entry_y >= config["HEIGHT"]
            or entry_x < 0 or entry_y < 0):
        print("Starting point out of range")
        sys.exit(1)
    elif (exit_x >= config["WIDTH"] or exit_y >= config["HEIGHT"]
            or exit_x < 0 or exit_y < 0):
        print("Exit point out of range")
        sys.exit(1)
    if entry_x == exit_x and entry_y == exit_y:
        print("Exit and entry can't be in the same place.")
        sys.exit(1)

    config["OUTPUT_FILE"] = raw["OUTPUT_FILE"]

    perfect_val = raw["PERFECT"].strip().lower()
    if perfect_val not in ("true", "false"):
        print(
            f"Error: PERFECT must be 'True' or 'False',"
            f" got '{raw['PERFECT']}'"
        )
        sys.exit(1)
    config["PERFECT"] = perfect_val == "true"

    # Optional: SEED
    if "SEED" in raw:
        try:
            config["SEED"] = int(raw["SEED"])
        except ValueError:
            print(
                f"Warning: SEED '{raw['SEED']}' is not a valid integer;"
                " ignoring."
            )
            config["SEED"] = None
    else:
        config["SEED"] = None

    return config
