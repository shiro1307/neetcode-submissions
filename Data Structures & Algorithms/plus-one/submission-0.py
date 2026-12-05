class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        
        c = 0
        for i in range(len(digits)-1,-1,-1):
            s = digits[i] + c
            
            if i==len(digits)-1:
                s += 1
            
            c = s//10
            s = s%10

            digits[i] = s
        
        if c > 0:
            digits.insert(0,c)
        
        return digits
