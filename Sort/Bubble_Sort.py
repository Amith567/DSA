def Bubble_Sort(leng,arr):
    for i in range(leng - 1):
        for j in range(leng - i -1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
    return arr

arr=[]
leng=int(input("Enter no of item in array : "))
print("Enter each items ")
for i in range (leng):
    item=int(input("Enter item at position {} : ".format(i)))
    arr.append(item)
result=Bubble_Sort(leng,arr)
print(result)
