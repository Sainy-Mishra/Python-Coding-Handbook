def removeDuplicates(nums):
    i=0
    n=len(nums)
    for j in range (0,n):
        if(nums[i]!=nums[j]):
            nums[i+1]=nums[j]
            i+=1
    return i

nums=[1,2,1,3,3,4,5]
print(removeDuplicates(nums))