def insertionsort(arr,n):
    i=0
    for j in range(1,n):
        key=arr[j]
        i=j-1
        while(i>=0 and arr[i]>key):
            arr[i+1]=arr[i]
            i=i-1
        arr[i+1]=key
    return arr

arr=[29,72,98,13,87,66,52,51,36]
print(insertionsort(arr, len(arr)))