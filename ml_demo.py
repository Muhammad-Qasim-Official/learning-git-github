from sklearn.linear_model import LinearRegression
import numpy as np

# Experience (years) vs Salary (in thousands PKR) - example data
experience = np.array([1, 2, 3, 5, 7, 10]).reshape(-1, 1)
salary = np.array([30, 35, 45, 60, 80, 110])

model = LinearRegression()
model.fit(experience, salary)

new_experience = np.array([[4]])
predicted_salary = model.predict(new_experience)

print("Predicted salary for 4 years experience:", predicted_salary[0], "thousand PKR")