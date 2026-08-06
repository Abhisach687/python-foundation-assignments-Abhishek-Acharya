# Solution done without using functions assuming it was expected to be done that way.

user_role = "analyst"
is_active = True
requested_dataset = "sales_data" #case 1: Access granted to the requested dataset.

user_role = "outsider"
is_active = True
requested_dataset = "sales_data" #case 2

user_role = "outsider"
is_active = False
requested_dataset = "sales_data" #case 3

user_role = "outsider"
is_active = False
requested_dataset = "salary_data" #case 4

# user_role = "analyst"
# is_active = True
# requested_dataset = "personal_data" #case 5

allowed_roles = ["analyst", "scientist", "engineer"]

restriced_datasets = ["salary_data", "personal_data"]

if user_role in allowed_roles and is_active and requested_dataset not in restriced_datasets:
    print("Access granted to the requested dataset.")

if user_role not in allowed_roles:
    print("Access denied: User role not authorized.")
    
if not is_active:
    print("Access denied: User account is not active.")
    
if requested_dataset in restriced_datasets:
    print("Access denied: Requested dataset is restricted.")