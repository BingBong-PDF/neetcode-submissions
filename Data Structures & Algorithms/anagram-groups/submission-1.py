class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = {}
        for word in strs:
            letters = list(word)
            letters.sort()
            letters = str(letters)
            if letters not in d:
                d[letters] = []
            d[letters].append(word)

        return list(d.values())
