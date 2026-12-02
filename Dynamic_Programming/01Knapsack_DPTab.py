def knapsack01(items, capacity, n):
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1,n+1):
        for j in range(1, capacity+1):
            val=items[i-1][0]
            wt=items[i-1][1]

            if(wt<=j):
                dp[i][j]=max(val+dp[i-1][j-wt], dp[i-1][j])
            else:
                dp[i][j]=dp[i-1][j]
    return dp[n][capacity]


weights = [2,3,4,5,9]
values = [20, 30, 50, 60, 100]
capacity = 10
items=[]
n=len(weights)

for i in range(0,n):
    items.append((values[i],weights[i]))
n=len(weights)



print(knapsack01(items, capacity, n))