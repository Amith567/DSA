def subsets(nums):
    res=[]

    def backtrack(start,current):
        if current: res.append(current[:])
        for i in range(start,len(nums)):
            current.append(nums[i])
            backtrack(i+1,current)
            current.pop()
        

    backtrack(0,[])
    return res



nums=[1,2,3]
result=subsets(nums)
print(result)