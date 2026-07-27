"""Print a list of employees with dummy data."""

from datetime import date


def get_dummy_employees():
	return [
		{"id": 1, "first_name": "Alice", "last_name": "Johnson", "title": "Software Engineer", "hire_date": date(2019, 6, 1), "salary": 90000},
		{"id": 2, "first_name": "Bob", "last_name": "Smith", "title": "Data Analyst", "hire_date": date(2020, 9, 15), "salary": 75000},
		{"id": 3, "first_name": "Carol", "last_name": "Nguyen", "title": "Product Manager", "hire_date": date(2018, 1, 8), "salary": 105000},
		{"id": 4, "first_name": "David", "last_name": "Lee", "title": "DevOps Engineer", "hire_date": date(2021, 3, 22), "salary": 85000},
	]


def print_employees(employees):
	print(f"{'ID':<4} {'Name':<25} {'Title':<20} {'Hire Date':<12} {'Salary':>8}")
	print("-" * 75)
	for e in employees:
		name = f"{e['first_name']} {e['last_name']}"
		print(f"{e['id']:<4} {name:<25} {e['title']:<20} {e['hire_date'].isoformat():<12} {e['salary']:>8,}")


def main():
	employees = get_dummy_employees()
	print_employees(employees)


if __name__ == "__main__":
	main()

