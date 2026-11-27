def sumXOR(k, arr):
    xorSum=sum(arr)

    for i in range(1,k):
        s=0
        for j in arr:
            s+=i^j
        if s>xorSum:
            xorSum=s
    return xorSum

k=int(input("Enter the element k: "))
n=int(input("Enter the size of array: "))
arr=[]
for i in range(0,n):
    arr.append(int(input("Enter the element: ")))

print(sumXOR(k,arr))
