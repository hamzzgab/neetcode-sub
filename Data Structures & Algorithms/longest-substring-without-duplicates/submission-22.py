class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_len = 0
        longest = set()
        left = 0

        """
        0.   0.   1
        {d} {dv} {v} {}
        """
        for i in range(len(s)):
            if s[i] not in longest:
                longest.add(s[i])
            else:
                while s[i] in longest:
                    longest.remove(s[left])
                    left += 1
                longest.add(s[i ])
            max_len = max(max_len, len(longest))
        return max_len