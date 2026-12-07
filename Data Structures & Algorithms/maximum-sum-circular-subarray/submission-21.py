class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        globalMin, globalMax = nums[0], nums[0]
        currMin, currMax = 0, 0
        total = 0
        
        for num in nums:
            currMin = min(currMin + num, num)
            currMax = max(currMax + num, num)
            total += num
            globalMin = min(globalMin, currMin)
            globalMax = max(globalMax, currMax)                        

        return max(total - globalMin, globalMax) if globalMax > 0 else globalMax