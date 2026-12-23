def selection(arr, n):
    for k in range(1,n):
        minimum=arr[k]
        loc=k
        for j in range(k+1,n):
            if(minimum>arr[j]):
                minimum=arr[j]
                loc=j
        arr[k], arr[loc]=arr[loc], arr[k]
    return arr

arr=[29,72,98,13,87,66,52,51,36]
print(selection(arr, len(arr)))