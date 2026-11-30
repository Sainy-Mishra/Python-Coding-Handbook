def rob(nums):
        def sol(nums):
            l=len(nums)
            if l == 0:
                return 0
            dp=[0]*l
        
            if(l<=2):
                return max(nums)

            dp[0]=nums[0]
            dp[1]=max(nums[0],nums[1])

            for i in range(2,l):
                dp[i]=max(nums[i]+dp[i-2],dp[i-1])

            return dp[l-1]

        if (len(nums)==1):
            return nums[0]
            
        return max(sol(nums[:-1]),sol(nums[1:]))

nums=[1,2,3,1]
print(rob(nums))