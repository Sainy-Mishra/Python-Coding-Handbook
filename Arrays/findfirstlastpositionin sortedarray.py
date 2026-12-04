def findleftmost(nums, target, n):
        l=0
        r=n-1
        leftmost=-1
        while(l<=r):
            mid=l+(r-l)//2
            if(nums[mid]==target):
                leftmost=mid
                r=mid-1
            elif(nums[mid]<target):
                l=mid+1
            else:
                r=mid-1

        return leftmost
    
def findrightmost(nums, target, n):
    l=0
    r=n-1
    rightmost=-1
    while(l<=r):
        mid=l+(r-l)//2
        if(nums[mid]==target):
            rightmost=mid
            l=mid+1
        elif(nums[mid]<target):
            l=mid+1
        else:
            r=mid-1

    return rightmost

def searchRange(nums, target):
    n=len(nums)
    left_most=findleftmost(nums, target, n)
    right_most=findrightmost(nums, target, n)
    return [left_most, right_most]

nums=[5,7,7,8,8,10]
target=6
print(searchRange(nums, target))