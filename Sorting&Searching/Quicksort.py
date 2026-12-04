def partition(arr, st, end):
    idx=st-1
    pivot=arr[end]

    for j in range(st,end):
        if(arr[j]<=pivot):
            idx+=1
            arr[j],arr[idx]=arr[idx],arr[j]

    idx+=1
    arr[end],arr[idx]=arr[idx],arr[end]
    return idx


def quicksort(arr, st, end):
    if (st<end):
        pt=partition(arr, st, end)
        quicksort(arr,st,pt-1)
        quicksort(arr,pt+1, end)
    

arr=[3,2,5,1,4]
quicksort(arr, 0, len(arr)-1)
for val in arr:
    print(val, end="")
