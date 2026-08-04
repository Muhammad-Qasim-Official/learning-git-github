try:
    experience = int(input("Enter years of experience: "))
    print("You have", experience, "years of experience.")
except ValueError:
    print("Error: Please enter a valid number.")