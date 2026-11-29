class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        c={}
        for i in nums:
            if i not in c:
                c[i]=0
            c[i]+=1
        


        l=[]
        for i in range(len(nums)+1):
            l.append([])

        output=[]

        for num,freq in c.items():
            l[freq].append(num)


        for i in range(len(l)-1,-1,-1):
            output.extend(l[i])
            if len(output)>=k:
                return output[:k]