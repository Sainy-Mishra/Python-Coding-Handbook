def anagrams(s, p):
    n=len(p)
    m=len(s)

    if(n>m):
        return []

    result=[]
    freqp={}
    freqs={}

    for nums in p:
        freqp[nums]=freqp.get(nums,0)+1

    for i in range(n):
        freqs[s[i]]=freqs.get(s[i],0)+1

    if(freqp==freqs):
        result.append(0)

    for i in range(n,m):
        out=s[i-n]
        freqs[out]-=1

        if(freqs[out]==0):
            del freqs[out]

        freqs[s[i]]=freqs.get(s[i],0)+1

        if(freqs==freqp):
            result.append(i)

    return result

s="aaba"
p="ab"
print(anagrams(s,p))