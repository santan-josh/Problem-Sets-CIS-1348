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
    if secondsmall != smallest:
        secondsmall = num
        break

for num in numbers:
    if num != smallest and num < secondsmall:
        secondsmall = num
    

print(smallest,secondsmall)