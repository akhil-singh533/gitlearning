arr = [10, 21, 33, 40, 55, 60]
length = len(arr)
i=0
even_count = 0
odd_count = 0
while i<length:

    if arr[i] % 2 == 0:
        
        even_count = even_count+1
    else:
        
        odd_count = odd_count+1

    i = i+1

print("Even count is:", even_count)
print("Odd Count is:", odd_count)
