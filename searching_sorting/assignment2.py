# 2. Write a program to accept array elements from user and write a quick sort function to sort the array elements

n = int(input("enter the length of array: "))
arr=[]
for i in range (n):
    num = int(input("enter the elements one by one :"))
    arr.append(num)

def quick_sort(arr,low,high): #this fucntion will be called recursively
    if low<high:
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
        arr[low],arr[j]=arr[j],arr[low] #pivot element switch when i n j cross paths 
        p = j  #assign new pivot
        quick_sort(arr,low,p - 1) #recursion for low 
        quick_sort(arr,p+1,high) #recursion for high

quick_sort(arr,0,len(arr)-1)
print("sorted array: ", arr)