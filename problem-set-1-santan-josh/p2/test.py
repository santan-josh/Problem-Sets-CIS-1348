firstnum = int(input())
secondnum = int(input())
thirdnum = int(input())

largest = firstnum

if secondnum > largest:
    largest = secondnum
if thirdnum > largest:
    largest = thirdnum

print(largest)

