class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        freq1, freq2 = {},{}
        for char in s:
            if char not in freq1:
                freq1[char] = 0
            freq1[char] += 1 
        
        for c in t:
            if c not in freq2:
                freq2[c] = 0
            freq2[c] += 1
        
        return freq1 == freq2