class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = {}
        for s in strs:
            s_sorted = list(s)
            s_sorted.sort()
            s_sorted = tuple(s_sorted)
            if s_sorted not in d:
                d[s_sorted] = []
            d[s_sorted].append(s)

        return list(d.values())