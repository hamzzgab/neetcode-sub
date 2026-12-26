class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqs = [[] for _ in range(len(nums) + 1)]
        hash = {}

        for num in nums:
            hash[num] = hash.get(num, 0) + 1
        

        for num, times in hash.items():
            freqs[times].append(num)

        result = []

        for i in range(len(freqs) - 1, -1, -1):
            for num in freqs[i]:
                result.append(num)
                if len(result) >= k:
                    return result


        return result