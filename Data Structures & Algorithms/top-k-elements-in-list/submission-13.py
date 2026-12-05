class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        bucket = [[] for _ in range(len(nums) + 1)]
        hash = {}
        
        for num in nums:
            hash[num] = 1 + hash.get(num, 0)

        for num, freq in hash.items():
            bucket[freq].append(num)

        result = []
        for i in range(len(bucket) - 1, 0, -1):
            for val in bucket[i]:
                result.append(val)
                if len(result) == k:
                    return result                
        return []
        
        