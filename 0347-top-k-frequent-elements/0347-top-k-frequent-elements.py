class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        
        d={}
        for i in nums:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        ans=[]
        
        for i in range(k):
            m=0
            k=0
            for i in d.keys():
                if d[i]>m:
                    m=d[i]
                    k=i
            d[k]=0
            ans.append(k)
        return ans

