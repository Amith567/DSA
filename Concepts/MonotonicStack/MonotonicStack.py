arr=[2,9,3,5,10,3,1,6,4,8,1]
"""
find the biggest element
"""

stack=[]
for i in range(len(arr)):
    while stack and stack[-1]<arr[i]:
        print('pop ... ',stack.pop())
    print("adding ...",arr[i])
    stack.append(arr[i])
print(stack)
print(stack[0])
