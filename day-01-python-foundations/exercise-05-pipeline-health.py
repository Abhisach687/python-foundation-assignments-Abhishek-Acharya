# Solution done without using functions assuming it was expected to be done that way.

#uncommment the following lines and comment the other variable declarations to test the first condition
# rows_loaded = 9800
# rows_failed = 200
# runtime_minutes = 18  

#uncommment the following lines and comment the other variable declarations to test the second condition
# rows_loaded = 9500
# rows_failed = 500
# runtime_minutes = 15  

#uncommment the following lines and comment the other variable declarations to test the third condition

rows_loaded = 9900
rows_failed = 100
runtime_minutes = 30 

total_rows = rows_loaded + rows_failed
failure_rate = (rows_failed / total_rows) * 100

pipeline_status = ""

if failure_rate <= 2 and runtime_minutes <= 20:
    pipeline_status = "Healthy: Failure rate is at most 2% and runtime is at most 20 minutes."
elif failure_rate <= 5:
    pipeline_status = "Warning: Failure rate is between 2% and 5% or runtime exceeds 20 minutes."
else:
    pipeline_status = "Critical: Failure rate is above 5%"

print(f"Failure rate: {failure_rate:.2f}%")
print(f"{pipeline_status}")    
    