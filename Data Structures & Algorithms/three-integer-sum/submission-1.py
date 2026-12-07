class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        N = len(nums)

        res = []

        for i in range(N-2):
            if i>0 and nums[i-1]==nums[i]:
                continue
            
            p,q = i+1,N-1
            while p<q:
                s = nums[p]+nums[q]
                if s == -nums[i]:
                    res.append([nums[i],nums[p],nums[q]])
                
                if s > -nums[i]:
                    q-=1
                    while p<q and nums[q]==nums[q+1]: q-=1
                else:
                    p+=1
                    while p<q and nums[p]==nums[p-1]: p+=1
                
        return res

