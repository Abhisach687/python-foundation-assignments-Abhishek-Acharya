monthly_sales = [85000, 120000, 95000, 140000, 75000, 160000]

# A sorted list from highest to lowest
sorted_sales_descending = sorted(monthly_sales, reverse=True)

print("Monthly sales sorted from highest to lowest:", sorted_sales_descending)

# A list containing only values above 100000
value_above_100k = [value for value in monthly_sales if value > 100000]
print("Sales above 100,000:", value_above_100k)

# A list where each amount has 13% tax added
monthly_sales_with_13_percent_tax = [int(value + (13/100 * value)) for value in monthly_sales]
print("Sales with 13% tax:", monthly_sales_with_13_percent_tax)

# The total sales amount
total_sales = sum(monthly_sales)
print("Total sales amount:", total_sales)

#The average sales amount
average_sales = total_sales / len(monthly_sales)
print("Average sales amount:", int(average_sales))