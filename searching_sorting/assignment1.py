#1. Sort the following data using merge sort algorithm [28, 17, 44, 5, 10, 81, 11]

def merge_sort(arr):
    if len(arr)<= 1:
        return arr
    
    mid = len(arr)//2 #find mid 
    left = merge_sort(arr[:mid]) #store left elements 
    right = merge_sort(arr[mid:]) #store right elements
    return merge(left,right) #pass partitions to function
 
def merge(left,right):
    j = 0 #assign to itterate and append
    i = 0
    result = []
    while i < len(left) and j < len(right):
        if left[i]<=right[j]:
            result.append(left[i])
            i+=1
        else:
            result.append(right[j])
            j+=1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

arr = [28, 17, 44, 5, 10, 81, 11]
sorted_arr = merge_sort(arr)
print (sorted_arr)