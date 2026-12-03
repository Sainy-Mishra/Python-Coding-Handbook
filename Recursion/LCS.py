def lcs(s1, s2, n, m):
    if(n==1 or m==0):
        return 0

    if(s1[n-1]==s2[m-1]):
        return 1+lcs(s1,s2,n-1,m-1)
    
    return max(lcs(s1,s2,n,m-1), lcs(s1,s2,n-1,m))

s1=input("Enter the string: ")
s2=input("Enter the string: ")
n=len(s1)
m=len(s2)
print(lcs(s1,s2,n,m))
