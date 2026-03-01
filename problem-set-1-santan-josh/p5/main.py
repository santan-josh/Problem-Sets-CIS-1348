numbers = ""  #empty string to hold numbers

while True:
    num = int(input())
    
    if num < 0:   
        break
    
    if numbers == "":         
        numbers = str(num)
    else:                   
        numbers = numbers + str(num)

print(numbers)
