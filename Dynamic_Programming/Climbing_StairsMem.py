def dpsol(n, dp):
    if(n==1 or n==2):
        return n

    if(dp[n]!=-1):
        return dp[n]

    dp[n]=dpsol(n-1, dp) + dpsol(n-2, dp)
    return dp[n]

def stairs(n):
    dp=[-1]*(n+1)
    return dpsol(n, dp)

n=int(input("Enter the number: "))
print(stairs(n))