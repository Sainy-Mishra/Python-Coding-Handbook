def knapsack01(items, capacity, n,dp):

    if dp[n][capacity]!=-1:
        return dp[n][capacity]
    
    if(capacity==0 or n==0):
        return 0

    val=items[n-1][0]
    wt=items[n-1][1]

    if(wt<=capacity):
        include=val+knapsack01(items, capacity-wt,n-1,dp)
        exclude=knapsack01(items, capacity,n-1,dp)
        dp[n][capacity] = max(include, exclude)
        return dp[n][capacity]

    else:
        dp[n][capacity]=knapsack01(items, capacity,n-1,dp)
        return dp[n][capacity]

weights = [2,3,4,5,9]
values = [20, 30, 50, 60, 100]
capacity = 10
items=[]
n=len(weights)

for i in range(0,n):
    items.append((values[i],weights[i]))
n=len(weights)

dp = [[-1] * (capacity + 1) for _ in range(n + 1)]

print(knapsack01(items, capacity, n, dp))