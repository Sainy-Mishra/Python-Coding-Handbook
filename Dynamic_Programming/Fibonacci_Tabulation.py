def fib(n):
    dp=[1] * (n+1)
    dp[0]=0
    dp[1]=1

    for i in range(2,n+1):
        dp[i]=dp[i-1]+dp[i-2]

    return dp


n=int(input())
dp=fib(n)
for i in range(n):
    print(dp[i],end=" ")