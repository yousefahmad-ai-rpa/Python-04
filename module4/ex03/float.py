#!/usr/bin/env python3
from decimal import Decimal

number = Decimal(input("Give me a number: "))

if number == number.to_integral_value():    # استخدمنا number.to_integral_value() عشان نعرف إذا الرقم قيمته عدد صحيح أو فيه جزء عشري.
    print("This number is an integer.")
else:
    print("This number is a decimal.")