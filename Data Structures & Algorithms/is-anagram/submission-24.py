class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        countOrd = [0] * 26

        if len(s) != len(t):
            return False

        for i in range(len(s)):
            countOrd[ord(s[i]) - ord('a')] += 1
            countOrd[ord(t[i]) - ord('a')] -= 1
        
        return all(count == 0 for count in countOrd)
