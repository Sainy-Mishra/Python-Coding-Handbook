def climbStairs(n):
        if n==1 or n==2:
            return n
        
        return climbStairs(n-1) + climbStairs(n-2)
n=int(input("Enter the n: "))
print(climbStairs(n))