class Solution:
    def replaceDigits(self, s: str) -> str:
        result = []
        for i in range(0, len(s), 2):
            result.append(s[i])
            if i + 1 < len(s):
                shifted = chr(ord(s[i]) + (ord(s[i + 1]) - ord('0')))
                result.append(shifted)
        return ''.join(result)