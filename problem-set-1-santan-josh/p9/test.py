x = int(input())
k = int(input())
final = []

for num in range(x):
    if num % k ==0:
        final.append(num)

print(final[-1])


