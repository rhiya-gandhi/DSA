def merge_sort(arr):

    if len(arr) > 1:

        mid = len(arr) // 2 #Finds the middle index.

        left = arr[:mid] #Stores the first half.
        right = arr[mid:] #Stores the second half.

        #Divide further using recursion
        merge_sort(left)
        merge_sort(right)
        #This continues until each array contains only one element.

        #Tracks elements in the left array.
        #Tracks elements in the right array.
        #Tracks the position in the original array.
        i = j = k = 0

        #Merge two arrays
        while i < len(left) and j < len(right):

            if left[i] < right[j]:
                arr[k] = left[i]
                i += 1

            else:
                arr[k] = right[j]
                j += 1

            k += 1
            
        #Copy the remaining elements
        while i < len(left):
            arr[k] = left[i]
            i += 1
            k += 1

        while j < len(right):
            arr[k] = right[j]
            j += 1
            k += 1


arr = [45, 23, 67, 12, 89, 34, 10]

merge_sort(arr)

print("Sorted array:", arr)