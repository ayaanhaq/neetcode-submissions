class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix=1
        postfix=1

        pre=[]
        post=[]

        for i in nums:
            pre.append(prefix)
            prefix*=i
            
            
        for i in nums[::-1]:
            post.append(postfix)
            postfix*=i
            
            
        
        post=post[::-1]
        for i in range(len(nums)):
            pre[i]=pre[i]*post[i]
        
        return pre