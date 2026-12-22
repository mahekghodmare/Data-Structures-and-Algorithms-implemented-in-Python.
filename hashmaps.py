employee_data = {
    101:"Alice",
    102:"Bob",
    103:"Charlie",
}
print(f"Employee Data: {employee_data}")
employee_name = employee_data.get(102)
print(f"Employee with ID 102: {employee_name}")
