# n = int(input("len of arry: "))
# arr = []
# for i in range (n):
#     nn=int(input("enter number: "))
#     arr.append(nn)

# def bubble_sort(arr):
#     for i in range (len(arr)-1):
#         for j in range (len(arr)-i-1):
#             if arr[j]>arr[j+1]:
#                 arr[j],arr[j+1]=arr[j+1],arr[j]
# print(arr)
# bubble_sort(arr)

# def binary_search(arr):
#     low = 0
#     high = len(arr)-1

#     while low <= high:
#         mid = (low+high)//2
#         if key == arr[mid]:
#             print("found")
#             break
#         elif key < arr[mid]:
#             high = mid - 1
#         elif key > arr[mid]:
#             low = mid + 1
#     else:
#         print("not found")
# arr = [1,2,3,4,5,6]
# key = 8
# binary_search(arr)

def quicksort(arr,low,high):
    if low < high:
        i = low + 1
        j = len(arr)-1
        pivot = arr[low]
        while i < j :
            while i <= high and arr[i]<pivot:
                i+=1
            while j > low and arr[j]>pivot:
                j-=1
            if i<j:
                arr[i],arr[j]=arr[j],arr[i]
        arr[low],arr[j]=arr[j],arr[low]
        p = j
        quicksort(arr,low,p-1)
        quicksort(arr,p+1,high)
arr = [3,52,1,4,543,9]
quicksort(arr,0,len(arr)-1)
print(arr)


