total_rows = 2000
missing_rows = 120
duplicate_rows = 30

total_number_of_problematic_rows = missing_rows + duplicate_rows

percentage_of_problematic_rows = (total_number_of_problematic_rows / total_rows) * 100

final_classification = ""

if percentage_of_problematic_rows <= 2:
    final_classification = "Excellent"
elif percentage_of_problematic_rows <= 5:
    final_classification = "Acceptable"
else:
    final_classification = "Needs Cleaning"
    
print(f"Total rows: {total_rows}")
print(f"Problematic rows: {total_number_of_problematic_rows}")
print(f"Problem percentage: {percentage_of_problematic_rows:.2f}%")
print(f"Final classification: {final_classification}")