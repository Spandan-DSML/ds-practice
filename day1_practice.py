def print_values():
    for i in range(1, 11):
        print(i)

print_values()

def average(numbers):
    total = sum(numbers)
    count = len(numbers)
    return total / count

numbers = [1, 2, 3, 4, 5]
print(average(numbers))

def sort_by_score(students):
    return sorted(students, key=lambda x: x['score'], reverse=True)

students = [
    {'name': 'Alice', 'score': 85},
    {'name': 'Bob', 'score': 90},
    {'name': 'Charlie', 'score': 78}
]

print(sort_by_score(students))


import csv

with open('sample.csv', 'w') as f:
    f.write("name,age,city\nAmit,25,Kolkata\nPriya,30,Mumbai\nRahul,22,Delhi\nSneha,28,Kolkata\n")


import pandas as pd

df = pd.read_csv('sample.csv')
print(df)

print(df[df['city'] == 'Kolkata'])

print(df[['name', 'age']])

print(df.sort_values('age'))