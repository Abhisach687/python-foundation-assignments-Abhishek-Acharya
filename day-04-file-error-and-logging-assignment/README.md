# Day 4: File Handling, Error Handling and Logging

## Topics Covered

- File handling
- Reading and writing text files
- The `with open(...)` statement
- CSV files
- `csv.DictReader`
- JSON files
- `json.load()` and `json.dump()`
- Error handling with `try` and `except`
- `else` and `finally`
- Custom exceptions
- Raising exceptions with `raise`
- `FileNotFoundError`
- Logging
- Logging levels such as `INFO`, `ERROR`, and `CRITICAL`
- `logging.FileHandler`
- Combining file handling, validation, error handling, and logging

## Exercises

1. Line & Word Counter
2. Inventory Value from CSV
3. Filtering a JSON Library Catalog
4. Custom Exception for User Registration
5. Order Pipeline with Logging

## How to Run

Open the notebook:

```bash
jupyter notebook file-handing-error-handling-and-logging-assignment.ipynb
```

Then run the cells in order from top to bottom.

Some exercises create additional files while running, including:

```text
diary.txt
products.csv
library.json
available_books.json
orders.csv
orders_clean.json
orders_pipeline.log
```

These files are used to practice reading, writing, processing, and logging data.

## What I Learned

I learned how to read from and write to files in Python using `with open(...)`. Using the `with` statement makes file handling cleaner because Python automatically closes the file after the operation is complete. I also practiced reading files line by line and processing their contents to calculate values such as the total number of lines and words.

I learned how to work with CSV files using the `csv` module and `csv.DictReader`. I practiced converting values read from CSV files from strings into numeric data types before performing calculations. I also learned how structured data can be read from JSON files using `json.load()` and written back to another JSON file using `json.dump()`.

I practiced error handling using `try` and `except` blocks and learned how custom exceptions can be created by inheriting from Python's `Exception` class. I also learned how to raise an exception manually using `raise` when a value does not meet the required conditions.

I learned how logging can be used to keep track of what happens while a program is running. I practiced using different logging levels such as `INFO`, `ERROR`, and `CRITICAL`, as well as writing log messages to a file using `logging.FileHandler`.

Through the final exercise, I learned how file handling, data validation, exception handling, JSON, CSV, and logging can all be combined in one program. I processed order data from a CSV file, skipped invalid rows, logged successful and unsuccessful operations, saved the valid data into a JSON file, and returned a summary of the processed records.

## Challenges Faced

The order pipeline exercise was the most challenging because it combined almost everything covered in the assignment. I had to read data from a CSV file, validate and convert values, handle invalid rows without stopping the entire program, log the results, save valid records into JSON, and handle a missing input file. It required more careful understanding of the program flow compared to the earlier exercises.

The last excercise i.e order pipeline excercise took me more time to complete than all the other excercises combined. Initally, I had duplicated logs in log file and it took me a while to figure out that I needed to clear the logger handler logger.handlers.clear() method to get rid of duplicated results. 