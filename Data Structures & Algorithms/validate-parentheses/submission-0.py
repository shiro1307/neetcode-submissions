class Solution:
    def isValid(self, s: str) -> bool:
        
        stack = []
        d = {'}':'{',')':'(',']':'['}

        for c in s:
            if c in '([{':
                stack.append(c)
            elif stack and d[c] == stack[-1]:
                stack.pop()
            else:
                return False
        
        return not stack
            