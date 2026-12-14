class Solution:
    def customSortString(self, order: str, s: str) -> str:
        freq = {}

        for ch in s:
            if ch not in freq:
                freq[ch] = 0
            freq[ch] += 1
        
        res = ""

        for ch in order:
            if ch in freq:
                res += ch * freq[ch]

        for ch in s:
            if ch not in order:
                res += ch

        return res 