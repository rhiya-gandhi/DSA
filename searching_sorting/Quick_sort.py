def partition(arr,low,high): #this fucntion will be called recursively
    pivot = arr[low]
    i= low + 1
    j = high
    while i <= j:
        while(i<= high and arr[i]<= pivot): 
            i+=1
        while j >= low and arr[j] > pivot:
            j-=1
        if i < j:
            arr[i],arr[j]=arr[j],arr[i]
    arr[low],arr[j]=arr[j],arr[low]

    return j 
def quick_sort(arr,low,high):
    if low < high:
        p = partition(arr,low,high) #p is the position of pivot
        quick_sort(arr,low,p - 1)
        quick_sort(arr,p+1,high)

arr = [45,23,67,12,89,34,10]
quick_sort(arr,0,len(arr)-1)
print("sorted array: ", arr)


