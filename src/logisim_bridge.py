
from pathlib import Path

# Locate the Logisim truth table
PROJECT_FOLDER = Path(__file__).resolve().parent.parent
TRUTH_TABLE_FILE = PROJECT_FOLDER / "Priority_Selection.txt"


def load_truth_table():
    lookup = {}

    if not TRUTH_TABLE_FILE.exists():
        raise FileNotFoundError(
            f"Truth table not found: {TRUTH_TABLE_FILE}"
        )

    with open(
        TRUTH_TABLE_FILE,
        "r",
        encoding="utf-8",
        errors="replace"
    ) as file:

        for line in file:
            line = line.strip()

            if not line or line.startswith("#") or "|" not in line:
                continue

            inputs, outputs = line.split("|", 1)

            input_values = inputs.split()
            output_values = outputs.split()

            # Skip the heading row
            if input_values[0] == "E_N":
                continue

            lookup[tuple(input_values)] = output_values

    return lookup


if __name__ == "__main__":
    try:
        table = load_truth_table()

        print("Logisim truth table loaded successfully!")
        print("Total combinations:", len(table))

        # Test: North=1, South=3, East=2, West=1
        test_inputs = (
            "0", "0", "0", "0",
            "01", "11", "10", "01"
        )

        result = table.get(test_inputs)

        if result:
            print("\nTest successful!")
            print("Input combination:", test_inputs)
            print("Logisim outputs:", result)
        else:
            print("\nInput combination not found!")

    except (FileNotFoundError, OSError) as error:
        print("Error:", error)
