numbers = []

while True:
    userinput = int(input())
    if userinput < 0:
        break 
    else:
        numbers.append(userinput)

strnum = ""
for num in numbers:
    num = str(num)
    strnum += num
 

print(strnum)

    