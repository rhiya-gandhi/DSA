def merge_sort(arr):

    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
#make two sections
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
#pass sections to merge fucntion
    return merge(left, right)  


def merge(left, right): 

    result = [] #empty list to put final sort
    i = j = 0 #points to the left array. and j #points to the right array.

    while i < len(left) and j < len(right):

        if left[i] <= right[j]: #if i is smaller add to list 
            result.append(left[i]) #add to the left list
            i += 1

        else:
            result.append(right[j]) #else if i is bigger then add j to the list 
            j += 1

    result.extend(left[i:]) #remaining elements will be added to the list either of the list remianing 
    result.extend(right[j:]) #if left in right list then add to the existing list

    return result #return the sorted array
#extend() is a Python list method used to add multiple elements from another list into an existing list.

arr = [45, 23, 67, 12, 89, 34, 10]

sorted_arr = merge_sort(arr) #call the main function by object and by passing arr 

print("Sorted array:", sorted_arr)