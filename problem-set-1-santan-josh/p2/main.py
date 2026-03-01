#input
First = int(input())
second = int(input())
third = int(input())

#computation
if First >= second and First >= third:
    largest = First
if second >= First and second >= third:
    largest = second
if third >= First and third >= second:
    largest = third

#Output
print(largest)
