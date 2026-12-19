class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        result = [1] * len(nums)
        infix = 1

        for i, num in enumerate(nums):
            result[i] *= infix
            infix *= num
        
        prefix = 1
        for i in range(len(nums) - 1, -1, -1):
            result[i] *= prefix
            prefix *= nums[i]

        return result