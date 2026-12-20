"""
Customer file merge
Author: Chelsea Gallagher

Geraldine's Landscaping Service and Gerald's Landscaping Service are
merging their businesses. This program merges their two customer files
into one file. Each record holds a customer ID, last name, city and
balance. Both input files are sorted by customer ID, and the merged
file keeps that order. It follows the same modules I planned in pseudocode:
housekeeping, readGeraldine, readGerald, checkEnd, mergeRecords and
finishUp.
"""

import csv

# HIGH_ID - larger than any real customer ID; a file that has run out
# of records gets this ID so the other file always wins the comparison
HIGH_ID = 99999


def read_record(reader):
    """Read the next record from a file.

    Returns a list of [customer ID, last name, city, balance].
    If the file is out of records (eof), the ID is set to HIGH_ID.
    """
    for row in reader:
        # Skip any blank lines in the file
        if row:
            # strip() removes extra spaces, such as "Smith " in Gerald's file
            return [int(row[0]), row[1].strip(), row[2].strip(), float(row[3])]
    return [HIGH_ID, "", "", 0]


def merge_files(geraldine_path, gerald_path, merged_path):
    """Merge the two sorted customer files into one sorted file.

    Returns the number of records written to the merged file.
    """
    # housekeeping() - open the three files and read the first records
    with open(geraldine_path, newline="") as geraldine_file, \
         open(gerald_path, newline="") as gerald_file, \
         open(merged_path, "w", newline="") as merged_file:

        geraldine_reader = csv.reader(geraldine_file)
        gerald_reader = csv.reader(gerald_file)
        merged_writer = csv.writer(merged_file)

        geraldine = read_record(geraldine_reader)   # readGeraldine()
        gerald = read_record(gerald_reader)         # readGerald()
        record_count = 0

        # checkEnd() - the loop runs until both IDs equal HIGH_ID
        while not (geraldine[0] == HIGH_ID and gerald[0] == HIGH_ID):
            # mergeRecords() - write the record with the smaller ID first;
            # if the IDs match, Geraldine's record is written first
            if geraldine[0] <= gerald[0]:
                merged_writer.writerow(format_record(geraldine))
                geraldine = read_record(geraldine_reader)
            else:
                merged_writer.writerow(format_record(gerald))
                gerald = read_record(gerald_reader)
            record_count = record_count + 1

    # finishUp() - the "with" block above closes all three files
    return record_count


def format_record(record):
    """Turn a record back into text for the output file.

    Whole-dollar balances are written without ".0" (1500, not 1500.0).
    """
    balance = record[3]
    if balance == int(balance):
        balance = int(balance)
    return [record[0], record[1], record[2], balance]


def main():
    count = merge_files("Geraldines Businesses.csv",
                        "Geralds Businesses.csv",
                        "Merged Customers.csv")
    print("Merge complete. Records written:", count)
    # Display the merged file so the result can be checked
    with open("Merged Customers.csv") as merged_file:
        print(merged_file.read(), end="")


if __name__ == "__main__":
    main()
