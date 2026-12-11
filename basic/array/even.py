from array import array

arr = array('i',[1,2,3,4,5,6])
length = len(arr)
even_number = []
odd_number = []

for i in range(length):
    if(arr[i] % 2 == 0):
        even_number.append(str(arr[i]))
    else:
        odd_number.append(str(arr[i]))


print("Even Numbers are: " + ", ".join(even_number))
print("Odd Numbers are: " + ", ".join(odd_number))