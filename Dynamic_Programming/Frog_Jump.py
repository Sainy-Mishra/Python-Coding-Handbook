def minCost(stones):
    n=len(stones)
    dp=[0]*n
    dp[0]=0
    dp[1]=abs(stones[0]-stones[1])

    for i in range(2,n):
        dp[i]=min(dp[i-1]+abs(stones[i]-stones[i-1]), dp[i-2]+abs(stones[i]-stones[i-2]))
        
    return dp[n-1]


stones=[30,20,50,10,40]
print(minCost(stones))
