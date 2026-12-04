import heapq

def heapapp(array, k):
    pq=[]

    for num in array:
        heapq.heappush(pq,num)

        if(len(pq)>k):
            heapq.heappop(pq)

    return pq[0]

def sortingapp(array, k):
    array.sort(reverse=True)
    return array[k-1]

array=[3,2,1,5,6,4]
k=int(input("Enter the k: "))
print(sortingapp(array,k))
print(heapapp(array, k))
