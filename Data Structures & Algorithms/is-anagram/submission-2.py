class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        d1, d2 = {}, {}
        for char in s:
            if char not in d1:
                d1[char] = 0
            d1[char] += 1

        for char in t:
            if char not in d2:
                d2[char] = 0
            d2[char] += 1

        return d1 == d2