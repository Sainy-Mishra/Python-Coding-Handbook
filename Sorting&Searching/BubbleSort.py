def bubblesort(arr,n):
    flag=0
    for i in range(1,n):
        ptr=0
        while(ptr<n-i):
            if(arr[ptr]>arr[ptr+1]):
                arr[ptr], arr[ptr+1]=arr[ptr+1], arr[ptr]
                flag=1
            ptr=ptr+1

        if flag==0:
            break
    return arr

#arr=[29,72,98,13,87,66,52,51,36]
arr=[1,2,3,4,5]
print(bubblesort(arr, len(arr)))