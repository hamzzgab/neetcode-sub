class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        count_ord = [0] * 26
        for i in range(len(s)):
            count_ord[ord(s[i]) - ord('a')] += 1
            count_ord[ord(t[i]) - ord('a')] -= 1        

        return all(val == 0 for val in count_ord)