# Import Python's built-in CSV module.
# This helps us correctly read CSV (Comma-Separated Values) files.
import csv


# Open the OFAC SDN CSV file.
#
# "data/sdn.csv" = the location of our downloaded OFAC file.
# "r" = read mode. We only want to read the file, not modify it.
# encoding="utf-8-sig" = read the text using UTF-8 and handle
# a possible BOM (Byte Order Mark) at the beginning of the file.
#
# "as file" gives us a variable called "file" that represents
# the opened sdn.csv file.

# Open the downloaded file in read mode.
# "with" automatically closes the file when we finish.
# "utf-8-sig" handles UTF-8 text and a possible byte order mark.
# newline="" lets the CSV reader handle line endings.
with open("data/sdn.csv", "r", encoding="utf-8-sig", newline="") as file:

    # Read each CSV row as a list of values.
    reader = csv.reader(file)

    # Loop through the rows.
    # "number" counts from 0, and "row" contains the row's values.
    for number, row in enumerate(reader):

        # The first column is at position 0.
        record_id = row[0]

        # The second column is at position 1.
        name = row[1]

        # Display the ID and name.
        print("Record ID:", record_id)
        print("Name:", name)
        print("--------------------")

        # Stop after the first five records.
        # Position 4 is the fifth record because counting starts at 0.
        if number == 4:
            break