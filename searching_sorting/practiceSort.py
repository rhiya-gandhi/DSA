# arr=[10,5,2,80]
# def bubble(arr):
#     for i in range (len(arr)-1):
#         for j in range (len(arr)-1-i):
#             if arr[j]>arr[j+1]:
#                 arr[j],arr[j+1]=arr[j+1],arr[j]
#     print(arr)
# bubble(arr)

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

# def quick_sort(arr,low,high):
#     if low < high:
        
#         i = low + 1
#         j = len(arr)-1
#         pivot = arr[low]
#         while i<j:
#             while i<=high and arr[i]< pivot: #first check index then the element of the index +
#                 i +=1
#             while j > low  and arr[j]> pivot:
#                 j-=1
#             if i<j: 
#                 arr[i],arr[j]=arr[j],arr[i]
#         arr[low],arr[j]=arr[j],arr[low] #partition happens here where left has small n right has large number 
#         p = j 
#         quick_sort(arr,low,p-1)
#         quick_sort(arr,p+1,high)

# arr = [10,20,4,3,60,22,2]
# quick_sort(arr,0,len(arr)-1)
# print(arr)


