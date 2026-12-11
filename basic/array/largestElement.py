from array import array

arr = [1,2,3,4,5,6]

length = len(arr);
largest = arr[0];
for i in range(length):
    if(arr[i]>largest):
        largest = arr[i]
print(largest)