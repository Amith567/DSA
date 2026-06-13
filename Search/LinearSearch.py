def Linear_Search(arr,item):
    for i in range(len(arr)):
        if arr[i]==item:
            return "found in position {}".format(i+1)
    return "not found"
arr=[]
arr_limit=int(input("Enter no of items in the list : "))
print("Enter each no : ")
for no in range(arr_limit):
    value=int(input("Enter value in position {} : ".format(no+1)))
    arr.append(value)
item=int(input("Enter the no to be search : "))
result=Linear_Search(arr,item)
print(result)