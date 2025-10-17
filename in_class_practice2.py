### Scenario
# The HR department needs your help calculating salary adjustments for all employees. You'll use the `map()` function with lambda expressions to process employee data efficiently.

### The Dataset

employees = [
    {'name': 'Alice Johnson', 'job': 'Developer', 'salary': 75000},
    {'name': 'Bob Smith', 'job': 'Designer', 'salary': 65000},
    {'name': 'Carol Davis', 'job': 'Manager', 'salary': 85000},
    {'name': 'David Wilson', 'job': 'Analyst', 'salary': 55000},
    {'name': 'Emma Brown', 'job': 'Developer', 'salary': 72000}
]


# Task: Salary Increase Calculation
# The company is giving all employees a 7% raise. Use `map()` with a lambda function to create updated employee records with the new salaries.

# TODO: Use map() with lambda to create new employee dicts with 7% salary raise
updated_employees = list(map(lambda employee: {"name" : employee["name"], "job" : employee["job"], "salary" : employee["salary"] * 1.07}, employees))

# Test your result
print("Original employees:")
for emp in employees:
    print(f"  {emp['name']} ({emp['job']}): ${emp['salary']:,}")

print("\nAfter 7% raise:")
for emp in updated_employees:
    print(f"  {emp['name']} ({emp['job']}): ${emp['salary']:,.2f}")