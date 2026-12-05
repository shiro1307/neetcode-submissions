class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1]
        for i in range(0,len(nums)-1):
            res.append(nums[i]*res[-1])

        p = 1
        for i in range(len(nums)-2,-1,-1):
            p *= nums[i+1]
            res[i] *= p
        
        return res