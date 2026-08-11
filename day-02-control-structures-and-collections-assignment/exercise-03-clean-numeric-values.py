raw_values = [100, None, 250, "invalid", 300, None, 450]

valid_values = []


# Solution: Using for loop, isinstance() and continue statement
for value in raw_values:
    if not isinstance(value, int):
        continue

    valid_values.append(value)

print(valid_values)

#Solution: Using list comprehension and isinstance()
valid_values_using_list_comprehension = [value for value in raw_values if isinstance(value, int)]
print(valid_values_using_list_comprehension)