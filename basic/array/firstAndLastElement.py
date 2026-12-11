from array import array

arr = array('i',[10,20,30,40,50])

first = arr[0]
last = arr[4];


arr[0] = last
arr[4] = first

for x in arr:
    print(x)