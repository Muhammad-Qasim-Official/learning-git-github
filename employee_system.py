def show_employee(employee):
    print("Name:", employee["name"])
    print("Role:", employee["role"])
    print("Experience:", employee["experience"], "years")
    print("-" * 30)

employees = [
    {"name": "Ali Raza", "role": "Sales Officer", "experience": 3},
    {"name": "Sara Khan", "role": "HR Coordinator", "experience": 5},
    {"name": "Bilal Ahmed", "role": "Operations Assistant", "experience": 1}
]

for emp in employees:
    show_employee(emp)
    if emp["experience"] >= 3:
        print(emp["name"], "is eligible for a senior review.")
    else:
        print(emp["name"], "needs more experience for senior review.")
    print()