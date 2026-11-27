class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1]*len(nums)
        for i in range(len(nums)):
            if i == 0:
                continue
            res[i] = res[i-1] * nums[i-1]
        
        for i in range(len(nums)-1,-1,-1):
            if i == len(nums)-1:
                rp = nums[i]
                continue
            res[i] = res[i] * rp
            rp = rp*nums[i]
        return res