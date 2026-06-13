def Bubble_Sort(leng,arr):
    for i in range(leng - 1):
        for j in range(leng - i -1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
    return arr

arr=[]
n=int(input("Enter no of item in array : "))
print("Enter each items ")
for i in range (n):
    arr.append(int(input("Enter item at position {} : ".format(i+1))))
result=Bubble_Sort(n,arr)
print(result)
