def BinarySearch(array,target):
    left,right=0,len(array)-1
    while left<=right:
        mid=left+(right-left)//2
        print(left,right,mid)
        if array[mid]==target:
            return mid
        elif array[mid]<target:
            left=mid+1
        else:
            right=mid-1
    return -1

array=[]
n=int(input('Enter no of elements in array : '))
for i in range(n):
    array.append(int(input(f'Enter value at position {i+1} : ')))
target=int(input('Enter the target : '))
result=BinarySearch(sorted(array),target)
print(f'{target} is present in array at index {result+1}' if result !=-1 else f'{target} is not in array')

