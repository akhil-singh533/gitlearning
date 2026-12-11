from array import array

# arr = array('i',[1,2,3,4,5,6])
# length = len(arr)
# new_array = [];
# for i in range(length-1,-1,-1):
#     new_array.append(arr[i])



# print(new_array)

arr = array('i',[1,2,3,4,5,6])
i = len(arr)-1;
# print(last_index)
while i>=0:
    print(arr[i])
    i= i-1


