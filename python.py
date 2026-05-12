name = input("Enter your name: ")
age = int(input("Enter your age: "))
print(f"Hello {name}, you are {age} years old!!!")

#--------------------------------------------------------------

age = int(input("Enter your age: "))
if (age >= 18):
    print("You can vote!!!!")
else:
    print("You cannot vote!!!!")

#--------------------------------------------------------------

num = int(input("Enter a number: "))
for i in range(num-1, 0, -1):
    num *= i
print(num)
#OR
num = int(input("Enter a number: "))
f = 1
for i in range(1, num+1):
    f *= i
print(f)

#--------------------------------------------------------------

def area(r):
    return (22/7)*r*r
r = float(input("Enter the radius: "))
print(area(r))

#--------------------------------------------------------------

l = []
length = int(input("Enter the length of the list: "))
for i in range(length):
    l.append(int(input("Enter value: ")))
print(f"Original List: {l}")
def sort(l):
    for i in range(len(l)):
        for j in range(len(l) - i - 1):
            if l[j] > l[j+1]:
                l[j], l[j+1] = l[j+1], l[j]
    return l
print(f"Sorted List: {sort(l)}")

#--------------------------------------------------------------

str = input("Enter a string: ")
def rev(s):
    strRev = ""
    for i in range(1, len(s)+1):
        strRev += s[-i]
    return strRev
print(f"Original String: {str}\nReversed String: {rev(str)}")

#--------------------------------------------------------------

try:
    n1 = float(input("Enter numerator: "))
    n2 = float(input("Enter denominator: "))
    res = n1/n2
except ValueError:
    print("Invalid Input")
except ZeroDivisionError:
    print("Denominator cannot be zero")
else:
    print(f"{n1}/{n2} = {res}")

#--------------------------------------------------------------

import csv

with open('exp8.txt', 'r') as txtFile:
    print("Contents of exp8.txt:\n")

    lines = txtFile.readlines()

    for line in lines:
        print(line, end="")

print()

with open('exp8.csv', 'w', newline='') as csvFile:
    writer = csv.writer(csvFile)

    for line in lines:
        data = line.strip().split()
        writer.writerow(data)

print("\nContents copied to exp8.csv successfully!\n")

print("Contents of exp8.csv:\n")

with open('exp8.csv', 'r') as csvFile:
    reader = csv.reader(csvFile)

    for row in reader:
        print(row)

#--------------------------------------------------------------

import pickle

data = [["Akash", 1, "CSE"], ["Abhinav", 2, "CSE"], ["Shalini", 3, "ECE"]]
with open("data.dat", "wb") as file:
    for i in data:
        pickle.dump(i, file)

with open("data.dat", "rb") as file:
    print("Data from binary file:")
    try:
        while True:
            readData = pickle.load(file)
            print(readData)
    except EOFError:
        print("End Of File Reached")

#--------------------------------------------------------------

class Car:
    def __init__(self, brand, model, year, fuel, mileage):
        self.brand = brand
        self.model = model
        self.year = year
        self.fuel = fuel
        self.mileage = mileage

    def display_info(self):
        print(f"Car: {self.year} {self.brand} {self.model}")
        print(f"Fuel Type: {self.fuel}")
        print(f"Mileage: {self.mileage} km/l")

    def drive(self, distance):
        print(f"{self.brand} {self.model} is driving {distance} km.")

car1 = Car("Toyota", "Fortuner", 2023, "Diesel", 10)
car2 = Car("MG", "Cyberster", 2026, "Electric", 600)

car1.display_info()
car1.drive(72)

print()

car2.display_info()
car2.drive(175)

#--------------------------------------------------------------

import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("data.csv")

print(data)

plt.figure(figsize=(8,5))
plt.plot(data["Month"], data["Sales"], marker='o', linestyle='-', color='b')

plt.title("Monthly Sales Data")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid(True)

plt.show()

#--------------------------------------------------------------

import requests
from bs4 import BeautifulSoup
import sqlite3

# URL of the website
url = "https://www.webscraper.io/test-sites/e-commerce/static"

# Send request to website
response = requests.get(url)

# Check if request was successful
if response.status_code == 200:
    print("Website accessed successfully!\n")
else:
    print("Failed to access website")
    exit()

# Parse HTML content
soup = BeautifulSoup(response.text, "html.parser")

# Connect to SQLite database
conn = sqlite3.connect("products.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    price TEXT,
    description TEXT
)
""")

# Extract product data
products = soup.find_all("div", class_="thumbnail")

for product in products:
    name = product.find("a", class_="title")
    price = product.find("h4", class_="price")
    description = product.find("p", class_="description")

    # Handle missing values
    product_name = name.text.strip() if name else "N/A"
    product_price = price.text.strip() if price else "N/A"
    product_description = description.text.strip() if description else "N/A"

    # Insert data into database
    cursor.execute("""
    INSERT INTO products (name, price, description)
    VALUES (?, ?, ?)
    """, (product_name, product_price, product_description))

# Commit changes
conn.commit()

# Display stored data
print("Data stored in database successfully!\n")

cursor.execute("SELECT * FROM products")

rows = cursor.fetchall()

print("Stored Products:\n")

for row in rows:
    print(row)

# Close connection
conn.close()

#--------------------------------------------------------------

n = 3

# Create empty magic square
magic = [[0] * n for _ in range(n)]

# Starting position
i, j = 0, n // 2

# Fill magic square
for num in range(1, n * n + 1):
    magic[i][j] = num

    # Calculate next position
    ni = (i - 1) % n
    nj = (j + 1) % n

    # Check if position already filled
    if magic[ni][nj] != 0:
        i = (i + 1) % n
    else:
        i, j = ni, nj

print("Magic Square (3x3):\n")

for row in magic:
    print("\t".join(str(num) for num in row))

#--------------------------------------------------------------

data = []
num = int(input("Enter the number of tuples: "))
for i in range(num):
    tup = eval(input(f"Enter tuple {i+1}: "))
    data.append(tup)
print(f"Original data: {data}")
res = []
a = []
for tup in data:
    for i in tup:
        if type(i) == int:
            a.append(i)
    res.append(tuple(a))
    a = []
print(f"Filtered tuples: {res}")
#OR
data = []
num = int(input("Enter the number of tuples: "))
for i in range(num):
    tup = eval(input(f"Enter tuple {i+1}: "))
    data.append(tup)
print(f"Original data: {data}")
res = []
for tup in data:
    new = tuple(x for x in tup if isinstance(x, int))
    res.append(new)
print(f"Filtered tuples: {res}")

#--------------------------------------------------------------

def lcp(words):
    print(f"List: {words}")
    if not words:
        return ""

    prefix = words[0]

    for i in words[1:]:
        while not i.startswith(prefix):
            prefix = prefix[:-1]
            if prefix == "":
                return ""

    return prefix

words = []
n = int(input("Enter the number of words you wish to enter: "))
for i in range(n):
    x = input(f"Enter word {i+1}: ")
    words.append(x)
print(f"Longest Common Prefix: {lcp(words)}")

#--------------------------------------------------------------
