class Solution:

    def encode(self, strs: List[str]) -> str:
        output = ""
        for val in strs:
            output += f'{len(val)}#{val}'
        return output

    def decode(self, s: str) -> List[str]:
        output = []    
        i = 0    
        while i < len(s):
            j = i
            while s[j] != '#':
                j += 1
            
            char_length = int(s[i:j])
            end = j + char_length + 1            
            output.append(s[j+1:end])
            i = end
        return output

