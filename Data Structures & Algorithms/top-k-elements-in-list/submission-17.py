class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        c={}
        for i in nums:
            if i not in c:
                c[i]=0
            c[i]+=1
        
        bucket=[]
        for i in range(len(nums)+1):
            bucket.append([])


        for num,freq in c.items():
            bucket[freq].append(num)
        
        output=[]
        for i in range(len(bucket)-1,-1,-1):
            output.extend(bucket[i])
            if len(output)>=k:
                return output