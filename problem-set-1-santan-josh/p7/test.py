temp = float(input())
unit = input().lower()


if unit == "f":
    celcius = ((temp - 32) * 5/9)
    celcius = int(celcius*10)/10
    print(celcius, "C")

elif unit == "c":
    fahrenheit = (temp * (9/5) + 32)
    fahrenheit = int(fahrenheit*10)/10
    print(fahrenheit, "F")
