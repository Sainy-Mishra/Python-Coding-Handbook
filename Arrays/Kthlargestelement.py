def sortingapp(array, k):
    array.sort(reverse=True)
    return array[k-1]

array=[3,2,1,5,6,4]
k=int(input("Enter the k: "))
print(sortingapp(array,k))
