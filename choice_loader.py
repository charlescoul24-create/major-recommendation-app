# choice_loader.py
# Loads major names and their descriptions from the choices text file.


# Helper check: returns True if a line looks like a comma-separated score row.
def _is_score_line(line: str) -> bool:
    if "," not in line or ":" in line:
        return False
    first_item = line.split(",", 1)[0].strip()
    return first_item != "" and not first_item.startswith("(")


# Reads the choices file and returns a dictionary mapping {major_name: description}.
def load_choices(path: str) -> dict:
    choices = {}

    try:
        with open(path, "r", encoding="utf-8") as file:
            for line_num, raw_line in enumerate(file, start=1):
                line = raw_line.strip()

                # Skip blank lines and comma-separated score lines.
                if not line or _is_score_line(line):
                    continue

                if not line.startswith("(") or ")" not in line:
                    print(f"Warning: skipping line {line_num}, bad format.")
                    continue

                # Split after "(n)" so the item number is not part of the major name.
                text = line.split(")", 1)[1].strip()

                if ":" not in text:
                    print(f"Warning: skipping line {line_num}, bad format.")
                    continue

                name, description = text.split(":", 1)
                name = name.strip()
                description = description.strip()

                if not name:
                    print(f"Warning: skipping line {line_num}, missing name.")
                    continue

                if name in choices:
                    print(f"Warning: duplicate major '{name}' on line {line_num}, overwriting.")

                choices[name] = description

    except FileNotFoundError:
        print(f"Error: could not find the file '{path}'.")
        return None
    except UnicodeDecodeError:
        print(f"Error: '{path}' is not valid UTF-8 text.")
        return None
    except OSError as err:
        print(f"Error: could not read '{path}': {err}")
        return None

    return choices


# Alias matching the original Deliverable 2 function name.
loading_majors = load_choices
