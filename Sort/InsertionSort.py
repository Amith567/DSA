def InsertionSort(n,arr):
    for i in range(1,n):
        val=arr[i]
        j=i-1
        while j>=0 and val<arr[j]:
            arr[j+1]=arr[j]
            j-=1
        arr[j+1]=val
    return arr
            
arr=[]
n=int(input("Enter no of item in array : "))
print("Enter each items ")
for i in range (n):
    arr.append(int(input("Enter item at position {} : ".format(i+1))))
result=InsertionSort(n,arr)
print(result)