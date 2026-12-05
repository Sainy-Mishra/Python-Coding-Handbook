def sum(arr):
    csum=0
    maxsum=arr[0]

    for i in arr:
        if(csum<0):
            csum=0

        csum+=i
        maxsum=max(maxsum, csum)
    return maxsum

arr=[-2,1,-3,4,-1,2,1,-5,4]
print(sum(arr))