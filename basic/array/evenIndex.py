from array import array

arr = array('i',[10,20,30,40,50]);
length = len(arr)
i =0;
while i<length:

    if i%2 == 0:
        print(arr[i])

    i = i+1