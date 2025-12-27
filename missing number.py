def missingNumber(nums):
    n=len(nums)
    n=n+1
    ts=(n*(n+1))//2
    Sum=0 
    for i in range(len(nums)):
        Sum+=nums[i]
    return ts-Sum
nums=list(map(int,input().split()));
print(missingNumber(nums))