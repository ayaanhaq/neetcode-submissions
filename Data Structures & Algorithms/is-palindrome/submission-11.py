class Solution:
    def isPalindrome(self, s: str) -> bool:
        l=[]
        for i in s:
            l.append(i.lower()) if i.isalnum() else ""
        return l==l[::-1]