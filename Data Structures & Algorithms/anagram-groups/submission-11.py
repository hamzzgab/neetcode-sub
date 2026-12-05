from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = defaultdict(list)

        for word in strs:
            countOrd = [0] * 26
            for char in word:
                countOrd[ord(char) - ord('a')] += 1
            
            result[tuple(countOrd)].append(word)        
        return list(result.values())