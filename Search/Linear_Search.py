def Linear_Search(arr,item):
    index=1
    for i in arr:
        if i==item:
            return "found in position {}".format(index)
        index+=1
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