#  variables
smallest = None
second_smallest = None
#input 
while True:
    num = int(input())
    
    if num < 0:   # stopping condition
        break
#setting up first and second smallest
    if smallest is None:   
        smallest = num
    elif second_smallest is None:  
        if num < smallest:
            second_smallest = smallest
            smallest = num
        else:
            second_smallest = num
    else:
        if num < smallest:   # new smallest
            second_smallest = smallest
            smallest = num
        elif num > smallest and (second_smallest is None or num < second_smallest):
            second_smallest = num

print(smallest, second_smallest)
