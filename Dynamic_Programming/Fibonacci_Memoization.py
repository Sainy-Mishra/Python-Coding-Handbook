def fib(n, arr):
    if n<=1:
        return n

    if arr[n]!=-1:
        return arr[n]

    
    arr[n]=(fib(n-1, arr)+fib(n-2,arr))
    return arr[n]


n=int(input())

arr=[-1]*n
for i in range(n):
    print(fib(i,arr),end=" ")