def overlap(arr):
    arr.sort()
    ans=[]
    n=len(arr)

    for i in range(0,n):
        if(not ans or arr[i][0]>ans[-1][1]):
            ans.append(arr[i])
        else:
            ans[-1][1]=max(ans[-1][1], arr[i][1])

    return ans
arr=[[1,3],[2,6],[8,10],[15,18]]
print(overlap(arr))