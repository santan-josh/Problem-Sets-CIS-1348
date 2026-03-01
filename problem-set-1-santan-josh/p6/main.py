# Read inputs
N = int(input())
k = int(input())

# Calculate number of multiples
m = N // k

# Calculate sum of multiples
total = k * m * (m + 1) // 2

# Print result
print(total)