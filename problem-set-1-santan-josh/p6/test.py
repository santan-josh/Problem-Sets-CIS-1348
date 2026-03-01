N = int(input())
K = int(input())


numfromoneton = []
#count from 1 to N
for num in range(1,N + 1):
    numfromoneton.append(num)


sumofdivisible = 0
for num in numfromoneton:
    if num % K == 0:
        sumofdivisible += num

print(sumofdivisible)