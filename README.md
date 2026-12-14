# 42 Amman Discovery Piscine — Python Module 4

Six command-line exercises on strings, numeric types, arithmetic, and rounding.

## Exercises

| Exercise | Script | What it does |
| --- | --- | --- |
| 00 — UPCASE_IT | [`upcase_it.py`](module4/ex00/upcase_it.py) | Converts the input to uppercase with `str.upper()`. |
| 01 — Age | [`age.py`](module4/ex01/age.py) | Converts the entered age to an integer and calculates the age in 10, 20, and 30 years. |
| 02 — Calculator | [`calculator.py`](module4/ex02/calculator.py) | Reads two numbers and prints their sum, difference, quotient, and product. |
| 03 — Decimal | [`float.py`](module4/ex03/float.py) | Checks whether the numeric value has a fractional part. |
| 04 — I Don't Like Commas | [`round_up.py`](module4/ex04/round_up.py) | Rounds the number up to the smallest integer greater than or equal to it. |
| 05 — Uppercase and Lowercase | [`up_low.py`](module4/ex05/up_low.py) | Switches uppercase letters to lowercase and lowercase letters to uppercase. |

## Run the exercises

Use Python 3 and Bash. If you placed `discovery_piscine` in your home directory, use the following commands to enter the module and set the scripts' executable permissions.

```bash
cd ~/discovery_piscine/module4
chmod +x ex00/upcase_it.py ex01/age.py ex02/calculator.py ex03/float.py ex04/round_up.py ex05/up_low.py
```

Run each example from inside `module4`. The `$` at the start of a command represents the shell prompt.

### 00 — Uppercase a word

```text
$ ./ex00/upcase_it.py
Give me a word: banana
BANANA
```

### 01 — Calculate future ages

```text
$ ./ex01/age.py
Please tell me your age: 15
You are currently 15 years old.
In 10 years, you'll be 25 years old.
In 20 years, you'll be 35 years old.
In 30 years, you'll be 45 years old.
```

### 02 — Run the calculator

```text
$ ./ex02/calculator.py
Give me the first number: 10
Give me the second number: 2
Thank you!
10 + 2 = 12
10 - 2 = 8
10 / 2 = 5
10 * 2 = 20
```

The calculator uses `Decimal` for numeric input. When the second number is zero, it displays `undefined` for the division and still prints the product.

### 03 — Check for a fractional part

```text
$ ./ex03/float.py
Give me a number: 42.00
This number is an integer.

$ ./ex03/float.py
Give me a number: 42.42
This number is a decimal.
```

### 04 — Round up

```text
$ ./ex04/round_up.py
Give me a number: 41.42
42

$ ./ex04/round_up.py
Give me a number: 0.001
1
```

### 05 — Switch letter case

```text
$ ./ex05/up_low.py
Hello 42
hELLO 42
```

## شرح الدوال بالعربي

### `number.to_integral_value()` في تمرين `float.py`

بتعطينا قيمة `Decimal` بعد تقريبها لعدد صحيح. بالتّمرين بنقارن الرقم الأصلي مع القيمة المقرّبة. إذا القيمتين متساويات، بنطبع إنه عدد صحيح.

```python
# 42.00 بتساوي 42، فالشرط صحيح. 42.42 بتختلف عن 42، فالشرط خطأ.
number == number.to_integral_value()
```

### `ceil(number)` في تمرين `round_up.py`

بتقرّب الرقم للأعلى. الناتج هو أصغر عدد صحيح بيساوي الرقم أو أكبر منه. على خط الأعداد، بتفحص الرقم نفسه أولًا وبتتجه لليمين إذا كان فيه جزء عشري.

```python
ceil(41.42)  # 42
ceil(42)     # 42
ceil(-2.7)   # -2 لأن -2 أكبر من -2.7
```

### `text.swapcase()` في تمرين `up_low.py`

بتعكس حالة كل حرف. الحرف الكبير بصير صغير والصغير بصير كبير. الأرقام والمسافات بتحتفظ بقيمتها.

```python
"Hello 42".swapcase()  # "hELLO 42"
```

## Submission

Place each script in its assigned exercise directory under `~/discovery_piscine/module4`. For GitHub, put this README at the repository root beside `module4`. Submit the six required scripts in the exercise directories.
