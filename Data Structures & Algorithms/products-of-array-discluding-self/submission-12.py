class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        """
        [1, 1, 1, 1]
        [1, 1, 2, 8]
        [48, 24, 6, 1]

        [48, 24, 12, 8]
        """

        res = [1] * len(nums)
        prefix = 1
        for i, num in enumerate(nums):
            res[i] = prefix
            prefix *= num
        
        infix = 1
        for i in range(len(nums) - 1, -1, -1):
            res[i] *= infix
            infix *= nums[i]

        return res
