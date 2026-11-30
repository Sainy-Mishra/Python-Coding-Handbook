def houserobber(nums):
    l=len(nums)
    dp=[0]*(l)
    dp[0]=nums[0]
    dp[1]=max(nums[0],nums[1])

    for i in range(2,l):
        dp[i]=max(dp[i-1],dp[i-2]+nums[i])

    return dp[l-1]

nums=[2,7,9,3,1]
print(houserobber(nums))
