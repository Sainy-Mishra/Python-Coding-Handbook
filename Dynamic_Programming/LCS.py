def lcs(s1, s2, n, m):
    dp=[[-1]*(m+1) for _ in range(n+1)]

    if(n==1 or m==0):
        return 0

    if (dp[n][m]!=-1):
        return dp[n][m]

    if(s1[n-1]==s2[m-1]):
        dp[n][m]= 1+lcs(s1,s2,n-1,m-1)
    else:
        dp[n][m]= max(lcs(s1,s2,n,m-1), lcs(s1,s2,n-1,m))

    return dp[n][m]

s1=input("Enter the string: ")
s2=input("Enter the string: ")
n=len(s1)
m=len(s2)
print(lcs(s1,s2,n,m))
