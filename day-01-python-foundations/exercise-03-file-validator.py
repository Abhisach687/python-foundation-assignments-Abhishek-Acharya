file_name = input("Enter the file name: ")
file_name = file_name.strip().lower()

if file_name.endswith(".csv") or file_name.endswith(".json") or file_name.endswith(".parquet"):
    print("The file name is valid.")
else:
    print("Invalid file name. Please provide a filename with a valid extension (.csv, .json, .parquet).")
    