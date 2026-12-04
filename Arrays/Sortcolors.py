def sortcolors(nums):
    m=0
    l=0
    h=len(nums)-1

    while(m<=h):
        if(nums[m]==0):
            nums[m],nums[l]=nums[l],nums[m]
            l+=1
            m+=1
        elif(nums[m]==1):
            m+=1
        else:
            nums[m],nums[h]=nums[h],nums[m]
            h-=1

    print(nums)

nums=[0,1,2,0,1,2]
sortcolors(nums)