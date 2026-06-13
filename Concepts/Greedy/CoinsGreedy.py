def coincount(arr,target):
    count=0
    for i in range(len(arr)-1,-1,-1):
        if arr[i]<=target:
            cnt=target//arr[i]
            target%=arr[i]
            count+=cnt
            print(arr[i],'*',cnt)

    return count
print(coincount([1,2,5,10],33))