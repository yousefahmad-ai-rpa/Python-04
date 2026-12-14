#!/usr/bin/env python3
from decimal import Decimal
from math import ceil

number = Decimal(input("Give me a number: "))


# ceil بتقرّب للأعلى: بتختار أول عدد صحيح من الرقم نفسه باتجاه اليمين على خط الأعداد.
# مثلاً: 41.42 بتصير 42، و42 بتطلع 42، و-2.7 بتصير -2.
print(ceil(number))