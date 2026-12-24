class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest = 0

        # Brute Force
        # for i in range(len(nums)):
        #     count = 1
        #     for j in range(1, len(nums)):
        #         if (nums[i] + j) in nums:
        #             count += 1
        #         else:
        #             break
        #     longest = max(count, longest)

        # Efficient
        numSet = set(nums)
        for num in numSet:
            if num - 1 not in numSet:
                count = 1
                while num + count in numSet:
                    count += 1
                longest = max(count, longest)
            else:
                continue
        return longest
                    
                
