# Read integers from input until a negative integer is encountered
total = 0

# Keep reading numbers until a negative is entered
num = int(input())
while num >= 0:
    total += num
    num = int(input())

# Print the result
print(total)

