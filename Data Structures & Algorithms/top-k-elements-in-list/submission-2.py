class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = {}
        for ele in nums:
            if ele not in d:
                d[ele] = 0
            d[ele] += 1
        
        res = []
        for num, freq in d.items():
            res.append((num, freq))

        res = sorted(res, key=lambda x: x[1], reverse = True)

        return [x[0] for x in res[:k]]
