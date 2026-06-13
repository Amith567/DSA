def SelectionSort(n,arr):
    for i in range(n):
        minID=i
        for j in range(i+1,n):
            if arr[j]<arr[minID]:
                minID=j
        arr[i],arr[minID]=arr[minID],arr[i]
    return arr

arr=[]
n=int(input("Enter no of item in array : "))
print("Enter each items ")
for i in range (n):
    arr.append(int(input("Enter item at position {} : ".format(i+1))))
result=SelectionSort(n,arr)
print(result)