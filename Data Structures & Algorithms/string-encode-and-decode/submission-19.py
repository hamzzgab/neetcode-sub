class Solution:

    def encode(self, strs: List[str]) -> str:
        output = ''
        for word in strs:
            output += f'{len(word)}#{word}'
        return output

    def decode(self, s: str) -> List[str]:
        output = []
        i, j = 0, 0
        print(s)
        while i < len(s):
            j = i
            while s[j] != '#': j += 1                           
            char_length = int(s[i:j])
            output.append(s[j+1:j+char_length+1])
            i = j + 1 + char_length

        return output