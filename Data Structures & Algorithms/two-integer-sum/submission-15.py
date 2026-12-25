class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        sum_map = {}

        for i, num in enumerate(nums):
            diff = target - num
            if diff in sum_map:
                return [sum_map[diff], i]
            sum_map[num] = i
        