numbers = []

while True:
    userinput = int(input())
    if userinput < 0:
        break
    else:
        numbers.append(userinput)

smallest = numbers[0]
for num in numbers:
    if num < smallest:
        smallest = num

secondsmall = None
for num in numbers:
    if num is not smallest:
        secondsmall = num

for num in numbers:
    if num is not smallest and num < secondsmall:
        secondsmall = num

print(smallest,secondsmall)