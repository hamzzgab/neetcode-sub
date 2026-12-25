class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        hash_s = {}; hash_t = {}
        for char in set(s):
            hash_s[char] = s.count(char)
        for char in set(t):
            hash_t[char] = t.count(char)
        
        print(hash_s, hash_t)
        return hash_s == hash_t
