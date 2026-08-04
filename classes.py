class Employee:
    def __init__(self, name, role, experience):
        self.name = name
        self.role = role
        self.experience = experience

    def show_details(self):
        print("Name:", self.name)
        print("Role:", self.role)
        print("Experience:", self.experience, "years")

emp1 = Employee("Ali Raza", "Sales Officer", 3)
emp2 = Employee("Sara Khan", "HR Coordinator", 5)

emp1.show_details()
print()
emp2.show_details()