# 3. Write a program to accept array elements from user and perform following operations 
#           a. Create Bubble_Sort Function to sort given array 
n=int(input("enter length of array: "))
arr=[]
for i in range(n):
    num=int(input("enter array element: "))
    arr.append(num)

def bubble(arr):
    for i in range(len(arr)-1): #outer loop controls the passes #-1 to avoid that extra pass where all are already in correct pos
        for j in range(len(arr)-1-i): #to compare -i to avoid comparing the correct pos element
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j] #swap elements

bubble(arr)
print(arr)