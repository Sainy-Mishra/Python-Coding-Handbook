def fractional_knapsack(weights,values,capacity):
    n=len(weights)
    items=[]

    for i in range(0,n):
        ratio=values[i]/weights[i]
        items.append((ratio, weights[i], values[i]))

    items.sort(reverse=True)
    result=0

    for ratio, weight, value in items:
        if(capacity==0):
            break

        if(weight<=capacity):
            result+=value
            capacity-=weight
        else:
            fraction=capacity/weight
            result+=value*fraction
            capacity=0

    return result

weights = [10,20,30,40,15]
values = [60,100,120,80,150]
capacity = 60

print(fractional_knapsack(weights, values, capacity))