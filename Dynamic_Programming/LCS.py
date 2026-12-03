def lcsMem(s1, s2, n, m):
    dp=[[-1]*(m+1) for _ in range(n+1)]

    if(n==1 or m==0):
        return 0

    if (dp[n][m]!=-1):
        return dp[n][m]

    if(s1[n-1]==s2[m-1]):
        dp[n][m]= 1+lcsMem(s1,s2,n-1,m-1)
    else:
        dp[n][m]= max(lcsMem(s1,s2,n,m-1), lcsMem(s1,s2,n-1,m))

    return dp[n][m]

def lcsTab(s1,s2,n,m):
    dp=[[-1]*(m+1) for _ in range(n+1)]

    for i in range (0,n+1):
        for j in range(0,m+1):
            if(i==0 or j==0):
                dp[i][j]=0
                continue
            if(s1[i-1]==s2[j-1]):
                dp[i][j]=1+dp[i-1][j-1]
            else:
                dp[i][j]=max(dp[i-1][j],dp[i][j-1])

    return dp[n][m]

s1=input("Enter the string: ")
s2=input("Enter the string: ")
n=len(s1)
m=len(s2)
print(lcsMem(s1,s2,n,m))
print(lcsTab(s1,s2,n,m))
