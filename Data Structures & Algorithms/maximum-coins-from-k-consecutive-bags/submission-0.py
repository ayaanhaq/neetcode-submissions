class Solution:
    def maximumCoins(self, coins: List[List[int]], k: int) -> int:

        def slide(coins):
            coins.sort()

            j=0
            curr=0
            maxcoins=0

            for i in range(len(coins)):
                left,right,amount= coins[i]

                curr+=(right-left+1)*amount

                while coins[j][1]<(right-k+1):
                    l,r,a= coins[j]
                    j+=1
                    curr-=(r-l+1)*a
                
                l,r,a= coins[j]

                part= max(0, (right-k-l+1))*a

                maxcoins=max(maxcoins, curr-part)
            
            return maxcoins

        backward=[]
        for left, right, amount in coins:
            backward.append([-right, -left, amount])
        return max(slide(coins), slide(backward))