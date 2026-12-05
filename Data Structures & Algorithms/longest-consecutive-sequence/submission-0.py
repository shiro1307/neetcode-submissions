class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nset = set(nums)

        res = 0

        for n in nset:
            if n-1 not in nset:
                #this is a left boundary
                l = 1
                while n+l in nset:
                    l += 1
                
                res = max(res, l)
        
        return res