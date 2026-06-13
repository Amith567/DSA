def backtrack(index, current):
    if current: print(current) 

    for i in range(index, len(nums)):
        current.append(nums[i])  # choose

        backtrack(i + 1, current)  # explore

        current.pop()  # undo

nums = [1, 2]
backtrack(0, [])

