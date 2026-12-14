#!/usr/bin/env python3

age = int(input("Enter your age here: "))
print("You are currently {age} years old")

for years in (10, 20, 30):
    print(f"In {years} years, you'll be {age + years} years old.")