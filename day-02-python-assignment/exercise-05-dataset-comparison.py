dataset_a = {
    "customer",
    "sales",
    "product",
    "employee"
}

dataset_b = {
    "sales",
    "product",
    "supplier",
    "inventory"
}

# All unique dataset names
unique_datasets = dataset_a.union(dataset_b)
print("All unique dataset names:", unique_datasets)

# Datasets found in both groups
common_datasets = dataset_a.intersection(dataset_b)
print("Datasets found in both groups:", common_datasets)

# Datasets only in dataset_a
datasets_only_in_a = dataset_a.difference(dataset_b)
print("Datasets only in dataset_a:", datasets_only_in_a)

# Datasets only in dataset_b
datasets_only_in_b = dataset_b.difference(dataset_a)
print("Datasets only in dataset_b:", datasets_only_in_b)