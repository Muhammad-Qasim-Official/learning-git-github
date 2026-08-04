employees = ["Ali Raza", "Sara Khan", "Bilal Ahmed"]

with open("employee_list.txt", "w") as file:
    for name in employees:
        file.write(name + "\n")

print("Employee list saved to file.")

with open("employee_list.txt", "r") as file:
    print("Reading back from file:")
    print(file.read())