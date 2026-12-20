# Python Practice

Python programs I wrote while learning programming logic in Computing Logic (SDEV 120) at Ivy Tech Community College, Fall 2026. I planned each one with flowcharts or pseudocode first, then wrote and tested the code.

## Programs

| File | What it does | Concepts |
|------|--------------|----------|
| `hello_world.py` | My first Python program | `print`, comments |
| `raining_cats_and_dogs.py` | Builds a sentence out of variables | Variables, string joining |
| `greater_than.py` | Compares two numbers with a function | Functions, `if`/`else`, return values |
| `even_or_odd.py` | Goes through a list of 15 numbers and says if each is even or odd | Lists, `for` loops, the `%` operator |
| `merge_customers.py` | Merges two sorted customer files from two landscaping businesses into one sorted file | Functions, file input/output, CSV, `while` loops, sentinel values |

## The customer merge program

This is the biggest one. Two businesses are merging, and each has a customer file sorted by customer ID. The program reads one record at a time from each file, always writes the record with the smaller ID next, and keeps going until both files run out. When one file ends first, its ID is set to a "high value" (99999) so the other file finishes cleanly. It also trims stray spaces in names and writes whole-dollar balances without decimals.

The two `.csv` files are small sample customer lists so you can run it:

```
python3 merge_customers.py
```

It creates `Merged Customers.csv` and prints the result.

## Running the others

```
python3 even_or_odd.py
```

All programs use Python 3 and only the standard library.

---
Chelsea Gallagher · Software Development student, Ivy Tech Community College
