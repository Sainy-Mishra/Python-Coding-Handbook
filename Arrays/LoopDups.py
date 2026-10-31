n=int(input("Enter the number of elements: "))
arr=[]
for i in range(n):
    arr.append(int(input("Enter the element: ")))

newarr=[]
for num in arr:
    if num not in newarr:
        newarr.append(num)

print(newarr)