# Solution - Extra Exercise 22_02 - try/except / CSV Data Parser

raw_data = [
    "Alice, 30, 55000.00, true",
    "Bob, 17, 42000.00, false",
    "Carol, 45, -100.00, true",
    "Dave, twenty, 60000.00, true",
    "Eve, 28, 72000.00, yes",
    "Frank, 55, 48000.50, false",
    "Grace, 33, 91000.00, TRUE",
    "Hank, 71, 30000.00, true",
    "Iris",
]


def parse_employee(row_string):
    parts = row_string.split(",")
    if len(parts) != 4:
        raise ValueError(f"Expected 4 fields, got {len(parts)}")

    name       = parts[0].strip()
    age_str    = parts[1].strip()
    salary_str = parts[2].strip()
    active_str = parts[3].strip()

    # Convert age
    try:
        age = int(age_str)
    except ValueError:
        raise ValueError(f"Age '{age_str}' is not a whole number")
    if not (18 <= age <= 70):
        raise ValueError(f"Age {age} is out of range (18–70)")

    # Convert salary
    try:
        salary = float(salary_str)
    except ValueError:
        raise ValueError(f"Salary '{salary_str}' is not a number")
    if salary <= 0:
        raise ValueError(f"Salary {salary} must be greater than zero")

    # Convert is_active
    if active_str.lower() == "true":
        is_active = True
    elif active_str.lower() == "false":
        is_active = False
    else:
        raise ValueError(f"is_active must be 'true' or 'false', got '{active_str}'")

    return {"name": name, "age": age, "salary": salary, "is_active": is_active}


valid_employees = []
errors          = []

for row in raw_data:
    try:
        employee = parse_employee(row)
        valid_employees.append(employee)
    except ValueError as e:
        errors.append({"row": row.strip(), "error": str(e)})

print("=== Valid Employees ===")
for emp in valid_employees:
    status = "Active" if emp["is_active"] else "Inactive"
    print(f"  {emp['name']:<8} | age {emp['age']} | ${emp['salary']:>10.2f} | {status}")

print("\n=== Errors ===")
for err in errors:
    print(f"  ROW   : {err['row']}")
    print(f"  ERROR : {err['error']}")
    print()

print(f"Summary: {len(valid_employees)} valid, {len(errors)} error(s)")
