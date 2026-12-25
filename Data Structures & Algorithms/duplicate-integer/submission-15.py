class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # Brute Force
        """
        for i in range(len(nums)):            
            for j in range(i + 1, len(nums)):
                if nums[i] == nums[j]:
                    return True
        """

        hash = set()
        for num in nums:
            if num in hash:
                return True
            hash.add(num)
        return False