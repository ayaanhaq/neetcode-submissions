class Solution:
    def isValid(self, s: str) -> bool:
        maps={
            ')':'(',
            ']':'[',
            '}':'{'
        }
        stack=[]

        for i in s:
            if i in '({[':
                stack.append(i)
            elif i in ')}]':
                if not stack:
                    return False
                if stack[-1]!=maps[i]:
                    return False
                else:
                    stack.pop()
        return len(stack)==0