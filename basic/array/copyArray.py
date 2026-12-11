from array import array

arr = [10,20,30,40,50,60]

length = len(arr)
new_array = [0]*length
for i in range(length):
    new_array[i] = arr[i]

print(new_array)