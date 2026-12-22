        #    Q3. b. Create Binary_Search  Function to search any elements in the data set
def binary_search(arr):
    low = 0 #assign 1st element
    high = len(arr)-1 # assign last element

    while low <= high: 
        mid = (low + high)//2

        if key == arr[mid]:
            print("key found", key)
            break 

        elif key > arr[mid] :
            low= mid+1
        elif key < arr[mid]:
            high = mid - 1
    else: 
        print("Not found")

#works on sorted array 
arr= [5, 10, 11, 17, 28, 44, 81]
# key = 2
key = 44
binary_search(arr)
