class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        max_sum = maxL = maxR = nums[0]
        curr_sum = 0
        L = 0

        for R in range(len(nums)):
            if curr_sum < 0:
                curr_sum = 0
                L = R
            
            curr_sum += nums[R]
            if max_sum < curr_sum:
                max_sum = curr_sum
                maxL, maxR = L, R

        return max_sum

