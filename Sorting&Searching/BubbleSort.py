def bubblesort(arr,n):
    for i in range(1,n):
        ptr=0
        while(ptr<n-i):
            if(arr[ptr]>arr[ptr+1]):
                arr[ptr], arr[ptr+1]=arr[ptr+1], arr[ptr]
            ptr=ptr+1
    return arr

arr=[29,72,98,13,87,66,52,51,36]
print(bubblesort(arr, len(arr)))