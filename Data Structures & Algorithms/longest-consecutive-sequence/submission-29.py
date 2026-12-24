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
        """
        2 - 1 = 1
            3
            4
            5
        l = 4
        20 - 1 False
        4 - 1 False
        10 - 1 False
        3 - 1 False
        4 - 1 False
        5 - 1 False        
        """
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
                    
                
