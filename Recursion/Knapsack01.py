def knapsack01(items, capacity, n):
    if(capacity==0 or n==0):
        return 0

    val=items[n-1][0]
    wt=items[n-1][1]

    if(wt<=capacity):
        include=val+knapsack01(items, capacity-wt,n-1)
        exclude=knapsack01(items, capacity,n-1)
        return max(include, exclude)

    else:
        return knapsack01(items, capacity,n-1)

weights = [2,3,4,5,9]
values = [20, 30, 50, 60, 100]
capacity = 10
items=[]
n=len(weights)

for i in range(0,n):
    items.append((values[i],weights[i]))
n=len(weights)


print(knapsack01(items, capacity, n))