import pandas as pd
import numpy as np

data = {
    'Employee': ['Amit', 'Neha', 'Raj', 'Priya', 'Karan', 'Meera'],
    'Department': ['IT', 'IT', 'HR', 'HR', 'Sales', 'Sales'],
    'Salary': [70000, 85000, 60000, 75000, 55000, 65000],
    'Performance': [82, 91, 76, 88, 72, 85]
}

df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)

print("\n(a) Average Salary by Department:")
print(df.groupby('Department')['Salary'].mean())

salary_array = np.array(df['Salary'])

total_salary = np.sum(salary_array)
overall_average = np.mean(salary_array)
count = np.sum(salary_array > overall_average)

print("\n(b) Total Salary:", total_salary)
print("Overall Average Salary:", overall_average)
print("Employees earning above average:", count)

df['Bonus'] = df['Salary'] * 0.10

print("\n(c) Employees with Bonus greater than 6500:")
print(df[df['Bonus'] > 6500])

idx = df['Performance'].idxmax()

print("\n(d) Employee with Highest Performance:")
print(df.loc[idx, ['Employee', 'Department', 'Salary', 'Performance']])

print("\n(e) Second Highest Salary in Each Department:")
second_highest = df.groupby('Department').apply(
    lambda x: x.nlargest(2, 'Salary').iloc[-1][['Employee', 'Salary']]
)

print(second_highest)