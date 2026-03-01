# Read inputs
value = float(input())
unit = input().strip()

if unit == 'f' or unit == 'F':
    converted = (value - 32) * 5 / 9
    converted = int(converted * 10) / 10.0
    print(converted, "C")

elif unit == 'c' or unit == 'C':
    converted = (value * 9 / 5) + 32
    converted = int(converted * 10) / 10.0
    print(converted, "F")