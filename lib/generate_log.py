
from datetime import datetime
import os
import sys

# Make the lib directory available for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def generate_log(data):
    # STEP 1: Validate input
    if not isinstance(data, list):
        raise ValueError("Input must be a list")

    # STEP 2: Generate filename with today's date
    today = datetime.now().strftime("%Y%m%d")
    filename = f"log_{today}.txt"

    # STEP 3: Write log entries to the file
    with open(filename, "w") as file:
        for entry in data:
            file.write(f"{entry}\n")

    # STEP 4: Print confirmation message
    print(f"Log file '{filename}' created successfully.")

    # STEP 5: Return filename
    return filename
