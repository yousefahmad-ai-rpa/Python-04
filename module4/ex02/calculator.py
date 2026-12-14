#!/usr/bin/env python3
from decimal import Decimal

first = Decimal(input("Give me the first number: "))
second = Decimal(input("Give me the second number: "))

print("Thank you!")
print(f"{first} + {second} = {first + second}")
print(f"{first} - {second} = {first - second}")

if second == 0:
    print(f"{first} / {second} = undefined")
else:
    print(f"{first} / {second} = {first / second}")

print(f"{first} * {second} = {first * second}")